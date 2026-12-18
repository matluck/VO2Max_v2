// SPDX-License-Identifier: GPL-3.0-or-later
// OpenVO2 Cycling Lab v0.4, 2026-12-18. Budget bench profile only.
// Raw bench sensor acquisition ONLY. No VO2, no flow calibration, no medical safety function.
// Protocols: Sensirion SDP8xx Digital datasheet; Bosch BME280 datasheet;
// DFRobot_OxygenSensor (MIT, ZhixinLiu / DFRobot) and zanppa/VO2Max (GPLv3).
#include <Arduino.h>
#include <Wire.h>
#include <esp_timer.h>
#include <esp_system.h>
#include "bench_protocol.h"
#include "sensor_module.h"

#ifndef OPENVO2_SDP_ADDR
#define OPENVO2_SDP_ADDR 0x25
#endif
#ifndef OPENVO2_O2_ADDR
#define OPENVO2_O2_ADDR 0x73
#endif
#ifndef OPENVO2_BME_ADDR
#define OPENVO2_BME_ADDR 0x76
#endif
using namespace openvo2;
constexpr uint8_t SDP_ADDR=OPENVO2_SDP_ADDR, O2_ADDR=OPENVO2_O2_ADDR, BME_ADDR=OPENVO2_BME_ADDR;
constexpr uint64_t SDP_PERIOD=20000, O2_PERIOD=500000, BME_PERIOD=1000000;
constexpr uint64_t O2_WARMUP_US=180000000;
static_assert(SDP_ADDR==0x25 || SDP_ADDR==0x26,"SDP8xx address");
static_assert(O2_ADDR>=0x70 && O2_ADDR<=0x73,"SEN0322 address");
static_assert(BME_ADDR==0x76 || BME_ADDR==0x77,"BME280 address");

static uint32_t sessionA,sessionB;
static uint64_t seq=0, boot_us=0;
static bool bus_ok=false,sdp_ok=false,o2_ok=false,bme_ok=false;
static bool o2_pending=false,bme_pending=false;
static uint64_t o2_requested=0,bme_requested=0, o2_skipped=0,bme_skipped=0;
static Schedule sdp_clock{0,SDP_PERIOD}, o2_clock{0,O2_PERIOD},bme_clock{0,BME_PERIOD};

uint64_t now_us() { return static_cast<uint64_t>(esp_timer_get_time()); }
unsigned long long ull(uint64_t x) { return static_cast<unsigned long long>(x); }

