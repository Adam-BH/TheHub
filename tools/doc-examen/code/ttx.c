#include "mock.h"
#define T 100
#include "tx.c"
int main(){uint8_t d[]="Ok!";Envoyer(d,3);int lvl=1,k=0;char o[9]={0};int w[3000];while(occupe){GPIOB->BSRR=0;SysTick_Handler();if(GPIOB->BSRR==1u<<6)lvl=1;if(GPIOB->BSRR==1u<<22)lvl=0;w[k++]=lvl;}
for(int c=0;c<3;c++){int s=c*1000;assert(w[s+50]==0&&w[s+950]==1);for(int b=0;b<8;b++)o[c]|=w[s+150+b*100]<<b;}printf("%s ticks=%d ctrl=%d\n",o,k,SysTick->CTRL);}
