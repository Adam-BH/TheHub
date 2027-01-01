void HAL_GPIO_Init(GPIO_TypeDef *GPIOx, GPIO_InitTypeDef *S) {   // F1
  uint32_t cfg = (S->Mode << 2) | S->Speed;      // quartet CNF MODE
  uint32_t mL = 0, cL = 0, mH = 0, cH = 0;
  for (int p = 0; p < 16; p++)
    if (S->Pin & (1u << p)) {                    // cette pin est-elle demandée ?
      if (p < 8) { mL |= 0xFu << (4*p);     cL |= cfg << (4*p); }
      else       { mH |= 0xFu << (4*(p-8)); cH |= cfg << (4*(p-8)); }
    }
  GPIOx->CRL = (GPIOx->CRL & ~mL) | cL;          // un seul passage par registre
  GPIOx->CRH = (GPIOx->CRH & ~mH) | cH;
}
