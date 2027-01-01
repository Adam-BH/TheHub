#include "mock2.h"
typedef G_ GPIO_TypeDef;typedef struct{uint32_t Pin,Mode,Speed;}GPIO_InitTypeDef;
#include "init.c"
#include "lcd.c"
int main(){GPIOA->CRL=0x44444444;GPIOA->CRH=0x44444444;GPIO_InitTypeDef s={(1<<5)|(1<<9),0,1};HAL_GPIO_Init(GPIOA,&s);printf("%08X %08X attendu 44144444 44444414\n",GPIOA->CRL,GPIOA->CRH);
Lcd_TypeDef L={0xCC,0xFF};Lcd_InitTypeDef q={LCD0|LCD2,1,2};LcdInit(&L,&q);printf("%04X %04X attendu 00DD 00EE  size %zu col %08X\n",L.ModeReg,L.PalReg,sizeof L,30u<<20|20u<<10|10);}
