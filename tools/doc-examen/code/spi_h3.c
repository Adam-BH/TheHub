volatile uint32_t rebond = 0;              // µs restantes, 0 = boutons libres

void EXTI9_5_IRQHandler(void) {            // PA6 et PA8 : même handler
  uint32_t qui = EXTI->PR & ((1u << 6) | (1u << 8));
  Desactivate_Int();                       // masque les lignes 6 et 8, efface PR
  if ((qui & (1u << 6)) && N >= 4)   N = N / 2;   // débit x 2, 400 kbit/s au plus
  if ((qui & (1u << 8)) && N <= 250) N = N * 2;   // débit / 2, 1 kbit/s au moins
  rebond = 100;                            // 100 µs de silence
}

void SysTick_Handler(void) {               // 1 µs, jamais arrêté : 2 travaux
  spi_tick();
  if (rebond != 0 && --rebond == 0) Reactivate_Int();
}
