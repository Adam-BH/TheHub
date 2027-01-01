#define GoW 0
#define SlowW 1
#define GoS 2
#define SlowS 3
typedef struct {
  uint8_t West, South;                     // R Y G : 4 rouge, 2 jaune, 1 vert
  uint8_t Waitsec;
  uint8_t next[4];                         // indice = entrée PC9 PC8
} Etat;
const Etat FSM[4] = {
  { 1, 4, 30, { GoW, GoW,   SlowW, SlowW } },   // GoW
  { 2, 4,  5, { GoS, GoS,   GoS,   GoS   } },   // SlowW
  { 4, 1, 30, { GoS, SlowS, GoS,   SlowS } },   // GoS
  { 4, 2,  5, { GoW, GoW,   GoW,   GoW   } } }; // SlowS

volatile uint32_t TimeCnt = 0, InputVal = 0;    // partagées ISR / main

void SetLights(uint8_t s) {                // West : PB7-PB5, South : PA5-PA3
  GPIOB->ODR = (GPIOB->ODR & ~(7u << 5)) | (FSM[s].West  << 5);
  GPIOA->ODR = (GPIOA->ODR & ~(7u << 3)) | (FSM[s].South << 3);
}
void SysTick_Handler(void) { TimeCnt++; }  // 1 ms : moitié haute, très courte

void EXTI9_5_IRQHandler(void) {            // PC8, PC9 : fronts montants et descendants
  EXTI->PR = (1u << 8) | (1u << 9);
  InputVal = (GPIOC->IDR >> 8) & 3;
}
void boucle(void) {                        // dans while(1) de main : moitié basse
  static uint8_t s = GoW;
  uint32_t snapshot, attente = FSM[s].Waitsec * 1000u;
  __disable_irq();                         // section critique : lire, tester, remettre à 0
  snapshot = TimeCnt;
  if (snapshot >= attente) TimeCnt = 0;
  __enable_irq();
  if (snapshot >= attente) { s = FSM[s].next[InputVal]; SetLights(s); }
  __WFI();                                 // dort jusqu'à la prochaine interruption
}
