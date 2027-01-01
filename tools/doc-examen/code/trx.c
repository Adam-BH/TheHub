#include "mock.h"
#define N 10
#include "rx.c"
int lv=0;void step(int l){int r=!lv&&l;lv=l;GPIOC->IDR=l<<13;if(r&&(EXTI->IMR>>13&1))EXTI15_10_IRQHandler();if(SysTick->CTRL)SysTick_Handler();}
void bitn(int l){for(int i=0;i<100;i++)step(l);}
void send(int c,int badp,int bads){bitn(1);int p=0;for(int i=0;i<8;i++){int b=c>>i&1;p^=b;bitn(b);}bitn(p^badp);bitn(!bads);bitn(0);bitn(0);}
int main(){EXTI->IMR=1<<13;send('A',0,0);send(0xFF,0,0);send('C',1,0);send('D',0,1);send(0,0,0);send('z',0,0);printf("n=%d %02x %02x %c %c %02x %c\n",nbCar,Recu[0],Recu[1],Recu[2],Recu[3],Recu[4],Recu[5]);}
