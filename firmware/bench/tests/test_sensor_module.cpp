// SPDX-License-Identifier: GPL-3.0-or-later
#include "sensor_module.h"
#include <assert.h>
#include <stdio.h>
using namespace openvo2;
bool a_ready=false,b_ready=false;
int calls=0,polls=0;
bool start_a(){++calls;return true;}
bool start_b(){++calls;return false;}
void poll_a(){++polls;}
void poll_b(){++polls;}
int main(){
    const SensorModule modules[]={
        {"a","test-a",start_a,poll_a,&a_ready},
        {"b","test-b",start_b,poll_b,&b_ready}
    };
    initialize_modules(modules,false);
    assert(calls==0&&!a_ready&&!b_ready);
    initialize_modules(modules,true);
    assert(calls==2&&a_ready&&!b_ready);
    poll_modules(modules);
    assert(polls==2); // absent drivers must still emit not_ready rather than disappear
    initialize_modules(modules,false);
    assert(calls==2&&!a_ready&&!b_ready);
    puts("Module contract passed");
}
