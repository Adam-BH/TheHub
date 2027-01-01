void Desactivate_Int(void) {
  EXTI->IMR &= ~((1u << 6) | (1u << 8));   // plus d'interruption depuis PA6 et PA8
  EXTI->PR   =  (1u << 6) | (1u << 8);     // efface : on écrit 1, avec = et pas |=
}
void Reactivate_Int(void) {
  EXTI->PR   =  (1u << 6) | (1u << 8);     // oublie les rebonds arrivés entre-temps
  EXTI->IMR |=  (1u << 6) | (1u << 8);
}
