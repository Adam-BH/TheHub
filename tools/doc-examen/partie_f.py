from core import *
def quart():
    o='';u=43
    for i in range(8):
        x=14+i*u*2;o+=f'<rect x="{x}" y="20" width="{u*2}" height="28" fill="{FILL[1] if i%2 else "#fff"}" stroke="{INK}"/>'+T(x+u,15,f'bits {31-4*i}-{28-4*i}',8.5,f='m')+T(x+u,38,f'pin {7-i} / {15-i}',10.5,w=600)
    return svg(720,52,o)
page('gpio','F','GPIO par registres (STM32F1)',p('<b>4 étapes, toujours les mêmes.</b> 1. Adresse = base + offset. 2. Horloge du port. 3. Mode : effacer 4 bits, puis les écrire. 4. Lire ou écrire.')+quart()
+p('<b>CRL</b> : pins 0 à 7. <b>CRH</b> : pins 8 à 15. Décalage = <b>4 × (pin % 8)</b>. Chaque quartet = CNF (2 bits) puis MODE (2 bits).')
+two(tb([['Mode','Quartet','Hexa'],['Entrée analogique','0000','0x0'],['Entrée flottante (reset)','0100','0x4'],['Entrée pull-up ou pull-down','1000','0x8'],['Sortie push-pull 10 / 2 / 50 MHz','0001 / 0010 / 0011','1 / 2 / 3'],['Sortie open-drain 10 / 2 / 50 MHz','0101 / 0110 / 0111','5 / 6 / 7'],['Alternative push-pull 10 / 2 / 50','1001 / 1010 / 1011','9 / A / B'],['Alternative open-drain 10 / 2 / 50','1101 / 1110 / 1111','D / E / F']],[48,32,20],'s n'),
tb([['Registre','Offset','Rôle'],['CRL','0x00','mode des pins 0 à 7'],['CRH','0x04','mode des pins 8 à 15'],['IDR','0x08','lire (lecture seule)'],['ODR','0x0C','écrire les 16 pins'],['BSRR','0x10','bit n : pin à 1 · bit n + 16 : pin à 0'],['BRR','0x14','bit n : pin à 0']],[20,18,62],'s n')+p('Pull-up : quartet 1000 et ODR bit n = 1. Pull-down : ODR bit n = 0.'))
+code('''#define RCC_APB2ENR (*(volatile uint32_t*) 0x40021018)
#define GPIOA_CRL   (*(volatile uint32_t*) 0x40010800)
#define GPIOA_IDR   (*(volatile uint32_t*) 0x40010808)
#define GPIOC_CRH   (*(volatile uint32_t*) 0x40011004)
#define GPIOC_BSRR  (*(volatile uint32_t*) 0x40011010)
#define GPIOC_BRR   (*(volatile uint32_t*) 0x40011014)

RCC_APB2ENR |= (1u << 2) | (1u << 4);    // horloges de A (bit 2) et C (bit 4)
GPIOC_CRH &= ~(0xFu << 4);               // PC9 : 4 x (9 - 8) = 4
GPIOC_CRH |=  (0x2u << 4);               // sortie push-pull 2 MHz
GPIOA_CRL &= ~(0xFu << 8);               // PA2 : 4 x 2 = 8
GPIOA_CRL |=  (0x4u << 8);               // entrée flottante
while (1) {
  if (GPIOA_IDR & (1u << 2)) GPIOC_BSRR = 1u << 9;   // PC9 = 1
  else                       GPIOC_BRR  = 1u << 9;   // PC9 = 0
}''',['4','8','9','2','0x2u','0x4u'],'Modèle complet : PC9 suit PA2',cls='s')
+h('Exercice 01 : clavier et afficheur, résolu')
+p('PA0 touche appuyée (entrée), PA1 LED, PB8 à PB11 code de la touche, PB0 à PB7 afficheur.')
+code('''RCC->APB2ENR |= 0x0C;                                   // ports A et B
GPIOA->CRL = (GPIOA->CRL & ~0xFFu) | 0x14;              // PA1 sortie, PA0 entrée
GPIOB->CRL = 0x11111111;                                // 8 sorties
GPIOB->CRH = (GPIOB->CRH & ~0xFFFFu) | 0x4444;          // PB8 à PB11 entrées
while (1) {
  if (GPIOA->IDR & 0x01) {
    GPIOA->BSRR = 1u << 1;                              // LED allumée
    uint8_t touche = (GPIOB->IDR >> 8) & 0x0F;          // 4 bits ramenés en bas
    if (touche == code) { GPIOB->BSRR = 0x3F; GPIOB->BRR = 0xC0; }   // « 0 »
    else                { GPIOB->BSRR = 0x76; GPIOB->BRR = 0x89; }   // « H »
  } else GPIOA->BRR = 1u << 1;
}''',cls='s')
+note('ecart','Le corrigé échange les ports A et B dans la boucle. Et '+c('RCC |= 0x04')+' active le port A, pas le C : pour C c’est 0x10.')
+note('piege','Bouton vers la masse : pull-<b>up</b>, appuyé = 0. Bouton vers 3,3 V : pull-<b>down</b>, appuyé = 1. La vitesse (MHz) n’a de sens qu’en sortie.'),
si='il faut configurer ou lire un pin avec CRL, CRH, IDR, ODR, BSRR.',idx=['GPIO','CRL, CRH','IDR','ODR','BSRR','BRR','RCC, horloge','push-pull, open-drain','pull-up, pull-down','Exercice 01','7 segments'])

