// SPDX-License-Identifier: GPL-3.0-or-later
#include "bench_protocol.h"
#include <cassert>
#include <cstdio>
using namespace openvo2;
void word(uint8_t* b,uint16_t w) {b[0]=uint8_t(w>>8);b[1]=uint8_t(w);b[2]=crc8(b,2);}
int main() {
    const uint8_t ref[]={0xbe,0xef};assert(crc8(ref,2)==0x92);
    uint8_t b[9];word(b,(uint16_t)-6000);word(b+3,5000);word(b+6,60);
    auto p=decode_sdp500(b,9);
    assert(p.status==SdpStatus::read_ok && p.raw_dp==-6000 && p.raw_temp==5000 && p.scale==60);
    assert(decode_sdp500(b,8).status==SdpStatus::short_read);
    b[5]^=1;assert(decode_sdp500(b,9).status==SdpStatus::crc_error);b[5]^=1;
    word(b+6,240);assert(decode_sdp500(b,9).status==SdpStatus::wrong_scale);
    word(b+6,60);word(b,29900);assert(decode_sdp500(b,9).status==SdpStatus::edge);
    word(b,(uint16_t)-30001);assert(decode_sdp500(b,9).status==SdpStatus::out_of_range);
    const uint8_t data[]={0x65,0x5a,0xc0,0x7f,0x80,0x00,0x20,0xff};
    BmeFrame f=decode_bme(data,8);
    assert(f.valid && f.raw_p==0x655ac && f.raw_t==0x7f800 && f.raw_h==0x20ff);
    assert(!decode_bme(data,7).valid);
    uint8_t bad[]={0x80,0,0,0x12,0x34,0,0x20,0xff};assert(!decode_bme(bad,8).valid);
    Schedule clock{100,20};assert(!clock.take(99).due);
    Tick t=clock.take(100);assert(t.due && t.skipped==0 && t.scheduled_us==100);
    t=clock.take(179);assert(t.due && t.skipped==2 && t.scheduled_us==160 && clock.next_us==180);
    assert(!clock.take(179).due);assert(clock.take(180).due);
    Schedule large{4294967296000ULL,20000};assert(large.take(4294967336001ULL).skipped==2);
    puts("CRC, SDP frames, BME raw frames and deadlines: passed");
}