// Each line stands alone. No previous reading is substituted on failure.
void record(const char* kind,const char* status,uint64_t t) {
    Serial.printf("{\"schema\":1,\"session\":\"%08lx%08lx\",\"seq\":%llu,\"t_us\":%llu,\"kind\":\"%s\",\"status\":\"%s\"",
        (unsigned long)sessionA,(unsigned long)sessionB,ull(seq++),ull(t),kind,status);
}
void finish() { Serial.println("}"); }
void slot_fields(uint64_t scheduled,uint64_t missed) {
    Serial.printf(",\"scheduled_us\":%llu,\"missed_slots\":%llu",ull(scheduled),ull(missed));
}
void hex_field(const char* label,const uint8_t* b,size_t n) {
    Serial.printf(",\"%s\":\"",label);
    for(size_t i=0;i<n;++i) Serial.printf("%02x",(unsigned)b[i]);
    Serial.print("\"");
}
bool write_bytes(uint8_t a,const uint8_t* b,size_t n,bool stop=true) {
    Wire.beginTransmission(a);
    const size_t written=Wire.write(b,n);
    const uint8_t result=Wire.endTransmission(stop); // close even when buffer write was short
    return written==n && result==0;
}
bool probe(uint8_t a) {
    Wire.beginTransmission(a);return Wire.endTransmission()==0;
}
bool write_reg(uint8_t a,uint8_t reg,uint8_t v) {
    const uint8_t b[]={reg,v};return write_bytes(a,b,2);
}
size_t read_bytes(uint8_t a,uint8_t* b,size_t n) {
    const size_t received=Wire.requestFrom(a,n,true);
    size_t i=0;
    while(Wire.available() && i<n) {
        const int c=Wire.read();if(c<0)break;b[i++]=static_cast<uint8_t>(c);
    }
    while(Wire.available()) Wire.read();
    return received==n && i==n?n:0;
}
bool read_reg(uint8_t a,uint8_t reg,uint8_t* b,size_t n) {
    return write_bytes(a,&reg,1,false) && read_bytes(a,b,n)==n;
}
bool sdp_command(uint16_t cmd) {
    const uint8_t b[]={uint8_t(cmd>>8),uint8_t(cmd)};return write_bytes(SDP_ADDR,b,2);
}
bool start_sdp() {
    // MCU may have restarted while the separately powered sensor was in continuous mode.
    sdp_command(0x3ff9);delay(2);
    if(!sdp_command(0x3615)) return false; // differential pressure compensated; average until read
    delay(25);return true;
}
bool start_o2() {
    if(!probe(O2_ADDR))return false;
    // Uninterpreted register bytes: factory key layout varies by revision.
    // Do NOT write any calibration register or use a fallback key.
    uint8_t key[2], reg=0x0a;
    const bool req=write_bytes(O2_ADDR,&reg,1);
    if(req) delay(55);
    bool good=req && read_bytes(O2_ADDR,key,2)==2;
    record("o2_key",good?"read_ok":req?"short_read":"i2c_write",now_us());
    if(good) hex_field("key_hex",key,2);
    finish();
    return true; // raw O2 frame can still be recorded if key is unavailable
}
bool start_bme() {
    // BME280 ONLY. BMP280 (0x58) is not accepted as a humidity sensor.
    uint8_t id=0;
    if(!read_reg(BME_ADDR,0xd0,&id,1)) return false;
    if(id!=0x60) {
        record("bme_init","wrong_id",now_us());Serial.printf(",\"chip_id\":%u",(unsigned)id);finish();return false;
    }
    if(!write_reg(BME_ADDR,0xf4,0x00))return false;
    delay(20);
    uint8_t state=0, t1[26],t2[7];
    if(!read_reg(BME_ADDR,0xf3,&state,1) || (state&0x09))return false;
    if(!read_reg(BME_ADDR,0x88,t1,sizeof(t1)) || !read_reg(BME_ADDR,0xe1,t2,sizeof(t2)))return false;
    if(!write_reg(BME_ADDR,0xf2,0x01) || !write_reg(BME_ADDR,0xf5,0x00))return false;
    record("bme_trim","read_ok",now_us());
    hex_field("trim_88_hex",t1,sizeof(t1));hex_field("trim_e1_hex",t2,sizeof(t2));finish();
    return true;
}
void sample_sdp(const Tick& tick) {
    uint8_t frame[9];
    const size_t n=sdp_ok?read_bytes(SDP_ADDR,frame,sizeof(frame)):0;
    const SdpFrame p=decode_sdp500(frame,n);
    const bool valid=sdp_ok && (p.status==SdpStatus::read_ok || p.status==SdpStatus::edge);
    record("sdp",sdp_ok?status_name(p.status):"not_ready",now_us());
    slot_fields(tick.scheduled_us,tick.skipped);
    if(valid) {
        Serial.printf(",\"dp_raw\":%d,\"dp_scale\":%u,\"dp_pa\":%.3f,\"sensor_temp_raw\":%d,\"sensor_die_temp_c\":%.3f",
                      (int)p.raw_dp,(unsigned)p.scale,double(p.raw_dp)/p.scale,(int)p.raw_temp,double(p.raw_temp)/200.0);
    }
    finish();
}
void start_o2_sample(const Tick& tick) {
    uint8_t reg=0x03;
    if(o2_ok && write_bytes(O2_ADDR,&reg,1)) {
        o2_requested=now_us();o2_skipped=tick.skipped;o2_pending=true;return;
    }
    record("o2",o2_ok?"i2c_write":"not_ready",now_us());
    slot_fields(tick.scheduled_us,tick.skipped);finish();
}
void finish_o2_sample() {
    uint8_t b[3];const bool good=read_bytes(O2_ADDR,b,3)==3;
    const uint64_t t=now_us();
    record("o2",good?"read_ok":"short_read",t);
    Serial.printf(",\"requested_us\":%llu,\"missed_slots\":%llu,\"warming_up\":%s",
        ull(o2_requested),ull(o2_skipped),t-boot_us<O2_WARMUP_US?"true":"false");
    if(good)hex_field("raw_hex",b,3);
    finish();o2_pending=false;
}
void start_bme_sample(const Tick& tick) {
    // Forced measurement x1 T, P, H; raw ADC only, calibration block stored at init.
    if(bme_ok && write_reg(BME_ADDR,0xf4,0x25)) {
        bme_requested=now_us();bme_skipped=tick.skipped;bme_pending=true;return;
    }
    record("bme",bme_ok?"i2c_write":"not_ready",now_us());
    slot_fields(tick.scheduled_us,tick.skipped);finish();
}
void finish_bme_sample() {
    uint8_t b[8],state=0;
    bool state_ok=read_reg(BME_ADDR,0xf3,&state,1);
    bool ready=state_ok && !(state&0x09);
    bool got=ready && read_reg(BME_ADDR,0xf7,b,sizeof(b));
    const BmeFrame f=decode_bme(b,got?8:0);
    record("bme",!state_ok?"short_read":!ready?"not_ready":!got?"short_read":!f.valid?"invalid_adc":"read_ok",now_us());
    Serial.printf(",\"requested_us\":%llu,\"missed_slots\":%llu",ull(bme_requested),ull(bme_skipped));
    if(f.valid) Serial.printf(",\"pressure_adc\":%lu,\"temperature_adc\":%lu,\"humidity_adc\":%u",
        (unsigned long)f.raw_p,(unsigned long)f.raw_t,(unsigned)f.raw_h);
    finish();bme_pending=false;
}
// Service calls retain the existing asynchronous measurement scheduling.
void poll_sdp() {
    Tick sdp=sdp_clock.take(now_us());
    if(sdp.due)sample_sdp(sdp);
}
void poll_o2() {
    if(o2_pending && now_us()-o2_requested>=100000)finish_o2_sample();
    if(!o2_pending) {Tick t=o2_clock.take(now_us());if(t.due)start_o2_sample(t);}
}
void poll_bme() {
    if(bme_pending && now_us()-bme_requested>=20000)finish_bme_sample();
    if(!bme_pending) {Tick t=bme_clock.take(now_us());if(t.due)start_bme_sample(t);}
}
// Exactly one compiled configuration; no silent automatic substitution.
// Driver IDs describe software, not a sensor-identification measurement.
static const SensorModule budget_modules[] = {
    {"differential_pressure","sdp8xx-500pa-raw-v1",start_sdp,poll_sdp,&sdp_ok},
    {"oxygen","sen0322-raw-v1",start_o2,poll_o2,&o2_ok},
    {"environment","bme280-raw-v1",start_bme,poll_bme,&bme_ok},
};
void declare_modules() {
    Serial.print(",\"profile\":\"budget\",\"drivers\":{");
    bool first=true;
    for(const auto& module:budget_modules) {
        Serial.printf("%s\"%s\":\"%s\"",first?"":",",module.role,module.driver_id);
        first=false;
    }
    Serial.print("}");
}

