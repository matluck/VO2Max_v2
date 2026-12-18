// SPDX-License-Identifier: GPL-3.0-or-later
#pragma once
#include <stddef.h>

namespace openvo2 {
// A module describes the compiled software driver, not authenticated hardware.
// Init reports transport readiness. poll must preserve explicit not_ready records.
struct SensorModule {
    const char* role;
    const char* driver_id;
    bool (*initialize)();
    void (*poll)();
    bool* ready;
};

template<size_t N>
void initialize_modules(const SensorModule (&modules)[N], bool bus_ready) {
    for (const auto& module : modules) {
        *module.ready = bus_ready && module.initialize();
    }
}
template<size_t N>
void poll_modules(const SensorModule (&modules)[N]) {
    for (const auto& module : modules) module.poll();
}
}
