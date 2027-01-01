#define LcdCtrl0_Base 0x2000A000
#define LcdCtrl1_Base 0x2000B000
typedef struct {                 // même ordre et mêmes tailles que les offsets
  volatile uint16_t ModeReg;     // 0x00
  volatile uint16_t PalReg;      // 0x02
  volatile uint32_t PosPixReg;   // 0x04
  volatile uint32_t CodeColReg;  // 0x08
} Lcd_TypeDef;
#define LcdCtrl0 ((Lcd_TypeDef*) LcdCtrl0_Base)
#define LcdCtrl1 ((Lcd_TypeDef*) LcdCtrl1_Base)

#define LCD0 0x01                // un bit par écran : on peut écrire LCD0 | LCD2
#define LCD1 0x02
#define LCD2 0x04
#define LCD3 0x08

typedef struct { uint8_t Lcd_Id, Lcd_Mode, Lcd_Palette; } Lcd_InitTypeDef;

void LcdInit(Lcd_TypeDef *L, Lcd_InitTypeDef *S) {
  uint16_t masque = 0, mode = 0, pal = 0;
  for (int i = 0; i < 4; i++)
    if ((S->Lcd_Id & (1u << i)) != 0) {          // parenthèses obligatoires
      masque |= 3u << (2*i);                     // 2 bits par écran
      mode   |= S->Lcd_Mode    << (2*i);
      pal    |= S->Lcd_Palette << (2*i);
    }
  L->ModeReg = (L->ModeReg & ~masque) | mode;    // les autres écrans ne bougent pas
  L->PalReg  = (L->PalReg  & ~masque) | pal;
}
