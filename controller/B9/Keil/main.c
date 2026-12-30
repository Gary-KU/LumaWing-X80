/* B8 no-RF bring-up, PY32F030F28U6TR. No C library or interrupts. */
#include "haptic.h"
#define R(addr) (*(volatile uint32_t *)(addr))
#define A 0x50000000u
#define B 0x50000400u
#define F 0x50001400u
#define ADC 0x40012400u
#define BIT(n) (1u<<(n))

__attribute__((noreturn)) void Reset_Handler(void);
__attribute__((noreturn)) static void fault(void) { R(F+24)=BIT(17); for (;;) {} }
typedef void (*Handler)(void);
#define F4 fault,fault,fault,fault
__attribute__((used,section("RESET"))) static const Handler vector_table[48] = {
 (Handler)0x20002000u, Reset_Handler, fault,fault,
 F4,F4,F4,F4,F4,F4,F4,F4,F4,F4,F4
};
typedef struct {
 uint32_t spi_status,part,version,marcstate,original,adc_ok,x,y,battery,keys,cycles,vref,mode,vib_enabled,vib_output;
} Bench;
extern volatile Bench bench;
volatile Bench bench;

static void wait_n(uint32_t n) {
 for (volatile uint32_t i=0; i<n; ++i) {}
}
static void mode(uint32_t port,unsigned pin,unsigned m,unsigned pull) {
 unsigned s=2*pin;
 R(port+12)=(R(port+12)&~(3u<<s))|(pull<<s);
 R(port)=(R(port)&~(3u<<s))|(m<<s);
}
static void out(unsigned pin,unsigned high) {
 R(A+24)=high?BIT(pin):BIT(pin+16);
}
static int ready(void) {
 for(unsigned i=0;i<50000;i++) if(!(R(A+16)&BIT(6)))return 1;
 return 0;
}
static uint8_t xfer(unsigned x) {
 unsigned r=0;
 for(unsigned m=128;m;m>>=1) {
  out(7,x&m);wait_n(8);
  out(5,1);wait_n(8);
  r=(r<<1)|((R(A+16)>>6)&1);
  out(5,0);
 }
 return (uint8_t)r;
}
static int reg(unsigned command,unsigned value) {
 out(4,0);wait_n(8);
 if(!ready()){out(4,1);return -1;}
 xfer(command);
 int r=xfer(value);out(4,1);wait_n(16);
 return r;
}
/* Only SRES, identity, idle check, packet length read/write/restore.
   No RF TX/RX strobe, no FIFO access. */
static unsigned check_spi(void) {
 out(5,1);out(7,0);out(4,0);wait_n(200);out(4,1);wait_n(2000);
 out(4,0);wait_n(100);
 if(!ready()){out(4,1);return 1;}
 out(5,0);xfer(0x30);wait_n(1500);
 int ok=ready();out(4,1);if(!ok)return 2;
 wait_n(500);
 bench.part=(uint32_t)reg(0xf0,0);
 bench.version=(uint32_t)reg(0xf1,0);
 if(bench.part!=0x80 || bench.version!=3)return 3;
 bench.marcstate=(uint32_t)reg(0xf5,0);
 if((bench.marcstate&31)!=1)return 4;
 int save=reg(0x86,0);
 if(save<0)return 5;
 bench.original=(uint32_t)save;
 ok=reg(6,0x55)>=0 && reg(0x86,0)==0x55 &&
    reg(6,0xaa)>=0 && reg(0x86,0)==0xaa;
 if(reg(6,(unsigned)save)<0 || reg(0x86,0)!=save)return 6;
 return ok?0:7;
}
static int adc_init(void) {
 R(ADC+16)=1u<<28; /* PCLK / 2 */
 R(ADC+20)=7; /* 239.5 cycles */
 R(ADC+8)=BIT(31);
 for(unsigned i=0;i<100000;i++) if(!(R(ADC+8)&BIT(31))) {
  wait_n(100);R(ADC+8)=1;wait_n(1000);return 1;
 }
 return 0;
}
static unsigned sample(unsigned c) {
 unsigned sum=0;
 R(ADC+40)=BIT(c);
 for(unsigned n=0;n<5;n++) {
  R(ADC)=BIT(2)|BIT(3)|BIT(4);
  R(ADC+8)|=BIT(2);
  unsigned i=0;
  while(!(R(ADC)&BIT(2)))if(++i>50000){bench.adc_ok=0;return 0xffff;}
  unsigned v=R(ADC+64)&4095;
  if(n)sum+=v;
 }
 return (sum+2)>>2;
}
void Reset_Handler(void) {
 R(0x40021034u)|=BIT(5)|3u;
 (void)R(0x40021034u);
 R(F+24)=BIT(17); // first clear PF1 (BSRR), before switching MODER
 R(F+4)&=~BIT(1); // push pull
 mode(F,1,1,2);
 Haptic motor;haptic_reset(&motor);
 bench.vib_enabled=bench.vib_output=0;R(0x40021040u)|=BIT(20);
 (void)R(0x40021040u);
 bench.cycles=0;bench.spi_status=255;bench.adc_ok=0;
 bench.part=bench.version=bench.marcstate=bench.original=0xffffffffu;
 bench.x=bench.y=bench.battery=0xffff;bench.keys=0;
 out(4,1);out(12,1);out(5,1);out(7,0);
 mode(A,4,1,0);mode(A,5,1,0);mode(A,6,0,1);mode(A,7,1,0);
 mode(A,12,1,0);
 for(unsigned k=0;k<3;k++){mode(A,k,3,0);mode(B,k+5,0,1);}
 wait_n(100000);
 bench.spi_status=check_spi();
 bench.adc_ok=(uint32_t)adc_init();
 R(0x40012708u)|=BIT(22); // VREFINT enable
 wait_n(5000);
 Status st;
 st.phase=st.pending=st.ticks=st.mode=0;
 bench.battery=bench.vref=bench.x=bench.y=0xffff;
 // Polled SysTick at reset HSI 8 MHz. No other owner or interrupts.
 R(0xE000E014u)=79999;R(0xE000E018u)=0;R(0xE000E010u)=5;
 for (;;) {
  while(!(R(0xE000E010u)&BIT(16))){}
  if(bench.adc_ok)bench.x=sample(0);
  if(bench.adc_ok)bench.y=sample(1);
  if(bench.adc_ok)bench.battery=sample(2);
  if(bench.adc_ok)bench.vref=sample(12);
  // D1/D2 use USB and CHRG in hardware. D4 follows STOP. PA12 drives D3 only.
  bench.keys=(~R(B+16)>>5)&7;
  unsigned on=status_led(&st,bench.battery,bench.vref,bench.spi_status||!bench.adc_ok);
  bench.mode=st.mode;
  out(12,!on);
  bench.vib_output=haptic_tick(&motor,bench.keys,st.mode,bench.adc_ok,
                                  bench.battery,bench.vref,bench.spi_status);
  R(F+24)=bench.vib_output?BIT(1):BIT(17);
  bench.vib_enabled=motor.enabled;
  ++bench.cycles;
 }
}

