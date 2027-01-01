volatile uint8_t  *buf;
volatile uint32_t len, iCar, us;
volatile uint8_t  phase, occupe;           // phase : 0 = start, 1 à 8 = données, 9 = stop

void Envoyer(uint8_t *data, uint32_t n) {  // appelée par main : elle lance, puis rend la main
  buf = data; len = n; iCar = 0; phase = 0; us = 0; occupe = 1;
  SysTick_Config(SystemCoreClock / 1000000);
}

void SysTick_Handler(void) {
  if (us == 0) {                           // début d'un bit : on pose son niveau
    uint8_t niveau;
    if (phase == 0)      niveau = 0;                             // start
    else if (phase <= 8) niveau = (buf[iCar] >> (phase - 1)) & 1;
    else                 niveau = 1;                             // stop
    GPIOB->BSRR = niveau ? (1u << 6) : (1u << 22);               // PB6 à 1 ou à 0
  }
  if (++us < T) return;                    // le bit n'est pas fini
  us = 0;
  if (++phase > 9) {                       // caractère terminé
    phase = 0;
    if (++iCar == len) { SysTick->CTRL = 0; occupe = 0; }
  }
}
