volatile uint8_t  mesure = 0;              // 1 entre 'G' et 'S'
volatile uint32_t nbFronts, tTot, tLow;    // fronts de out1, durées en µs
volatile float    taux;                    // le résultat

void USART2_IRQHandler(void) {             // RXNE : un caractère est arrivé
  if (USART2->SR & (1u << 5)) {
    uint8_t c = USART2->DR;                // lire DR efface RXNE
    if (c == 'G') { nbFronts = 0; tTot = 0; tLow = 0; mesure = 1; }
    if (c == 'S' && mesure) {
      mesure = 0;
      float facteur = (nbFronts % 2 == 0) ? nbFronts / 2.0f : nbFronts / 3.0f;
      if (tTot != 0) taux = (tLow * 100.0f / tTot) * facteur;
    }
  }
}

void EXTI15_10_IRQHandler(void) {          // front montant de out1 (PC13)
  if (EXTI->PR & (1u << 13)) {
    EXTI->PR = 1u << 13;
    if (mesure) nbFronts++;
  }
}

void SysTick_Handler(void) {               // toutes les 1 µs
  if (!mesure) return;
  tTot++;
  if ((GPIOA->IDR & (1u << 12)) == 0) tLow++;   // out2 (PA12) est à 0
}
