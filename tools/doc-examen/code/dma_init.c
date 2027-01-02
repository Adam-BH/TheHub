void copier(uint32_t de, uint32_t vers, uint16_t n, uint32_t ccr) {
  RCC->AHBENR |= 1u << 0;            // horloge de DMA1
  DMA1_Channel1->CCR   = 0;          // arrêté : obligatoire pour écrire la suite
  DMA1_Channel1->CPAR  = de;         // avec DIR = 0
  DMA1_Channel1->CMAR  = vers;
  DMA1_Channel1->CNDTR = n;
  DMA1_Channel1->CCR   = ccr;        // 0x40C2 : octets, mémoire -> mémoire, TC
  DMA1_Channel1->CCR  |= 1;          // EN en dernier
}
