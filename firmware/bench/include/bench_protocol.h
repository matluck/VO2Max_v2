// SPDX-License-Identifier: GPL-3.0-or-later
// OpenVO2 Cycling Lab v0.2, 2026-12-18. Host-testable raw data helpers.
// Sensirion SDP8xx Digital datasheet v1.1, sections 6.3-6.5.
#pragma once
#include <stddef.h>
#include <stdint.h>

namespace openvo2 {

inline uint8_t crc8(const uint8_t* bytes, size_t n) {
    uint8_t crc = 0xff;
    for (size_t i = 0; i < n; ++i) {
        crc ^= bytes[i];
        for (int b = 0; b < 8; ++b) {
            crc = (crc & 0x80) ? uint8_t((crc << 1) ^ 0x31) : uint8_t(crc << 1);
        }
    }
    return crc;
}
inline uint16_t u16be(const uint8_t* b) {
    return (uint16_t(b[0]) << 8) | uint16_t(b[1]);
}
inline int16_t signed_word(const uint8_t* b) {
    const uint16_t u = u16be(b);
    return static_cast<int16_t>(u < 32768 ? int32_t(u) : int32_t(u)-65536);
}
enum class SdpStatus { read_ok, edge, short_read, crc_error, wrong_scale, out_of_range };
struct SdpFrame {
    SdpStatus status;
    int16_t raw_dp;
    int16_t raw_temp;
    uint16_t scale;
};
inline const char* status_name(SdpStatus s) {
    switch (s) {
        case SdpStatus::read_ok: return "read_ok";
        case SdpStatus::edge: return "range_edge";
        case SdpStatus::short_read: return "short_read";
        case SdpStatus::crc_error: return "crc_error";
        case SdpStatus::wrong_scale: return "wrong_scale";
        default: return "out_of_range";
    }
}
inline SdpFrame decode_sdp500(const uint8_t* b, size_t n) {
    SdpFrame r{SdpStatus::short_read,0,0,0};
    if (n != 9 || b == nullptr) return r;
    for (size_t i = 0; i < 9; i += 3) {
        if (crc8(b+i,2) != b[i+2]) {
            r.status = SdpStatus::crc_error;
            return r;
        }
    }
    r.raw_dp = signed_word(b);
    r.raw_temp = signed_word(b+3);
    r.scale = u16be(b+6);
    if (r.scale != 60) { r.status=SdpStatus::wrong_scale; return r; }
    if (r.raw_dp < -30000 || r.raw_dp > 30000) { r.status=SdpStatus::out_of_range; return r; }
    r.status = (r.raw_dp <= -29700 || r.raw_dp >= 29700) ? SdpStatus::edge : SdpStatus::read_ok;
    return r;
}
inline uint32_t u20be(const uint8_t* b) {
    return (uint32_t(b[0]) << 12) | (uint32_t(b[1]) << 4) | (b[2] >> 4);
}
struct BmeFrame { bool valid; uint32_t raw_p, raw_t; uint16_t raw_h; };
inline BmeFrame decode_bme(const uint8_t* b, size_t n) {
    if (n != 8 || b == nullptr) return {false,0,0,0};
    const uint32_t p=u20be(b), t=u20be(b+3);
    const uint16_t h=u16be(b+6);
    return {p!=0x80000 && t!=0x80000 && h!=0x8000,p,t,h};
}

// Deadline scheduling with no catch-up; every late slot is counted.
// 64-bit monotonic microseconds avoid millis() rollover on the host/protocol.
struct Tick { bool due; uint64_t skipped; uint64_t scheduled_us; };
struct Schedule {
    uint64_t next_us;
    uint64_t period_us;
    Tick take(uint64_t now) {
        if (!period_us || now < next_us) return {false,0,0};
        const uint64_t skipped=(now-next_us)/period_us;
        const uint64_t scheduled=next_us+skipped*period_us;
        next_us=scheduled+period_us;
        return {true,skipped,scheduled};
    }
};
}
