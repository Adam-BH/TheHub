volatile uint32_t rebond;                  // µs restantes, 0 = bouton libre

void EXTI4_IRQHandler(void) {
  if (EXTI->PR & (1u << 4)) {
    action();                              // le premier front compte
    EXTI->IMR &= ~(1u << 4);               // on n'écoute plus la ligne 4
    EXTI->PR = 1u << 4;
    rebond = 40000;                        // 40 ms avec un SysTick à 1 µs
  }
}

void SysTick_Handler(void) {
  if (rebond != 0 && --rebond == 0) {
    EXTI->PR = 1u << 4;                    // jette les fronts arrivés entre-temps
    EXTI->IMR |= 1u << 4;                  // on écoute à nouveau
  }
}