page('masques','F','Masques, HAL GPIO et fonction Init',
tb([['But','Code','Pourquoi'],
['Bit n à 1',c('REG |= 1u << n;'),'OU avec 1 force à 1'],
['Bit n à 0',c('REG &= ~(1u << n);'),'ET avec 0 force à 0'],
['Inverser le bit n',c('REG ^= 1u << n;'),'OU exclusif avec 1'],
['Champ de k bits à la position s',c('REG = (REG & ~(M << s)) | (v << s);'),'M = k uns : 1, 3, 7, F. Effacer, puis écrire'],
['Tester le bit n',c('if (REG & (1u << n))'),'vaut 0 ou 2ⁿ, <b>jamais</b> 1'],
['Lire un champ',c('v = (REG >> s) & M;'),'on ramène en bas, puis on garde k bits'],
['N premières pins de ODR = VAL',c('ODR = (ODR & ~((1u<<N)-1)) | VAL;'),'2 accès mémoire'],
['Pareil, sans lecture',c('BSRR = VAL; BRR = ~VAL & ((1u<<N)-1);'),'2 écritures, rien à relire'],
['Registres à écriture de 1',c('REG = 1u << n;'),'jamais '+c('|=')+' sur BSRR, BRR, PR, ICER, ICPR, IFCR']],[27,40,33],'n s')
+two(note('piege',c('~0xFu << s')+' est faux : '+c('~')+' passe avant '+c('<<')+'. Écris '+c('~(0xFu << s)')+'.'),note('piege',c('x & m != 0')+' est faux : '+c('!=')+' passe avant '+c('&')+'. Écris '+c('(x & m) != 0')+'. Et '+c('2^6')+' en C est un XOR.'))
+h('GPIO avec la HAL')
+two(code('''GPIO_InitTypeDef s = {0};
__HAL_RCC_GPIOD_CLK_ENABLE();
s.Pin   = GPIO_PIN_12 | GPIO_PIN_13;
s.Mode  = GPIO_MODE_OUTPUT_PP;
s.Pull  = GPIO_NOPULL;
s.Speed = GPIO_SPEED_FREQ_LOW;
HAL_GPIO_Init(GPIOD, &s);    // ne pas oublier &''',['GPIOD','GPIO_PIN_12','GPIO_PIN_13','GPIO_MODE_OUTPUT_PP'],cls='s'),
code('''if (HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_1)) { }
HAL_GPIO_WritePin(GPIOD, GPIO_PIN_12, 1);
HAL_GPIO_TogglePin(GPIOD, GPIO_PIN_13);
HAL_Delay(500);           // ms, hors handler''',cls='s')+p('Modes : '+c('INPUT')+', '+c('OUTPUT_PP')+', '+c('OUTPUT_OD')+', '+c('AF_PP')+', '+c('AF_OD')+', '+c('ANALOG')+', '+c('IT_RISING')+', '+c('IT_FALLING')+', '+c('IT_RISING_FALLING')+'.'))
+h('Écrire HAL_GPIO_Init soi-même')+code('init.c',cls='s')
+p('<b>Version naïve</b> : 4 accès par pin, donc 4n. <b>Version ci-dessus</b> : on prépare masque et valeur dans des variables, puis 4 accès en tout (2 lectures, 2 écritures). Les diapos en comptent 8, avec '+c('&=')+' puis '+c('|=')+'.')
+h('Pourquoi GPIOC->CRH fonctionne')+code('''typedef struct { volatile uint32_t CRL, CRH, IDR, ODR, BSRR, BRR, LCKR; } GPIO_TypeDef;
#define GPIOC ((GPIO_TypeDef*) 0x40011000)''',cls='s')
+p('Chaque champ fait 4 octets, dans l’<b>ordre</b> des offsets. Le compilateur calcule donc base + 0x04 pour CRH. Un trou dans les offsets = un champ '+c('RESERVED')+'.')
+p('<b>DS 2026, exercice 3.</b> Écrire VAL sur les N premiers bits de ODR. <b>Correct</b> : '+c('&= ~M')+' puis '+c('|= VAL')+' (4 accès) ; une variable intermédiaire (2 accès) ; '+c('BSRR = VAL; BRR = ~VAL;')+' (2 accès). <b>Faux</b> : '+c('ODR &= (~M | VAL)')+' ne peut pas mettre à 1 ; '+c('BSRR |= …')+' n’a pas de sens.')
+note('ecart','Le corrigé du DS refuse '+c('BSRR = VAL | (~VAL << 16)')+' en disant que la moitié haute ne fait rien. Le manuel ST dit qu’elle met les pins à 0, et le sujet 2024 s’en sert ('+c('BSRR = 1<<21')+'). Dans le doute, utilise BRR.'),
si='il faut changer quelques bits d’un registre, ou écrire une fonction de configuration.',idx=['masque','décalage','HAL_GPIO_Init','HAL_GPIO_WritePin','volatile','struct de registres','priorité des opérateurs C','DS 2026'])

