#include "mock2.h"
#include "pm25.c"
void rcv(char c){USART2->DR=c;USART2->SR|=32;USART2_IRQHandler();USART2->SR&=~32;}
int main(){for(int r=0;r<2;r++){for(int t=0;t<50;t++)SysTick_Handler();rcv('G');int n=r?9:8;for(int t=0;t<1000;t++){GPIOA->IDR=(t<700)?1<<12:0;if(t%100==5&&t/100<n){EXTI->PR|=1<<13;EXTI15_10_IRQHandler();EXTI->PR&=~(1<<13);}SysTick_Handler();}rcv('S');printf("n=%u tot=%u low=%u taux=%.2f attendu %.2f\n",nbFronts,tTot,tLow,taux,30.0*(r?3:4));}}
