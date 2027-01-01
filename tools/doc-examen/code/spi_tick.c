void spi_tick(void) {                      // appelée toutes les 1 µs
  if (!occupe) return;
  uint32_t duree = (etape == DEBUT || etape == FIN) ? 2 * N : N;
  if (++us < duree) return;                // l'étape n'est pas finie : on sort
  us = 0;
  switch (etape) {
    case DEBUT: poser_bit(); etape = BAS; break;          // 1er bit, SCLK reste à 0
    case BAS:   GPIOB->BSRR = 1u << 7; etape = HAUT; break;   // front montant : lu
    case HAUT:  GPIOB->BRR = 1u << 7;                     // front descendant
                if (--iBit < 0) { iBit = 7; iByte++; }
                if (iByte < Len) { poser_bit(); etape = BAS; }
                else etape = FIN;
                break;
    case FIN:   GPIOB->BSRR = 1u << 5; occupe = 0;        // /SS = 1 : terminé
  }
}
