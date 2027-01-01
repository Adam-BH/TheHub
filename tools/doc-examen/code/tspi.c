#include "mock2.h"
uint32_t N=5;
#define Len 3
uint8_t data_To_Send[3]={0xA5,0x01,0xFE};
#include "spi.c"
#include "spi_tick.c"
#include "deact.c"
#include "spi_h3.c"
int main(){int t,ck=0,ss=1,nb=0,v=0,edges=0,last=-1,tfirst=-1,tss=-1,mo=-1,bad=0;EXTI->IMR=(1<<6)|(1<<8);GPIOB->ODR=1<<5;SPI_Send();hw(GPIOB);tss=0;ss=0;int prevm=GPIOB->ODR>>6&1;
 for(t=1;t<2000;t++){
  if(t==100||t==103||t==107){EXTI->PR|=1<<8;if(EXTI->IMR&(1<<8))EXTI9_5_IRQHandler();}
  SysTick_Handler();hw(GPIOB);int c=GPIOB->ODR>>7&1,m=GPIOB->ODR>>6&1,s=GPIOB->ODR>>5&1;
  if(c&&!ck){v=v<<1|m;edges++;if(edges<=4)printf("front %d @%d\n",edges,t);if(edges%8==0){printf("octet %02X\n",v&255);}}
  if(m!=prevm&&c)bad++; prevm=m; if(s&&!ss){printf("SS=1 @%d\n",t);ss=1;} ck=c;}
 printf("N=%u bad=%d occupe=%d IMR=%x\n",N,bad,occupe,EXTI->IMR);}