def adr():
    o='';x=60
    for w,t,s,f in [(150,'bits hauts restants','→ /CE : quelle puce',FILL[0]),(330,'n bits suivants','→ broches A de la mémoire : quelle ligne',FILL[1]),(150,'bits bas','→ Byte Select : quel octet',FILL[3])]:
        o+=f'<rect x="{x}" y="8" width="{w}" height="28" fill="{f}" stroke="{INK}"/>'+T(x+w/2,26,t,11,w=600)+T(x+w/2,50,s,10);x+=w
    return svg(720,56,o+T(30,27,'A(N−1)',10,f='m')+T(705,27,'A0',10,f='m'))
def puces():
    o=box(4,30,90,110,'CPU','N = 12\nM = 32','#fff')
    for i in range(4):o+=box(250+i*118,70,100,70,f'Mem{i}',f'{1024*i} à {1024*i+1023}',FILL[1])+T(300+i*118,64,f'/CE{i}',10,f='m')
    o+=box(140,6,90,40,'Décodeur','A11 A10','#F4E2B8')+arrow(96,44,138,28)
    for i in range(4):o+=f'<path d="M232 {14+i*8}H{300+i*118}V52" fill="none" stroke="{INK}" stroke-width="1"/>'
    o+=f'<path d="M96 156H706" stroke="{INK}" stroke-width="3"/>'+T(400,170,'A9…A2 et D31…D0 : communs aux 4 puces',10)
    for i in range(4):o+=f'<path d="M{300+i*118} 140V156" stroke="{INK}" stroke-width="2"/>'
    o+=f'<path d="M50 140V156H96" fill="none" stroke="{INK}" stroke-width="2"/>'
    return svg(720,176,o)
