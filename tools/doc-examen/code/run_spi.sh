for f in spi.c spi_tick.c; do sed -E 's/GPIOB->BSRR *= *([^;]+);/SB(\1);/g; s/GPIOB->BRR *= *([^;]+);/RB(\1);/g' $f > i_$f; done
sed 's/"spi.c"/"i_spi.c"/;s/"spi_tick.c"/"i_spi_tick.c"/;s/uint32_t N=5;/uint32_t N=5;void SB(uint32_t x){GPIOB->ODR|=x;}void RB(uint32_t x){GPIOB->ODR\&=~x;}/' tspi.c > i_t.c; gcc -w -o tspi i_t.c && ./tspi
