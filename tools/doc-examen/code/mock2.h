#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
typedef struct{volatile uint32_t IMR,EMR,RTSR,FTSR,SWIER,PR;}E_;typedef struct{volatile uint32_t CRL,CRH,IDR,ODR,BSRR,BRR;}G_;typedef struct{volatile uint32_t CTRL;}S_;typedef struct{volatile uint32_t SR,DR;}U_;
typedef struct{volatile uint32_t ISR,IFCR;}D_;typedef struct{volatile uint32_t CCR,CNDTR,CPAR,CMAR;}C_;
E_ e_,*EXTI=&e_;G_ a_,b_,c_,*GPIOA=&a_,*GPIOB=&b_,*GPIOC=&c_;S_ s_,*SysTick=&s_;U_ u1_,u2_,*USART1=&u1_,*USART2=&u2_;D_ d_,*DMA1=&d_;C_ ch5_,*DMA1_Channel5=&ch5_;uint32_t SystemCoreClock=20000000;
uint32_t SysTick_Config(uint32_t n){SysTick->CTRL=7;return 0;}
/* applique BSRR/BRR sur ODR comme le matériel */
static void hw(G_*g){uint32_t s=g->BSRR;g->ODR&=~(s>>16);g->ODR|=s&0xFFFF;g->ODR&=~g->BRR;g->BSRR=g->BRR=0;}
