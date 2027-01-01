// 1. Allumer PA5 pendant 1 s après un appui, sans Delay   (SysTick à 1 ms)
volatile uint32_t reste = 0;
void EXTI0_IRQHandler(void) {
  EXTI->PR = 1u << 0;
  GPIOA->BSRR = 1u << 5;  reste = 1000;
}
void tick_led(void) {                      // dans SysTick_Handler
  if (reste != 0 && --reste == 0) GPIOA->BRR = 1u << 5;
}

// 2. Faire clignoter PA5 : change toutes les 500 ms
volatile uint32_t ms = 0;
void tick_clignote(void) {
  if (++ms >= 500) { ms = 0; GPIOA->ODR ^= 1u << 5; }
}

// 3. PWM logiciel sur PB0 : à 1 pendant "haut" ticks sur "periode"
volatile uint32_t k = 0, haut = 3, periode = 10;
void tick_pwm(void) {
  if (k == 0)    GPIOB->BSRR = 1u << 0;
  if (k == haut) GPIOB->BRR  = 1u << 0;
  if (++k == periode) k = 0;
}

// 4. Mesurer la durée à 1 de PA1 (EXTI1 sur les DEUX fronts)
volatile uint32_t temps = 0, debut, largeur;   // temps++ dans SysTick
void EXTI1_IRQHandler(void) {
  EXTI->PR = 1u << 1;
  if (GPIOA->IDR & (1u << 1)) debut = temps;   // vient de monter
  else                        largeur = temps - debut;
}

// 5. Recevoir un message jusqu'à '\n', puis prévenir main
volatile char msg[32]; volatile uint8_t n = 0, pret = 0;
void USART1_IRQHandler(void) {
  if (USART1->SR & (1u << 5)) {
    char c = USART1->DR;                   // lire DR efface RXNE
    if (c == '\n') { msg[n] = 0; n = 0; pret = 1; }
    else if (n < 31) msg[n++] = c;
  }
}
