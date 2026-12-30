#include "status.h"
#include <assert.h>
#include <stdio.h>
static Status s;
static void run(unsigned mv,unsigned n,unsigned mode){
 while(n--)status_led(&s,mv*5/8,1500,0);
 assert(s.mode==mode);
}
int main(void){
 run(3900,300,LOCAL_OK);run(3600,99,LOCAL_OK);run(3600,1,LOW);
 run(3700,400,LOW);run(3400,29,LOW);run(3400,1,CHECK);
 run(3530,500,CHECK);run(3600,100,LOW);run(3800,300,LOCAL_OK);
 status_led(&s,2400,1500,1);assert(s.mode==FAULT);
 run(3850,300,LOCAL_OK);status_led(&s,0,0,0);assert(s.mode==FAULT);
 for(unsigned i=0;i<4;i++){
  s.mode=i;s.phase=0;unsigned rising=0,last=0;
  for(int j=0;j<200;j++){
   unsigned on=status_led(&s,i==LOW?2250:i==CHECK?2100:2400,1500,i==FAULT);
   if(on&&!last)rising++;
   last=on;
  }
  assert(rising==(i==0?1:i==1?2:i==2?5:3));
 }
 puts("PASS thresholds, delay, hysteresis, invalid readings, 4 patterns");
}
