#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
typedef struct{volatile uint32_t IMR,EMR,RTSR,FTSR,SWIER,PR;}E_; typedef struct{volatile uint32_t CRL,CRH,IDR,ODR,BSRR,BRR;}G_; typedef struct{volatile uint32_t CTRL;}S_;
E_ e_,*EXTI=&e_;G_ b_,c_,*GPIOB=&b_,*GPIOC=&c_;S_ s_,*SysTick=&s_;uint32_t SystemCoreClock=20000000;
uint32_t SysTick_Config(uint32_t n){assert(n==20);SysTick->CTRL=7;return 0;}
