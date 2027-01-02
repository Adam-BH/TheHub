volatile uint8_t car, buf[20];
volatile uint32_t ms;

void init(void) {
  // 1. horloges : AFIO, port A, USART1, puis DMA1
  RCC->APB2ENR |= (1u << 0) | (1u << 2) | (1u << 14);
  RCC->AHBENR  |= 1u << 0;
  // 2. broches : PA0 entrée flottante, PA5 sortie, PA9 TX, PA10 RX
  GPIOA->CRL = (GPIOA->CRL & ~((0xFu << 0) | (0xFu << 20))) | (0x4u << 0) | (0x2u << 20);
  GPIOA->CRH = (GPIOA->CRH & ~(0xFFu << 4)) | (0x4Bu << 4);
  // 3. bouton PA0 : ligne 0, port A, front montant, autorisée
  AFIO->EXTICR[0] &= ~(0xFu << 0);
  EXTI->RTSR |= 1u << 0;
  EXTI->IMR  |= 1u << 0;
  // 4. DMA1 canal 5 : USART1 -> buf, circulaire, HT et TC
  DMA1_Channel5->CPAR  = 0x40013804;
  DMA1_Channel5->CMAR  = (uint32_t) buf;
  DMA1_Channel5->CNDTR = 20;
  DMA1_Channel5->CCR   = 0x00A6;
  DMA1_Channel5->CCR  |= 1;
  // 5. USART1 : 9600 bit/s à 72 MHz, émission, réception par DMA (sinon CR1 bit 5 = RXNEIE)
  USART1->BRR = 7500;
  USART1->CR3 = 1u << 6;
  USART1->CR1 = (1u << 13) | (1u << 3) | (1u << 2);
  // 6. priorités (groupe 4), NVIC, puis SysTick à 1 ms
  SCB->AIRCR = (0x05FAu << 16) | (3u << 8);
  NVIC->IP[6]  = 2u << 4;             // EXTI0
  NVIC->IP[15] = 1u << 4;             // DMA1 canal 5
  NVIC->ISER[0] = (1u << 6) | (1u << 15);
  SysTick->LOAD = 72000 - 1;
  SysTick->VAL  = 0;
  SysTick->CTRL = 7;
}
void EXTI0_IRQHandler(void)  { EXTI->PR = 1u << 0;  GPIOA->ODR ^= 1u << 5; }
void SysTick_Handler(void)   { ms++; }
void DMA1_Channel5_IRQHandler(void) {
  if (DMA1->ISR & (1u << 18)) { DMA1->IFCR = 1u << 18;  /* traiter buf[0]  à buf[9]  */ }
  if (DMA1->ISR & (1u << 17)) { DMA1->IFCR = 1u << 17;  /* traiter buf[10] à buf[19] */ }
}