page('mem','F','Relier une mémoire',p('Le processeur compte des <b>octets</b>. La mémoire compte des <b>lignes</b> de m bits. On découpe l’adresse en partant du bas.')+adr()
+two(tb([['Largeur M','Octets par ligne','Bits bas'],['8','1','aucun'],['16','2','A0'],['32','4','A1 A0'],['64','8','A2 A1 A0']],[30,40,30],'s n'),p('<span class="big">taille = 2ⁿ × m / 8 octets</span>')+p('n = lignes d’adresse de la puce, m = bits par ligne. Espace du processeur = 2<sup>N</sup> octets.')+p('<b>/CE = 0</b> : la puce répond. Une seule à la fois sur un même fil de données.'))
+h('Les deux cas')+tb([['La mémoire est…','On met les puces…','/CE','Nombre'],['trop <b>étroite</b> (m &lt; M)','côte à côte, chacune ses fils de données','le <b>même</b>','M / m'],['trop <b>petite</b>','l’une après l’autre, mêmes fils','<b>différents</b>, avec les bits hauts','2<sup>N</sup> / taille'],['les deux','des banques de M / m puces','un /CE par banque','le produit']],[23,35,26,16],'n s')
+h('Exercice 00, résolu : N = 12, M = m = 32, n = 8')+puces()
+ul('Espace : 2¹² = 4096 octets. Mémoire : 2⁸ × 4 = 1024 octets. Donc <b>4</b> puces.','A1 A0 → Byte Select. A9…A2 → A7…A0. A11 A10 → /CE.')
+tb([['Place','A11 A10','/CE (vaut 0 seulement là)'],['0 à 1023','0 0',c('A11 + A10')],['1024 à 2047','0 1',c('A11 + /A10')],['2048 à 3071','1 0',c('/A11 + A10')],['3072 à 4095','1 1',c('/A11 + /A10')]],[30,20,50],'s n')
+p('<b>Recette pour /CE</b> : un OU de tous les bits hauts, avec une barre sur ceux qui doivent valoir 1.')
+h('Lire un schéma (DS 2026)')+ul('A0 de la mémoire est relié à A3 du processeur : 3 bits sautés, donc 2³ = 8 octets par ligne, bus de <b>64 bits</b>.','14 lignes d’adresse : 2¹⁴ × 8 = 128 Ko. /CE = /(A19·A18·A17) : active quand les trois valent 1, donc 0xE0000 à 0xFFFFF.','Pour la placer à l’adresse 0 : /CE = A19 + A18 + A17.')
+p('<b>Trouver un octet.</b> Adresse 2050 avec n = 9, m = 32, 2 puces : 2050 = 1 | 000000000 | 10. Puce 1, ligne 0, octet 2.')
+note('ecart','Diapos 77 et 78 : /CE = A9 est une erreur, c’est <b>A11</b>. Le corrigé de l’exercice 00 inverse deux lignes du tableau des places.')
+note('piege','Une variable de 32 bits est à une adresse multiple de 4.'),
si='on te demande des tailles, des fils d’adresse, un /CE ou un décodeur.',idx=['mémoire, interfaçage','/CE','Byte Select','décodeur','banques','Exercice 00','DS 2026','bus'])