void setup() {
    Serial.begin(230400);
    boot_us=now_us();
    sessionA=esp_random();sessionB=esp_random();
    bus_ok=Wire.begin(21,22,100000);
    Wire.setTimeOut(10);
    record("boot",bus_ok?"read_ok":"bus_error",now_us());
    Serial.printf(",\"fw\":\"0.4.0-bench\",\"sdp_addr\":%u,\"o2_addr\":%u,\"bme_addr\":%u,\"sdp_period_us\":%llu,\"o2_period_us\":%llu,\"bme_period_us\":%llu",
        (unsigned)SDP_ADDR,(unsigned)O2_ADDR,(unsigned)BME_ADDR,ull(SDP_PERIOD),ull(O2_PERIOD),ull(BME_PERIOD));
    declare_modules();finish();
    initialize_modules(budget_modules,bus_ok);
    record("init","read_ok",now_us());
    Serial.printf(",\"sdp_ready\":%s,\"o2_ready\":%s,\"bme_ready\":%s",sdp_ok?"true":"false",o2_ok?"true":"false",bme_ok?"true":"false");finish();
    sdp_clock.next_us=o2_clock.next_us=bme_clock.next_us=now_us();
}
void loop() {
    poll_modules(budget_modules);
    delay(1); // no tight spin; missed slots are explicitly signaled
}
