#include "haptic.h"
#include <assert.h>
#include <stdio.h>
static Haptic h;
static unsigned loop(unsigned n,unsigned keys,unsigned mode,unsigned battery){
 unsigned count=0;
 while(n--)count+=haptic_tick(&h,keys,mode,1,battery,1500,mode==FAULT);
 return count;
}
static void request(unsigned m){
 assert(loop(50,0,m,2400)==0);
 assert(loop(199,3,m,2400)==0);
}
int main(void){
 haptic_reset(&h);
 assert(!loop(300,3,LOCAL_OK,2400)); // buttons held during boot
 assert(!loop(2000,0,LOW,2250));
 request(LOCAL_OK);
 assert(loop(600,3,LOCAL_OK,2400)==6);
 assert(loop(4000,0,LOW,2250)==12);
 assert(!loop(1,4,LOW,2250)&&!h.enabled);
 request(FAULT);
 assert(loop(600,3,FAULT,2400)==18);
 assert(!loop(1,0,FAULT,2100)&&!h.enabled);
 request(LOCAL_OK);
 assert(loop(1,3,LOCAL_OK,2400));
 assert(!haptic_tick(&h,0,LOCAL_OK,0,2400,1500,0)&&!h.enabled);
 request(LOCAL_OK);
 assert(!loop(240,3,LOCAL_OK,2400)); // cooldown after abort
 assert(!loop(1,4,LOCAL_OK,2400)&&!h.enabled);
 assert(!loop(800,0,LOCAL_OK,2400));
 request(LOCAL_OK);
 assert(loop(1,3,LOCAL_OK,2400));
 assert(!loop(1,0,LOCAL_OK,2156)&&!h.enabled);
 puts("PASS disarm, release, command, one/two/three pulses, STOP, throttle, raw sag, ADC");
}