ua=wave([('TX',[(1,1),(1,0)]+[(1,f'X:D{i}') for i in range(8)]+[(1,'X:P'),(1,1),(1,1)])],marks=[(1.5,'start'),(6,'8 bits, poids faible d’abord'),(11.5,'stop')],lab=40)
i2=wave([('SDA',[(1,1),(.5,0)]+[(3,'X:adresse 7 bits + W'),(.8,'X:A'),(2.2,'X:registre'),(.8,'X:A')]+[(.5,1),(.4,0),(3,'X:adresse 7 bits + R'),(.8,'X:A'),(2.2,'X:donnée'),(.8,'X:/A'),(.5,0),(.7,1)])],marks=[(1,'S'),(8.3,'S (restart)'),(16.5,'P')],lab=40)
page('serie','F','UART, I2C et nombres signés',h('UART : pas d’horloge, une vitesse convenue')+ua
+p('TX relié à RX. À 9600 bit/s, un octet (10 bits) dure environ 1 ms. <b>TXE</b> (bit 7) : DR est vide, tu peux écrire. <b>RXNE</b> (bit 5) : un octet est arrivé.')
+two(code('''while (!(USART2->SR & (1u << 7)));  // TXE
USART2->DR = msg[i];                // polling
while (!(USART2->SR & (1u << 5)));  // RXNE
c = USART2->DR;''',cls='s'),code('''HAL_UART_Transmit(&huart2, msg, 5, 10);
HAL_UART_Receive(&huart2, buf, 5, 5000);
//               handle  données  n  délai ms''',cls='s')+p('<b>&amp;</b>huart2. '+c('sizeof("Hello")')+' vaut 6, à cause du 0 final.'))
+h('I2C : une horloge SCL, des adresses sur SDA')+i2
+ul('<b>S</b> (start) : SDA descend pendant que SCL = 1. <b>P</b> (stop) : SDA monte pendant que SCL = 1.','Octet d’adresse = <b>(adresse 7 bits &lt;&lt; 1) | R/W</b>. R = 1, W = 0. La HAL veut l’adresse déjà décalée : 0x1D → <b>0x3A</b>.','Après chaque octet, le récepteur répond A (ACK, 0). Le maître met /A après le dernier octet lu.')
+code('''//                   handle  esclave registre taille données n délai
HAL_I2C_Mem_Read (&hi2c1, 0x3A, 0x2C, 1, rx, 2, 10);    // lire 2 octets depuis 0x2C
HAL_I2C_Mem_Write(&hi2c1, 0x3A, 0x20, 1, tx, 1, 10);    // écrire 1 octet dans 0x20''',['0x3A','0x2C','0x20'],cls='s')
+h('Décoder une trame (DS 2026)')+p('<b>S 5E A 5F A S 5F A 6A A 20 A 3C /A P</b>')
+tb([['Octet','Calcul','Sens'],['5E','0101111 | 0 → adresse 0x2F, W','le maître parle au capteur 0x2F'],['5F','','numéro du 1<sup>er</sup> registre à lire'],['S 5F','0101111 | 1','restart, même capteur, en lecture'],['6A, 20, 3C','','les données de 3 registres qui se suivent'],['/A P','','dernier octet, fin']],[18,38,44],'s n')
+h('Nombres signés (complément à 2)')
+p('Sur k bits, le bit k−1 pèse <b>−2<sup>k−1</sup></b>. Sur 6 bits : 100000 = −32, 111100 = −32 + 16 + 8 + 4 = −4.')
+two(code('''// valeur signée sur 6 bits dans X5…X0
int8_t v = (int8_t)(Xreg << 2); // X5 en bit 7
v = v / 4;                      // on défait

// deux quartets : max en haut, min en bas
int8_t max = (FS & 0xF0) >> 4;
int8_t min = (int8_t)(FS << 4);
min = min / 16;                 // signé
float a = v * (max - min) / 64.0f;''',['6','2','4','64.0f'],cls='s'),p('<b>L’idée</b> : pousser le bit de signe jusqu’au bit 7, convertir en '+c('int8_t')+', puis revenir avec une division.')+p('FS = 0x6A : max = 6, min = 0xA = −6, étendue 12. X = 0x20 = −32 → −32 × 12 / 64 = <b>−6</b>. Y = 0x3C = −4 → <b>−0,75</b>.')+note('ecart','Le corrigé du DS écrit 32 pour X : il manque le signe. Et '+c('2^6')+' en C vaut 4.'))
+note('piege','Les broches I2C doivent être en <b>open-drain</b> (quartet D), car plusieurs puces partagent le fil. Le corrigé du DS accepte 9 (push-pull).'),
si='une trame UART ou I2C à écrire ou à lire, un capteur à valeur signée.',idx=['UART','I2C','baud rate','complément à 2','HAL_I2C_Mem_Read','HAL_UART_Transmit','ACK','trame','DS 2026','TXE','RXNE'])

