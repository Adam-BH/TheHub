// N, Len et data_To_Send sont donnés par le sujet (T = 2*N microsecondes)
enum { DEBUT, BAS, HAUT, FIN };            // où en est le chronogramme
volatile uint8_t  etape, occupe = 0;
volatile uint32_t us, iByte;
volatile int8_t   iBit;

void poser_bit(void) {                     // MOSI = bit iBit de l'octet en cours
  if ((data_To_Send[iByte] >> iBit) & 1) GPIOB->BSRR = 1u << 6;
  else                                   GPIOB->BRR  = 1u << 6;
}

void SPI_Send(void) {                      // appelée par main : lance et rend la main
  iByte = 0; iBit = 7; us = 0; etape = DEBUT;
  GPIOB->BRR = (1u << 7) | (1u << 5);      // SCLK = 0, /SS = 0 : l'esclave écoute
  occupe = 1;
  SysTick_Config(SystemCoreClock / 1000000);   // une interruption par µs
}
