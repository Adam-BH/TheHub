#define T (1000 / N)                       // durée d'un bit, en µs
volatile uint32_t us, attente;
volatile uint8_t  car, parite, nbBits, nbCar, Recu[20];

void EXTI15_10_IRQHandler(void) {          // front montant = bit de start
  EXTI->IMR &= ~(1u << 13);                // les données ont aussi des fronts : on coupe
  EXTI->PR = 1u << 13;                     // on efface le flag (écrire 1)
  car = 0; parite = 0; nbBits = 0; us = 0;
  attente = T + T / 2;                     // 1,5 bit : on lira au milieu du bit 0
  SysTick_Config(SystemCoreClock / 1000000);   // une interruption par µs
}

void SysTick_Handler(void) {
  if (++us < attente) return;              // pas encore : on sort tout de suite
  us = 0; attente = T;
  uint8_t bit = (GPIOC->IDR >> 13) & 1;
  if (nbBits < 8) {                        // 8 bits de données, poids faible d'abord
    car |= bit << nbBits;
    parite ^= bit;
  } else if (nbBits == 8) {                // parité
    if (bit != parite) car = 'P';
  } else {                                 // stop
    if (bit != 1) car = 'S';
    SysTick->CTRL = 0;                     // fin du caractère : on arrête l'horloge
    Recu[nbCar++] = car;
    if (nbCar < 20) {                      // on attend le prochain start
      EXTI->PR  = 1u << 13;                // oublie les fronts vus pendant la trame
      EXTI->IMR |= 1u << 13;
    }
    return;
  }
  nbBits++;
}
