#pragma once
#include "status.h"
// One call per nominal 10 ms. Always require released keys first.
// Keys: bit 0 up, bit 1 down, bit 2 STOP. No radio commands.
typedef struct {
 unsigned enabled, released, hold, remaining, cooldown, prev, pending;
} Haptic;
static void haptic_reset(Haptic *h){
 h->enabled=h->released=h->hold=h->remaining=h->pending=0;
 h->prev=LOCAL_OK;
 h->cooldown=0;
}
static unsigned haptic_tick(Haptic *h,unsigned keys,unsigned mode,
 unsigned adc_ok,unsigned batt,unsigned ref,unsigned spi_bad){
 unsigned mv_ref=batt*2400u;
 if(h->cooldown)h->cooldown--;
 // No delayed debounce on battery inhibition. Re-arm explicitly after STOP or sag.
 if((keys&4)||!adc_ok||batt>4095||ref<1250||ref>2250||
    mv_ref<=3450u*ref||mv_ref>4250u*ref||mode==CHECK||
    (mode==FAULT&&!spi_bad)){
  h->enabled=h->released=h->hold=h->remaining=h->pending=0;
  h->prev=mode;return 0;
 }
 if(!keys){
  h->hold=0;
  if(h->released<50)h->released++;
 }else if(keys==3&&h->released==50){
  if(++h->hold==200){
   h->enabled=1;h->released=0;h->hold=0;
   if(!h->cooldown)h->pending=spi_bad?3u:mode==LOW?2u:1u;
  }
 }else{
  h->hold=0;
  if(h->released<50)h->released=0;
 }
 if(h->enabled && mode==LOW && h->prev!=LOW)h->pending=2;
 if(mode!=LOW && h->pending==2)h->pending=0;
 h->prev=mode;
 if(h->pending&&!h->cooldown){
  h->remaining=h->pending==3?38u:h->pending==2?22u:6u;
  h->pending=0;h->cooldown=500;
 }
 if(!h->remaining)return 0;
 // 60 ms on, 100 ms gap, at most three pulses per five seconds.
 return ((--h->remaining)&15u)<6u;
}

