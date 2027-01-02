void usart1_init(void) {
  RCC->APB2ENR |= (1u << 2) | (1u << 14);              // horloges : GPIOA, USART1
  GPIOA->CRH = (GPIOA->CRH & ~(0xFFu << 4)) | (0x4Bu << 4);   // PA9 TX = B, PA10 RX = 4
  USART1->BRR = SystemCoreClock / 9600;                // vitesse
  USART1->CR1 = (1u << 13) | (1u << 3) | (1u << 2) | (1u << 5);   // UE, TE, RE, RXNEIE
  NVIC->ISER[1] = 1u << 5;                             // IRQ 37
}
void USART1_IRQHandler(void) {
  if (USART1->SR & (1u << 5)) { c = USART1->DR; }      // RXNE : lire DR l'efface
}
