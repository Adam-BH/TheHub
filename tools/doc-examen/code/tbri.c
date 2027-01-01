#include "mock2.h"
#include "briques.c"
int main(){GPIOA->ODR=0;EXTI0_IRQHandler();hw(GPIOA);int c=0;while(GPIOA->ODR&32){tick_led();hw(GPIOA);c++;}printf("led %d ticks\n",c);
 int ch=0,p=0;for(int i=0;i<2000;i++){tick_clignote();int v=GPIOA->ODR>>5&1;if(v!=p)ch++;p=v;}printf("bascules %d\n",ch);
 int h=0;for(int i=0;i<100;i++){tick_pwm();hw(GPIOB);h+=GPIOB->ODR&1;}printf("pwm %d/100\n",h);
 temps=10;GPIOA->IDR=2;EXTI1_IRQHandler();temps=47;GPIOA->IDR=0;EXTI1_IRQHandler();printf("largeur %u\n",largeur);
 for(const char*s="Bonjour\n";*s;s++){USART1->SR=32;USART1->DR=*s;USART1_IRQHandler();}printf("%s %d\n",(char*)msg,pret);}
