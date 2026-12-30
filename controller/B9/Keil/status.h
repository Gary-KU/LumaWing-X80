#pragma once
#include <stdint.h>
enum { LOCAL_OK, LOW, CHECK, FAULT };
typedef struct {uint32_t mode, pending, ticks, phase;} Status;
// Run every 10 ms. The ADC reference cancels in the ratio of 2 channels.
// Vsw [mV] = 2400 * battery_code / vref_code, nominal 1.20 V bandgap.
static inline unsigned status_led(Status *s,unsigned batt,unsigned ref,unsigned fault) {
 unsigned u=batt*2400u, m=s->mode, target=m;
 if(fault || ref<1250 || ref>2250 || batt>4095 ||
    u<ref*2600u || u>ref*4400u) target=FAULT;
 else if(u<=ref*3450u || (m==CHECK && u<ref*3550u))target=CHECK;
 else if(u<=ref*3650u || ((m==LOW||m==CHECK) && u<ref*3750u))target=LOW;
 else target=LOCAL_OK;
 if(target!=s->pending){s->pending=target;s->ticks=0;}
 if(s->ticks<300)s->ticks++;
 unsigned delay=target==FAULT?1u:target==CHECK?30u:target==LOW?100u:300u;
 if(target!=m && s->ticks>=delay){s->mode=m=target;s->phase=0;}
 unsigned p=s->phase++;
 if(s->phase>=(m==CHECK?40u:200u))s->phase=0;
 if(m==CHECK)return p<20;
 return p<12 || (m>=LOW && p>=24 && p<36) || (m==FAULT && p>=48 && p<60);
}

