#include "mock2.h"
#define val1 50
#define val2 100
#include "moy.c"
int main(){S=val1;for(int i=0;i<20;i++)Data_received[i]=i<10?60:120;
 DMA1->ISR=1<<18;DMA1_Channel5_IRQHandler();hw(GPIOA);printf("%d ",GPIOA->ODR>>5&1);EXTI3_IRQHandler();
 DMA1->ISR=1<<18;DMA1_Channel5_IRQHandler();hw(GPIOA);printf("%d ",GPIOA->ODR>>5&1);
 DMA1->ISR=1<<17;DMA1_Channel5_IRQHandler();hw(GPIOA);printf("%d  attendu 1 0 1\n",GPIOA->ODR>>5&1);}