page('lcd','F','Écrire un firmware (2021)',note('sujet','Deux contrôleurs LCD, bases 0x2000A000 et 0x2000B000, 4 écrans chacun. ModeReg (16 bits, 0x00) et PalReg (16 bits, 0x02) : 2 bits par écran. PosPixReg (32 bits, 0x04) : par écran, X sur 5 bits puis Y sur 3 bits. CodeColReg (32 bits, 0x08) : comp1 bits 0-9, comp2 10-19, comp3 20-29. Écrire le .h, le codage de Lcd_Id, un exemple, et LcdInit.')
+h('La méthode, pour n’importe quel périphérique')+ol('<b>La struct</b> : un champ par registre, dans l’ordre des offsets, avec la bonne taille (16 ou 32 bits). Un trou = '+c('RESERVED')+'.','<b>Les pointeurs</b> : '+c('#define NOM ((Type*) base)')+'.','<b>Le codage d’un numéro combinable</b> : 1, 2, 4, 8. On peut alors écrire LCD0 | LCD2.','<b>Init</b> : une boucle construit un masque et une valeur, puis un seul passage par registre.')
+code('lcd.c',['Lcd_TypeDef','LcdCtrl0','3u'],'Questions 1, 2 et 4',cls='s')
+h('Question 3 : l’exemple demandé')+p('LCD 0 et 2 de LcdCtrl0 en mode Texte (01), palette RGB (10). Puis pixel (15, 4) de tous les écrans, couleur (10, 20, 30).')
+code('''LcdCtrl0->ModeReg = (LcdCtrl0->ModeReg & ~0x33) | 0x11;   // écrans 0 et 2 : bits 1-0 et 5-4
LcdCtrl0->PalReg  = (LcdCtrl0->PalReg  & ~0x33) | 0x22;
LcdCtrl0->PosPixReg  = 0x8F8F8F8F;                        // Y = 100, X = 01111, 4 fois
LcdCtrl0->CodeColReg = 10 | (20 << 10) | (30 << 20);      // = 0x01E0500A''',cls='s')
+p('<b>Avec la fonction :</b> '+c('Lcd_InitTypeDef s = { LCD0 | LCD2, 1, 2 }; LcdInit(LcdCtrl0, &s);'))
+note('ecart','Deux erreurs dans le corrigé officiel : CodeColReg vaut <b>0x01E0500A</b> et non 0x0078500A ; '+c('Id & (1<<i) != 0')+' doit s’écrire '+c('(Id & (1<<i)) != 0')+'.')
+note('verif','Compilé et testé : depuis ModeReg = 0xCC et PalReg = 0xFF, on obtient 0xDD et 0xEE. Les écrans 1 et 3 n’ont pas bougé.'),
si='on décrit un périphérique inventé avec ses registres, et on demande le .h ou la fonction Init.',idx=['firmware, écrire','struct de registres','examen 2021','fonction Init','LCD'])

def QR(q,r):return [q,r]
page('qc1','G','Questions de cours : réponses prêtes (1)',tb([['Question','Réponse à écrire'],
['<b>2022-A.</b> Fréquences min et max des interruptions SysTick pour 8192 kHz ?','SysTick compte sur 24 bits. T = valeur / f. <b>Min</b> : valeur maximale, 8 192 000 / 2²⁴ ≈ <b>0,49 Hz</b>, une interruption toutes les 2,05 s. Avec HCLK / 8 : 0,061 Hz. <b>Max</b> : valeur 1, en théorie 8 192 000 par seconde. En pratique bien moins : chaque interruption coûte au moins PUSH 12 + handler + POP 12.'],
['<b>2022-B.</b> Au démarrage, comment le processeur trouve-t-il le code ?','Il lit la <b>table des vecteurs</b> à l’adresse 0. Première case : valeur initiale de la pile (MSP). Deuxième case (0x04) : adresse de <b>Reset_Handler</b>. Ce code initialise la mémoire et l’horloge, puis appelle main.'],
['<b>2022-C.</b> Interruption vers le NVIC, ou demande au DMA ?','<b>NVIC</b> : peu de données, ou une réaction à chaque donnée (une commande d’un caractère). <b>DMA</b> : beaucoup de données ou débit élevé, traitées par blocs (Ethernet, USB, ADC). Avec une interruption par octet, le processeur passerait son temps en PUSH et POP.'],
['<b>2021.</b> Rôle de '+c('GPIO_EXTILineConfig')+' ?','Relier la ligne EXTI i à l’un des pins i des ports A, B, C… Une seule source par ligne.'],
['<b>2021.</b> Interruption groupée (globale) ?','Plusieurs flags reliés par un <b>OU</b> à une seule entrée du NVIC. Intérêt : économiser des entrées. Le handler teste les flags pour savoir qui a sonné. Exemples : EXTI9_5, EXTI15_10, USART1.'],
['Polling ou interruption ?','Polling : le processeur demande sans arrêt, il gaspille du temps et peut rater un évènement. Interruption : le périphérique prévient, main n’est coupé que s’il se passe quelque chose.'],
['Les étapes d’une interruption ?','Évènement → flag → IRQ → pending. Autorisée et assez prioritaire : fin de l’instruction, <b>PUSH</b> de 8 registres, lecture du vecteur, handler, <b>POP</b>, reprise.'],
['Que se passe-t-il si on n’efface pas le flag ?','Le NVIC voit toujours une demande : le handler recommence sans fin et main ne reprend jamais.'],
['Pourquoi le tail chaining ?','POP puis PUSH restaureraient et sauveraient les mêmes registres : 24 cycles inutiles. TC enchaîne en 6. Sur ARM7 : 16 + 26 = 42 cycles.'],
['Différence entre préemption et sous-priorité ?','La préemption décide si on peut <b>interrompre</b>. La sous-priorité décide qui passe <b>d’abord</b> quand deux IRQ attendent.'],
['Peut-on désactiver SysTick dans ISER ou ICER ?','Non : c’est une exception du cœur (numéro −1). On met CTRL ou la valeur de rechargement à 0.'],
['Pourquoi activer l’horloge d’un périphérique ?','Au reset, tout est éteint pour économiser l’énergie. Sans horloge, écrire dans ses registres n’a aucun effet.'],
['Pourquoi '+c('volatile')+' sur un registre ?','Sa valeur change sans que le programme l’écrive. Le compilateur doit relire à chaque fois.'],
['Push-pull ou open-drain ?','Push-pull force 0 et 1. Open-drain force seulement 0 : il faut une résistance vers 3,3 V. Il permet de partager un fil (I2C).'],
['TXE et TC ?','TXE : DR est vide, on peut écrire la suite. TC : tout est sorti sur le fil, on peut couper.']],[30,70],'n s')+h('Expliquer un code : la phrase type')
+note('rep','« Le code configure <mark>le canal 5 de DMA1</mark> pour <mark>recevoir 20 octets de USART1 dans le tableau</mark>, en mode <mark>circulaire</mark>, avec les interruptions <mark>HT et TC</mark>. Il démarre quand <mark>EN passe à 1</mark>. »')
+note('rep','« Cette fonction est bloquante : elle attend dans une boucle que <mark>Ticks atteigne n</mark>. Elle dépend de <mark>SysTick</mark>, qui doit donc pouvoir l’interrompre. »')
+note('rep','« À chaque <mark>front montant de PA0</mark>, le handler <mark>allume PB5</mark>, puis <mark>SysTick l’éteint après 2 µs</mark>. main ne fait rien. »'),
si='on te demande d’expliquer ou de justifier en quelques lignes.',idx=['examen 2022','examen 2021','démarrage du processeur','Reset_Handler','interruption globale','polling','fréquence SysTick','TXE','ARM7','GPIO_EXTILineConfig'])

