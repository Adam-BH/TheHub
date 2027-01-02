uint8_t Data_received[20];                 // 2 x 10 : une moitié se remplit, l'autre se traite
volatile uint8_t S;                        // seuil, S = val1 dans main

void config_DMA(void) {                    // avant : RCC->AHBENR |= 1 (horloge DMA1)
  DMA1_Channel5->CPAR  = (uint32_t) &USART1->DR;      // 0x40013804
  DMA1_Channel5->CMAR  = (uint32_t) Data_received;
  DMA1_Channel5->CNDTR = 20;
  DMA1_Channel5->CCR   = 0x00A6;           // MINC, CIRC, HTIE, TCIE, 8 bits
  DMA1_Channel5->CCR  |= 1;                // EN en dernier
}                                          // + USART1->CR3 |= 1 << 6 (DMAR)

void traiter(uint8_t *p) {
  uint32_t somme = 0;
  for (int i = 0; i < 10; i++) somme += p[i];
  if (somme / 10 > S) GPIOA->BSRR = 1u << 5;     // LED PA5 allumée
  else                GPIOA->BRR  = 1u << 5;
}

void DMA1_Channel5_IRQHandler(void) {      // HT et TC : même handler
  if (DMA1->ISR & (1u << 18)) { DMA1->IFCR = 1u << 18; traiter(&Data_received[0]);  }
  if (DMA1->ISR & (1u << 17)) { DMA1->IFCR = 1u << 17; traiter(&Data_received[10]); }
}

void EXTI3_IRQHandler(void) {              // bouton PB3
  EXTI->PR = 1u << 3;
  S = (S == val1) ? val2 : val1;
}
