#include "mock2.h"
#define __disable_irq()
#define __enable_irq()
#define __WFI()
#include "feu.c"
int main(){SetLights(GoW);int p=-1;int in[]={0,2,3,3,0,1};for(int t=0;t<200000;t++){if(t%33000==0){GPIOC->IDR=in[(t/33000)%6]<<8;EXTI9_5_IRQHandler();}SysTick_Handler();boucle();int v=(GPIOB->ODR>>5&7)*10+(GPIOA->ODR>>3&7);if(v!=p){printf("%ds:%02d(in%u) ",t/1000,v,InputVal);p=v;}}puts("");}