V,F_='<b>VRAI</b>','<b>FAUX</b>'
page('qc2','G','Vrai ou faux et réponses prêtes (2)',h('Exercice 06 et variantes : toujours justifier en une ligne')
+tb([['Affirmation','','Justification'],
['PUSH et POP ne sont jamais interrompus',F_,'Le PUSH non, mais un POP est abandonné si une IRQ arrive : on passe à un TC.'],
['Après un TC, un handler plus prioritaire que le précédent peut passer',V,'Une IRQ plus forte arrivée pendant le TC lance un nouveau TC vers elle.'],
['À priorités égales, le choix est aléatoire',F_,'Le plus petit numéro d’IRQ passe d’abord.'],
['main appelle les handlers',F_,'C’est le matériel, avec l’adresse lue dans la table des vecteurs.'],
['Un évènement = toujours une seule exécution',F_,'Seulement si le handler efface le pending bit.'],
['On choisit librement le nom du handler',F_,'Il doit être celui du fichier startup, sinon il n’est jamais appelé.'],
['Une interruption interdite est oubliée',F_,'Elle reste en attente et part dès qu’on l’autorise.'],
['Une meilleure sous-priorité interrompt un handler',F_,'Seule une préemption plus petite interrompt.'],
['3 fronts avant le démarrage = 3 exécutions',F_,'Le pending est un seul bit : une exécution.'],
['Le DMA utilise le processeur pour copier',F_,'Il prend le bus lui-même. Le processeur ne fait que configurer.'],
['CNDTR compte des octets',F_,'Il compte des données, de taille PSIZE ou MSIZE.'],
['En circulaire, TC arrive une seule fois',F_,'À la fin de chaque tour, et HT à chaque moitié.'],
['La division par 0 est asynchrone',F_,'Elle vient d’une instruction : synchrone. Un bouton, PendSV : asynchrones.'],
['Un handler peut tourner en mode non privilégié',F_,'Le mode Handler est toujours privilégié.'],
['BASEPRI = 0 bloque tout',F_,'0 veut dire : aucun blocage.'],
[c('HAL_UART_Transmit_IT')+' rend la main avant la fin de l’envoi',V,'Elle range pointeur et taille, active TXE et sort.']],[40,9,51],'n s')
+h('QCM de l’exercice 06')+tb([['Question','Réponse'],['L’interruption globale permet de…','<b>C</b>, optimiser le nombre d’entrées du NVIC'],['Ne pas remettre à 0 le pending bit…','<b>B</b>, déclenche le handler de façon continue'],['IRQ j plus forte pendant un TC vers i','<b>C</b>, le TC est interrompu, un nouveau TC mène à ISR j']],[46,54],'n s')
+h('Écarts du cours et des corrigés à connaître')
+tb([['Où','Écrit','Correct'],['Ch. 1, d. 77-78','/CE = A9','A11'],['Ch. 2 et 3','RCC |= 0x04 pour GPIOC','0x10'],['Ch. 2, d. 44','GPIOA_IDR = 0x40010800','0x40010808'],['Ch. 3, d. 36-38',c('~0x0Fu << s'),c('~(0x0Fu << s)')],['Ch. 5, carte EXTI','PR à 0x10','0x14'],['Ch. 5, PDF p. 77','PRIV = 1 : privilégié','PRIV = 0 : privilégié'],['Ancien document','à égalité, plus grand numéro','plus petit numéro'],['Ex. 06, ISR1','2<sup>e</sup> exécution à 150','148']],[26,38,36],'s n'),
si='vrai ou faux, QCM, ou une question que tu veux vérifier vite.',idx=['vrai ou faux','Exercice 06','erreurs du cours','QCM','TC, tail chaining'])

