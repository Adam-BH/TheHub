#include <stdint.h>
typedef volatile uint32_t R;
typedef struct { R CRL, CRH, IDR, ODR, BSRR, BRR, LCKR; } GPIO_TypeDef;
typedef struct { R EVCR, MAPR, EXTICR[4]; } AFIO_TypeDef;
typedef struct { R IMR, EMR, RTSR, FTSR, SWIER, PR; } EXTI_TypeDef;
typedef struct { R CR, CFGR, CIR, APB2RSTR, APB1RSTR, AHBENR, APB2ENR, APB1ENR; } RCC_TypeDef;
typedef struct { R SR, DR, BRR, CR1, CR2, CR3, GTPR; } USART_TypeDef;
typedef struct { R CCR, CNDTR, CPAR, CMAR; } DMA_Channel_TypeDef;
typedef struct { R ISR, IFCR; } DMA_TypeDef;
typedef struct { R CTRL, LOAD, VAL, CALIB; } SysTick_Type;
typedef struct { R ISER[8], R0[24], ICER[8], R1[24], ISPR[8], R2[24], ICPR[8], R3[24],
                 IABR[8], R4[56]; volatile uint8_t IP[240]; } NVIC_Type;
typedef struct { R CPUID, ICSR, VTOR, AIRCR, SCR, CCR; volatile uint8_t SHP[12]; } SCB_Type;

#define RCC      ((RCC_TypeDef*)   0x40021000)
#define AFIO     ((AFIO_TypeDef*)  0x40010000)
#define EXTI     ((EXTI_TypeDef*)  0x40010400)
#define GPIOA    ((GPIO_TypeDef*)  0x40010800)
#define GPIOB    ((GPIO_TypeDef*)  0x40010C00)
#define GPIOC    ((GPIO_TypeDef*)  0x40011000)
#define USART1   ((USART_TypeDef*) 0x40013800)
#define USART2   ((USART_TypeDef*) 0x40004400)
#define DMA1     ((DMA_TypeDef*)   0x40020000)
#define DMA1_Channel1  ((DMA_Channel_TypeDef*) 0x40020008)   // canal x : + 0x14 * (x - 1)
#define DMA1_Channel5  ((DMA_Channel_TypeDef*) 0x40020058)
#define SysTick  ((SysTick_Type*)  0xE000E010)
#define NVIC     ((NVIC_Type*)     0xE000E100)
#define SCB      ((SCB_Type*)      0xE000ED00)
#define __disable_irq()  __asm volatile ("cpsid i")
#define __enable_irq()   __asm volatile ("cpsie i")
