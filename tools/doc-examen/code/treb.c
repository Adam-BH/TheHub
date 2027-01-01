#include "mock.h"
int n;void action(){n++;}
#include "reb.c"
void front(){EXTI->PR=1<<4;if(EXTI->IMR>>4&1)EXTI4_IRQHandler();}
int main(){EXTI->IMR=1<<4;for(int t=0;t<200000;t++){if(t==10||t==5000||t==20000||t==39000||t==90000||t==91000)front();SysTick_Handler();}printf("actions=%d\n",n);}