page('fin','G','Les 5 dernières minutes','<div class="ck">'+h('Chronogramme')+ul('☐ Chaque flèche est servie ou barrée.','☐ PUSH = 12, TC = 6, POP = 12. Handler interrompu : la somme des morceaux = sa durée.','☐ Les phases se suivent sans trou jusqu’à main ou jusqu’à la fin de l’axe.','☐ SysTick revient à chaque période.','☐ Le tableau donne nombre, début <b>et</b> fin.')
+h('Code des handlers')+ul('☐ Nom exact : '+c('EXTI9_5_IRQHandler')+', '+c('EXTI15_10_IRQHandler')+', '+c('SysTick_Handler')+'.','☐ Chaque flag est effacé : '+c('EXTI->PR = 1u << n')+', lecture de DR, IFCR. Rien pour SysTick.','☐ Handler partagé : je teste quelle ligne a sonné.','☐ Variables globales '+c('volatile')+', et remises à 0 au début de chaque nouveau travail.','☐ Aucune boucle d’attente, aucun Delay.','☐ Les indices vont de 0 à N − 1, et la fin est traitée.','☐ SysTick arrêté <b>seulement</b> si rien d’autre n’en a besoin.','☐ '+c('1u << n')+', parenthèses autour de '+c('(x & m)')+', '+c('=')+' et non '+c('|=')+' sur BSRR, PR, ICER.')
+h('DMA')+ul('☐ DIR : 0 = CPAR → CMAR. MINC = 1 pour un tableau, PINC = 0 pour DR.','☐ CNDTR compte des données. EN en dernier.','☐ CCR vérifié chiffre hexa par chiffre hexa.')
+h('Rédaction')+ul('☐ Chaque « expliquer » a sa phrase. Une réponse seule perd des points.','☐ Une hypothèse écrite vaut mieux qu’un blanc : « On suppose le bouton en pull-up. »','☐ Pas le temps de finir un code ? Donne le tableau des interruptions, les variables, et le rôle de chaque handler en français.')
+'</div>'+h('Écris ici ce que le prof a dit en cours')+''.join('<div style="border-bottom:.6pt solid #b9ae97;height:9mm"></div>' for _ in range(6)),idx=['relecture','liste finale'])
page('index','G','Index','@@INDEX@@'+h('Sources')+p('Classroom 2026-2027 : Ch. 1 à 6, conception d’applications, exercices 00, 01, 05, 06, 08, 09, 10 et corrigés, DS 2026 corrigé. Sujets GL3 de 2019, 2021, 2022, 2024 et 2026. Le sujet 2023 n’est pas dans le Drive ; celui de 2025 est le sujet RT3. La feuille réponses et les annexes 1 à 3 du sujet 2026 manquent dans le scan.')
+p('Document non officiel. Les chronogrammes sont recalculés par programme, et les codes longs sont compilés et testés en simulation sur PC, pas sur une carte.'))
