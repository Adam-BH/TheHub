"""Partie H : l'annexe. Registres, adresses, bits, numéros d'IRQ, HAL, .h minimal, glossaire.
Dans les descriptions, {UE:13} ou {BR:5-3} = nom et position d'un champ. verif_h.py compare tout avec les fichiers de ST."""
from core import *
REGS=[];BASES={};CLK=[];F4B={};F4R=[]   # remplis ici, relus par verif_h.py
def bits(t):return re.sub(r'\{(\w+):([\d-]+)\}',lambda m:f'{m[1]}&nbsp;<b>{m[2]}</b>',t)
def rt(per,rows,w=(15,11,74),base=None,log=REGS):
    for r in rows:log.append((per,r[0],r[1],re.findall(r'\{(\w+):([\d-]+)\}',r[2])))
    return tb([['Registre','Offset','Rôle et bits']]+[[n,f'0x{o:02X}',bits(t)] for n,o,t in rows],list(w),'s n')
def ad(x):return f'0x{x>>16:04X} {x&0xFFFF:04X}'
def bt(L,enr,log):   # tableau : périphérique, base, bit d'horloge
    for n,a,b in L:
        log[n]=a
        if b is not None and log is BASES:CLK.append((n,enr,b))
    return tb([['Périph.','Base','Bit']]+[[n,ad(a),'—' if b is None else b] for n,a,b in L],[40,42,18],'s n')
A2=[('AFIO',0x40010000,0),('EXTI',0x40010400,None),('GPIOA',0x40010800,2),('GPIOB',0x40010C00,3),('GPIOC',0x40011000,4),('GPIOD',0x40011400,5),('GPIOE',0x40011800,6),('GPIOF',0x40011C00,7),('GPIOG',0x40012000,8),('ADC1',0x40012400,9),('ADC2',0x40012800,10),('TIM1',0x40012C00,11),('SPI1',0x40013000,12),('TIM8',0x40013400,13),('USART1',0x40013800,14),('ADC3',0x40013C00,15)]
A1=[('TIM2',0x40000000,0),('TIM3',0x40000400,1),('TIM4',0x40000800,2),('TIM5',0x40000C00,3),('TIM6',0x40001000,4),('TIM7',0x40001400,5),('WWDG',0x40002C00,11),('IWDG',0x40003000,None),('SPI2',0x40003800,14),('SPI3',0x40003C00,15),('USART2',0x40004400,17),('USART3',0x40004800,18),('UART4',0x40004C00,19),('UART5',0x40005000,20),('I2C1',0x40005400,21),('I2C2',0x40005800,22),('PWR',0x40007000,28),('DAC',0x40007400,29)]
AH=[('DMA1',0x40020000,0),('DMA2',0x40020400,1),('RCC',0x40021000,None),('FLASH_R',0x40022000,None),('CRC',0x40023000,6)]
COEUR=[('SysTick',0xE000E010,None),('NVIC',0xE000E100,None),('SCB',0xE000ED00,None)]
th=lambda s:s.replace('FLASH_R','FLASH')
page('carte','H','Toutes les adresses de base et les horloges (F1)',
p('<b>Adresse d’un registre = base + offset.</b> Et avant d’écrire dans un périphérique, mets son bit d’horloge à 1, sinon l’écriture est ignorée.')
+'<div class="two" style="grid-template-columns:1fr 1fr 1fr">'
+'<div>'+h('RCC->APB2ENR')+p('0x4002 1018')+bt(A2,'APB2ENR',BASES)+'</div><div>'+h('RCC->APB1ENR')+p('0x4002 101C')+bt(A1,'APB1ENR',BASES)+'</div>'
+'<div>'+h('RCC->AHBENR')+p('0x4002 1014')+th(bt(AH,'AHBENR',BASES))+h('Cœur (toujours actif)')+bt(COEUR,'',BASES)
+h('Mémoire')+tb([['Flash','0x0800 0000'],['SRAM','0x2000 0000'],['Périph.','0x4000 0000'],['Cœur','0xE000 0000']],[40,60],'s',False)+'</div></div>'
+h('RCC : 0x4002 1000')+rt('RCC',[('CR',0,'oscillateurs : {HSION:0}, {HSEON:16}, {PLLON:24}'),('CFGR',4,'choix de l’horloge et diviseurs : {SW:1-0}, {HPRE:7-4}, {PPRE1:10-8}, {PPRE2:13-11}'),('APB2RSTR',0x0C,'remettre à zéro un périphérique d’APB2 (mêmes bits que APB2ENR)'),('APB1RSTR',0x10,'pareil pour APB1'),('AHBENR',0x14,'horloges DMA : {DMA1EN:0}, {DMA2EN:1}'),('APB2ENR',0x18,'{AFIOEN:0}, {IOPAEN:2}, {IOPBEN:3}, {IOPCEN:4}, {IOPDEN:5}, {ADC1EN:9}, {SPI1EN:12}, {USART1EN:14}'),('APB1ENR',0x1C,'{TIM2EN:0}, {TIM3EN:1}, {TIM4EN:2}, {SPI2EN:14}, {USART2EN:17}, {USART3EN:18}, {I2C1EN:21}')])
+note('astuce','<b>À l’envers</b>, pour reconnaître 0x40013804 : la base juste en dessous est 0x40013800 = USART1. Reste 0x04 = DR.')
+note('piege','EXTI, NVIC, SysTick et SCB n’ont pas de bit d’horloge. Mais EXTI a besoin de <b>AFIO</b> (bit 0) pour choisir le port.'),
si='il te manque une adresse de base ou un bit d’horloge.',idx=['adresses','horloge','AHBENR','APB1ENR','APB2ENR','RCC, horloge'])

P4=[('A',0x40010800),('B',0x40010C00),('C',0x40011000),('D',0x40011400)]
G=[('CRL',0),('CRH',4),('IDR',8),('ODR',0xC),('BSRR',0x10),('BRR',0x14),('LCKR',0x18)]
REGS+=[('GPIO',n,o,[]) for n,o in G]
page('agpio','H','GPIO, AFIO, EXTI : adresses et broches',
h('GPIO : adresses toutes faites')+tb([['']+[f'{n}<br>+{o:02X}' for n,o in G]]+[['GPIO'+k]+[f'0x{(b+o)>>16:04X}<br>{(b+o)&0xFFFF:04X}' for n,o in G] for k,b in P4],[12]+[12.57]*7,'s k m')
+tb([['Pin n','Où','Décalage'],['mode','CRL si n ≤ 7, CRH sinon','4 × (n % 8), 4 bits'],['lire, écrire','IDR, ODR','bit n'],['mettre à 1 / à 0','BSRR','bit n / bit n + 16'],['mettre à 0','BRR','bit n']],[24,44,32],'s n')
+h('AFIO : 0x4001 0000')+rt('AFIO',[('MAPR',4,'déplacer des broches : {SPI1_REMAP:0}, {I2C1_REMAP:1}, {USART1_REMAP:2}, {USART2_REMAP:3}'),('EXTICR[0]',8,'lignes 0 à 3, 4 bits par ligne : port A 0, B 1, C 2, D 3, E 4'),('EXTICR[1]',0xC,'lignes 4 à 7'),('EXTICR[2]',0x10,'lignes 8 à 11'),('EXTICR[3]',0x14,'lignes 12 à 15')])
+h('EXTI : 0x4001 0400 (bit n = ligne n)')+rt('EXTI',[('IMR',0,'1 = la ligne peut demander une interruption'),('EMR',4,'1 = évènement seul, sans handler'),('RTSR',8,'1 = front montant'),('FTSR',0xC,'1 = front descendant'),('SWIER',0x10,'écrire 1 = simuler un front'),('PR',0x14,'1 = front arrivé. <b>Écrire 1 remet à 0</b>')])
+p('Lignes 0 à 15 : les pins. 16 : PVD (tension basse). 17 : alarme RTC. 18 : réveil USB.')
+h('Quelle broche pour quel périphérique ?')
+tb([['Périphérique','Broches par défaut','Quartet à mettre'],
['USART1','TX PA9, RX PA10','TX : 0xB (alternative push-pull). RX : 0x4'],['USART2','TX PA2, RX PA3','pareil'],['USART3','TX PB10, RX PB11','pareil'],
['SPI1','NSS PA4, SCK PA5, MISO PA6, MOSI PA7','maître : SCK et MOSI 0xB, MISO 0x4'],['SPI2','NSS PB12, SCK PB13, MISO PB14, MOSI PB15','pareil'],
['I2C1','SCL PB6, SDA PB7','0xF (alternative open-drain)'],['I2C2','SCL PB10, SDA PB11','0xF'],
['TIM2','CH1 à CH4 : PA0 à PA3','PWM : 0xB. Mesure : 0x4'],['TIM3','PA6, PA7, PB0, PB1','pareil'],['TIM4','PB6 à PB9','pareil'],
['ADC1','canaux 0 à 7 : PA0 à PA7. 8, 9 : PB0, PB1. 10 à 15 : PC0 à PC5','0x0 (analogique)']],[15,47,38],'s n'),
si='tu cherches l’adresse d’un registre GPIO ou EXTI, ou la broche d’un périphérique.',idx=['GPIO','AFIO','EXTI','EXTICR','MAPR','broches par défaut','IMR, RTSR, FTSR, PR','LCKR'])

NV=[('ISER',0,0xE000E100),('ICER',0x80,0xE000E180),('ISPR',0x100,0xE000E200),('ICPR',0x180,0xE000E280),('IABR',0x200,0xE000E300)]
REGS+=[('NVIC',n,o,[]) for n,o,_ in NV]+[('NVIC','IP',0x300,[]),('NVIC','STIR',0xE00,[])]
page('acoeur','H','NVIC, SysTick, SCB : adresses et bits',
h('NVIC : 0xE000 E100')
+tb([['Registre','Offset','[0] : IRQ 0 à 31','[1] : IRQ 32 à 63','Écrire 1']]+[[n,f'0x{o:03X}',ad(a),ad(a+4),t] for (n,o,a),t in zip(NV,['autorise','interdit','met en attente','annule l’attente','lecture seule : handler en cours'])]
+[['IP[n]','0x300','0xE000 E400 + n','1 octet par IRQ','priorité, bits 7 à 4'],['STIR','0xE00','0xE000 EF00','','numéro de l’IRQ à lancer']],[13,11,24,24,28],'s n')
+h('SysTick : 0xE000 E010')
+rt('SysTick',[('CTRL',0,'{ENABLE:0} marche, {TICKINT:1} appelle le handler, {CLKSOURCE:2} (1 = HCLK, 0 = HCLK / 8), {COUNTFLAG:16} est passé par 0'),('LOAD',4,'valeur de départ, 24 bits. <b>Période = LOAD + 1</b> cycles'),('VAL',8,'valeur actuelle. Écrire n’importe quoi la remet à 0'),('CALIB',0xC,'inutile ici')])
+two(code('''// SysTick_Config(n), écrit à la main
SysTick->LOAD = n - 1;
SysTick->VAL  = 0;
SysTick->CTRL = 7;    // marche, IT, HCLK''',['n'],cls='s'),p('n ≤ 2²⁴ = 16 777 216. À 72 MHz, le plus long tick dure 233 ms. Pour arrêter : '+c('SysTick->CTRL = 0;')+'.'))
+h('SCB : 0xE000 ED00')
+rt('SCB',[('CPUID',0,'identité du cœur'),('ICSR',4,'{PENDSVSET:28} demander PendSV, {PENDSVCLR:27} l’annuler, {PENDSTSET:26} demander SysTick, {VECTACTIVE:8-0} numéro de l’exception en cours'),('VTOR',8,'adresse de la table des vecteurs'),('AIRCR',0xC,'{VECTKEY:31-16} = 0x05FA obligatoire, {PRIGROUP:10-8} groupe de priorité, {SYSRESETREQ:2} redémarrer'),('SCR',0x10,'sommeil : {SLEEPONEXIT:1} dormir à la sortie du handler, {SLEEPDEEP:2}'),('CCR',0x14,'{DIV_0_TRP:4} faute si division par 0'),('SHP[0]',0x18,'priorités des exceptions du cœur, 1 octet chacune : exception k → SHP[k − 4]'),('SHCSR',0x24,'activer les fautes : {MEMFAULTENA:16}, {BUSFAULTENA:17}, {USGFAULTENA:18}'),('CFSR',0x28,'cause de la faute'),('HFSR',0x2C,'cause du HardFault')])
+tb([['Priorité de…','SVC (11)','PendSV (14)','SysTick (15)'],['Case','SHP[7]','SHP[10]','SHP[11]'],['Adresse','0xE000 ED1F','0xE000 ED22','0xE000 ED23']],[22,26,26,26],'s k')
+h('Tout autoriser, pour l’IRQ n')
+code('''#define ISER(k)  (*(volatile uint32_t*) (0xE000E100 + 4*(k)))
#define IP(n)    (*(volatile uint8_t*)  (0xE000E400 + (n)))
IP(37) = 1 << 4;                       // USART1 : priorité 1 (groupe 4)
ISER(37 / 32) = 1u << (37 % 32);       // ISER[1], bit 5''',['37','1'],cls='s')
+note('piege','La priorité de SysTick et de PendSV est dans <b>SCB->SHP</b>, pas dans NVIC->IP. Et ils n’ont pas de bit dans ISER : SysTick s’active avec TICKINT.'),
si='tu cherches une adresse ou un bit du NVIC, de SysTick ou du SCB.',idx=['NVIC, adresses','SysTick, registres','SCB','SHP','ICSR','AIRCR','ISER','ICER','ISPR','ICPR','IABR','STIR','VTOR','SysTick_Config'])

EX=[(1,'Reset'),(2,'NMI'),(3,'HardFault'),(4,'MemManage'),(5,'BusFault'),(6,'UsageFault'),(11,'SVC'),(12,'DebugMon'),(14,'PendSV'),(15,'SysTick')]
IRQS='WWDG PVD TAMPER RTC FLASH RCC EXTI0 EXTI1 EXTI2 EXTI3 EXTI4 DMA1_Channel1 DMA1_Channel2 DMA1_Channel3 DMA1_Channel4 DMA1_Channel5 DMA1_Channel6 DMA1_Channel7 ADC1_2 USB_HP_CAN1_TX USB_LP_CAN1_RX0 CAN1_RX1 CAN1_SCE EXTI9_5 TIM1_BRK TIM1_UP TIM1_TRG_COM TIM1_CC TIM2 TIM3 TIM4 I2C1_EV I2C1_ER I2C2_EV I2C2_ER SPI1 SPI2 USART1 USART2 USART3 EXTI15_10 RTC_Alarm USBWakeUp TIM8_BRK TIM8_UP TIM8_TRG_COM TIM8_CC ADC3 FSMC SDIO TIM5 SPI3 UART4 UART5 TIM6 TIM7 DMA2_Channel1 DMA2_Channel2 DMA2_Channel3 DMA2_Channel4_5'.split()
fort=('EXTI','DMA','USART','TIM2','TIM3','TIM4')
ve=lambda L:tb([['IRQ','Vecteur','Nom']]+[[n,f'0x{4*(n+16):03X}',f'<b>{t}</b>' if t.startswith(fort) else t] for n,t in L],[16,27,57],'s n')
V=list(enumerate(IRQS))
page('avect','H','La table des vecteurs complète (F1)',
p('<b>Nom du handler</b> = Nom + '+c('_IRQHandler')+', par exemple '+c('EXTI9_5_IRQHandler')+'. Pour les exceptions du cœur : Nom + '+c('_Handler')+'. <b>Vecteur</b> = adresse de la case, à partir de VTOR.')
+h('Exceptions du cœur')+tb([['Exception']+[t for _,t in EX],['Numéro']+[k for k,_ in EX],['Vecteur']+[f'0x{4*k:02X}' for k,_ in EX]],[10]+[9]*10,'s k')
+h('Interruptions des périphériques')
+'<div class="two" style="grid-template-columns:1fr 1fr 1fr">'+''.join(f'<div>{ve(V[i:i+20])}</div>' for i in (0,20,40))+'</div>'
+h('Passer de l’un à l’autre')
+tb([['Je connais','Je veux','Calcul','Exemple : USART1'],['IRQ n','numéro d’exception (IPSR)','n + 16','37 + 16 = 53'],['IRQ n','adresse du vecteur','VTOR + 4 × (n + 16)','4 × 53 = 0xD4'],['IRQ n','ISER','ISER[n / 32], bit n % 32','ISER[1], bit 5'],['IRQ n','priorité','octet 0xE000 E400 + n','0xE000 E425'],['vecteur v','IRQ','v / 4 − 16','0xD4 / 4 − 16 = 37']],[18,28,30,24],'n s')
+note('piege','DMA2 : les canaux 4 et 5 partagent un seul handler, '+c('DMA2_Channel4_5_IRQHandler')+'. ADC1 et ADC2 aussi : '+c('ADC1_2_IRQHandler')+'. Les IRQ 43 à 59 n’existent que sur les grosses puces F103.'),
si='on te demande un numéro d’IRQ, un nom de handler ou l’adresse d’un vecteur.',idx=['table des vecteurs','numéros d’IRQ','noms des handlers','USART_IRQHandler'])

page('ausart','H','USART : tous les bits, et la vitesse',
p('USART1 0x4001 3800 · USART2 0x4000 4400 · USART3 0x4000 4800. Ajoute l’offset : DR de USART1 = <b>0x4001 3804</b>.')
+rt('USART',[('SR',0,'{TXE:7} DR vide, tu peux écrire · {TC:6} tout est parti · {RXNE:5} octet reçu · {IDLE:4} ligne au repos · {ORE:3} octet perdu · {NE:2} bruit · {FE:1} stop faux · {PE:0} parité fausse'),
('DR',4,'lire = octet reçu (efface RXNE). Écrire = octet à envoyer (efface TXE)'),
('BRR',8,'vitesse = horloge / débit'),
('CR1',0xC,'{UE:13} marche · {M:12} (0 = 8 bits, 1 = 9 bits) · {PCE:10} parité oui · {PS:9} (0 = paire, 1 = impaire) · {PEIE:8} · {TXEIE:7} · {TCIE:6} · {RXNEIE:5} · {IDLEIE:4} · {TE:3} émission · {RE:2} réception'),
('CR2',0x10,'{STOP:13-12} bits de stop : 00 = 1, 10 = 2'),
('CR3',0x14,'{DMAT:7} TXE demande au DMA · {DMAR:6} RXNE demande au DMA · {EIE:0} interruption sur erreur'),('GTPR',0x18,'inutile ici')],(11,10,79))
+p('<b>Un seul handler</b> pour tous ces flags : '+c('USART1_IRQHandler')+'. Il sonne quand un flag et son bit IE sont à 1 <b>ensemble</b> : RXNE et RXNEIE, TXE et TXEIE… ORE sonne aussi avec RXNEIE.')
+h('BRR = horloge / débit, arrondi')
+tb([['Débit','USART1 à 72 MHz','USART2, 3 à 36 MHz','Horloge 8 MHz (sans PLL)'],['9 600','7500 = <b>0x1D4C</b>','3750 = <b>0x0EA6</b>','833 = <b>0x0341</b>'],['19 200','3750 = 0x0EA6','1875 = 0x0753','417 = 0x01A1'],['115 200','625 = <b>0x0271</b>','313 = <b>0x0139</b>','69 = <b>0x0045</b>']],[16,28,28,28],'n s')
+p('USART1 est sur APB2 (72 MHz au plus), les autres sur APB1 (36 MHz au plus). Durée d’un octet = 10 bits / débit : 1,04 ms à 9600, 87 µs à 115 200.')
+h('Effacer chaque flag')
+tb([['Flag','Il retombe quand'],['RXNE','tu lis DR'],['TXE','tu écris DR'],['TC','tu lis SR puis écris DR, ou tu écris 0 dans TC'],['ORE, FE, NE, PE, IDLE','tu lis SR, puis tu lis DR']],[30,70],'n s')
+h('Initialiser USART1 : 9600, 8 bits, sans parité, réception par interruption')
+code('usart_init.c',['9600','SystemCoreClock'],cls='s')
+note('piege','Trame avec parité : il faut M = 1 (9 bits) pour garder 8 bits de données, car la parité prend la place d’un bit.'),
si='tu configures un UART par registres, ou tu cherches un bit de SR, CR1, CR3.',idx=['USART, registres','BRR','baud rate','RXNEIE, TXEIE','ORE','DMAR, DMAT','SR','DR'])

CH=[0x08,0x1C,0x30,0x44,0x58,0x6C,0x80]
def dm(b,n):return tb([['Canal','CCR','CNDTR','CPAR','CMAR','TC · HT · TE','IFCR : tout effacer']]+[[k+1]+[ad(b+CH[k]+4*j) for j in range(4)]+[f'{4*k+1} · {4*k+2} · {4*k+3}',f'0xFu &lt;&lt; {4*k}'] for k in range(n)],[8,17,17,17,17,13,11],'s k')
REGS+=[('DMA_Channel','CCR',0,[('EN','0'),('TCIE','1'),('HTIE','2'),('TEIE','3'),('DIR','4'),('CIRC','5'),('PINC','6'),('MINC','7'),('PSIZE','9-8'),('MSIZE','11-10'),('PL','13-12'),('MEM2MEM','14')]),('DMA_Channel','CNDTR',4,[]),('DMA_Channel','CPAR',8,[]),('DMA_Channel','CMAR',12,[]),('DMA','ISR',0,[(f'{f}IF{k}',str(4*(k-1)+i)) for k in range(1,8) for i,f in enumerate(['G','TC','HT','TE'])]),('DMA','IFCR',4,[])]
page('adma','H','DMA : adresses de tous les canaux',
h('DMA1 : ISR 0x4002 0000, IFCR 0x4002 0004, horloge AHBENR bit 0')+dm(0x40020000,7)
+h('DMA2 : ISR 0x4002 0400, IFCR 0x4002 0404, horloge AHBENR bit 1')+dm(0x40020400,5)
+p('Les numéros TC · HT · TE sont les bits dans <b>ISR</b> (lire) et <b>IFCR</b> (écrire 1 pour effacer). Les bits de CCR sont {{ccr}}.')
+two(h('DMA1 : qui demande, quel handler')+tb([['Canal','Demandes','IRQ'],['1','ADC1, TIM2_CH3, TIM4_CH1','11'],['2','SPI1_RX, USART3_TX','12'],['3','SPI1_TX, USART3_RX','13'],['4','<b>USART1_TX</b>, SPI2_RX, I2C2_TX','14'],['5','<b>USART1_RX</b>, SPI2_TX, I2C2_RX','15'],['6','<b>USART2_RX</b>, I2C1_TX','16'],['7','<b>USART2_TX</b>, I2C1_RX','17']],[14,70,16],'s n'),
h('DMA2')+tb([['Canal','Demandes','IRQ'],['1','SPI3_RX, TIM5_CH4','56'],['2','SPI3_TX, TIM5_CH3','57'],['3','UART4_RX, DAC_CH1','58'],['4','SDIO, DAC_CH2','59'],['5','ADC3, UART4_TX','59']],[14,70,16],'s n')+p('Mémoire → mémoire : n’importe quel canal.'))
+h('CPAR : l’adresse du registre de données')
+tb([['USART1','USART2','USART3','SPI1','SPI2','I2C1','I2C2','ADC1'],['0x4001 3804','0x4000 4404','0x4000 4804','0x4001 300C','0x4000 380C','0x4000 5410','0x4000 5810','0x4001 244C']],None,'s k')
+h('Une fonction pour tous les cas')
+code('dma_init.c',['DMA1_Channel1'],cls='s')
+note('piege','CNDTR, CPAR et CMAR ne s’écrivent que si <b>EN = 0</b>. Pour relancer un transfert fini : EN = 0, CNDTR = n, EN = 1. Et sans horloge (AHBENR), rien ne marche.'),
si='tu as une adresse 0x4002…, ou il te faut le canal, le flag ou l’adresse de DR.',idx=['DMA, adresses','canaux DMA','IFCR','adresse de DR','AHBENR'])

page('aper','H','SPI, I2C, ADC, timers : l’essentiel',
h('SPI1 0x4001 3000 · SPI2 0x4000 3800')
+rt('SPI',[('CR1',0,'{SPE:6} marche · {MSTR:2} maître · {BR:5-3} horloge / 2, 4, 8 … 256 · {CPOL:1} repos de SCK · {CPHA:0} front de lecture · {LSBFIRST:7} · {DFF:11} 16 bits · {SSM:9} et {SSI:8} : /SS par logiciel'),('CR2',4,'{TXEIE:7} · {RXNEIE:6} · {TXDMAEN:1} · {RXDMAEN:0} · {SSOE:2}'),('SR',8,'{TXE:1} · {RXNE:0} · {BSY:7} occupé · {OVR:6} perdu'),('DR',0xC,'écrire envoie, et reçoit en même temps')],(10,10,80))
+h('I2C1 0x4000 5400 · I2C2 0x4000 5800')
+rt('I2C',[('CR1',0,'{PE:0} marche · {START:8} · {STOP:9} · {ACK:10}'),('CR2',4,'{FREQ:5-0} horloge en MHz · {ITEVTEN:9} · {ITBUFEN:10} · {DMAEN:11}'),('DR',0x10,'la donnée'),('SR1',0x14,'{SB:0} start parti · {ADDR:1} adresse acceptée · {BTF:2} octet fini · {RXNE:6} · {TXE:7} · {AF:10} pas de ACK'),('SR2',0x18,'{BUSY:1} bus occupé · {MSL:0} maître. Le lire après SR1 efface ADDR'),('CCR',0x1C,'vitesse : horloge / (2 × 100 000) à 100 kHz'),('TRISE',0x20,'FREQ + 1 à 100 kHz')],(10,10,80))
+h('ADC1 : 0x4001 2400')
+rt('ADC',[('SR',0,'{EOC:1} conversion finie (lire DR l’efface)'),('CR1',4,'{EOCIE:5} interruption · {SCAN:8} plusieurs canaux'),('CR2',8,'{ADON:0} marche · {CONT:1} continu · {CAL:2} calibrer · {DMA:8} · {EXTSEL:19-17} = 111 et {EXTTRIG:20} puis {SWSTART:22} : départ logiciel'),('SMPR2',0x10,'durée de mesure, canaux 0 à 9, 3 bits chacun'),('SQR1',0x2C,'{L:23-20} nombre de canaux − 1'),('SQR3',0x34,'{SQ1:4-0} premier canal à lire'),('DR',0x4C,'résultat sur 12 bits : 0 à 4095. Tension = DR × 3,3 / 4095')],(10,10,80))
+h('TIM2, 3, 4 : 0x4000 0000, 0400, 0800')
+rt('TIM',[('CR1',0,'{CEN:0} marche · {DIR:4} décompte · {ARPE:7}'),('DIER',0xC,'{UIE:0} interruption à chaque tour · {CC1IE:1} · {UDE:8} DMA'),('SR',0x10,'{UIF:0} un tour est fini : <b>écrire 0</b> pour effacer · {CC1IF:1}'),('EGR',0x14,'{UG:0} recharger tout de suite'),('CCMR1',0x18,'{OC1M:6-4} = 110 : PWM sur CH1 · {OC1PE:3}'),('CCER',0x20,'{CC1E:0} sortie CH1 active · {CC1P:1} sens'),('CNT',0x24,'le compteur'),('PSC',0x28,'diviseur − 1'),('ARR',0x2C,'dernière valeur, donc nombre de pas − 1'),('CCR1',0x34,'durée à 1 du PWM sur CH1. CCR2 : 0x38, CCR3 : 0x3C, CCR4 : 0x40')],(10,10,80))
+p('<b>Période = (PSC + 1) × (ARR + 1) / horloge.</b> 1 ms à 72 MHz : PSC = 71, ARR = 999.')
+code('''RCC->APB1ENR |= 1u << 0;  TIM2->PSC = 71;  TIM2->ARR = 999;  TIM2->DIER = 1;  TIM2->CR1 = 1;
NVIC->ISER[0] = 1u << 28;                                // TIM2 = IRQ 28
void TIM2_IRQHandler(void) { TIM2->SR = 0; ms++; }       // ici on écrit 0''',['71','999'],cls='s'),
si='le sujet parle de SPI ou d’I2C matériel, d’un ADC, d’un timer ou de PWM.',idx=['SPI, registres','I2C, registres','ADC','timer, TIM2','PWM','PSC, ARR'])

page('ahal','H','HAL : structures, valeurs, fonctions',
p('<b>Toujours 3 temps</b> : remplir la structure, appeler '+c('HAL_xxx_Init(&h)')+', puis utiliser. Ne pas oublier le <b>&amp;</b> et l’horloge '+c('__HAL_RCC_GPIOA_CLK_ENABLE()')+'.')
+two(code('''UART_HandleTypeDef huart2;
huart2.Instance        = USART2;
huart2.Init.BaudRate   = 9600;
huart2.Init.WordLength = UART_WORDLENGTH_8B;
huart2.Init.StopBits   = UART_STOPBITS_1;
huart2.Init.Parity     = UART_PARITY_NONE;
huart2.Init.Mode       = UART_MODE_TX_RX;
huart2.Init.HwFlowCtl  = UART_HWCONTROL_NONE;
huart2.Init.OverSampling = UART_OVERSAMPLING_16;
HAL_UART_Init(&huart2);''',['9600','huart2','USART2'],'UART',cls='s')+p('Autres : '+c('_9B')+', '+c('STOPBITS_2')+', '+c('PARITY_EVEN')+' (paire), '+c('PARITY_ODD')+' (impaire), '+c('MODE_TX')+', '+c('MODE_RX')+'.')
+code('''I2C_HandleTypeDef hi2c1;
hi2c1.Instance = I2C1;
hi2c1.Init.ClockSpeed = 100000;
hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
hi2c1.Init.OwnAddress1 = 0;
hi2c1.Init.AddressingMode =
                 I2C_ADDRESSINGMODE_7BIT;
HAL_I2C_Init(&hi2c1);''',['100000'],'I2C',cls='s'),
code('''DMA_HandleTypeDef hdma;
hdma.Instance = DMA1_Channel1;
hdma.Init.Direction = DMA_MEMORY_TO_MEMORY;
hdma.Init.PeriphInc = DMA_PINC_ENABLE;
hdma.Init.MemInc    = DMA_MINC_ENABLE;
hdma.Init.PeriphDataAlignment =
                 DMA_PDATAALIGN_WORD;
hdma.Init.MemDataAlignment =
                 DMA_MDATAALIGN_WORD;
hdma.Init.Mode      = DMA_NORMAL;
hdma.Init.Priority  = DMA_PRIORITY_LOW;
HAL_DMA_Init(&hdma);
HAL_DMA_RegisterCallback(&hdma,
        HAL_DMA_XFER_CPLT_CB_ID, fini);
HAL_DMA_Start_IT(&hdma, (uint32_t) src,
                 (uint32_t) dst, n);''',['DMA1_Channel1','fini','src','dst','n'],'DMA',cls='s')+p('Autres : '+c('DMA_PERIPH_TO_MEMORY')+', '+c('DMA_MEMORY_TO_PERIPH')+', '+c('_DISABLE')+', '+c('ALIGN_BYTE')+', '+c('ALIGN_HALFWORD')+', '+c('DMA_CIRCULAR')+', '+c('HAL_DMA_XFER_HALFCPLT_CB_ID')+'.'))
+h('Toutes les fonctions, avec leurs paramètres')
+tb([['Fonction','Ce qu’elle fait'],
[c('HAL_GPIO_Init(GPIOA, &s)')+' · '+c('HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_0)'),'configurer · lire'],
[c('HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, v)')+' · '+c('HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5)'),'écrire 0 ou 1 · inverser'],
[c('HAL_UART_Transmit(&h, buf, n, ms)')+' · '+c('HAL_UART_Receive(&h, buf, n, ms)'),'polling : bloque au plus ms'],
[c('HAL_UART_Transmit_IT(&h, buf, n)')+' · '+c('HAL_UART_Receive_IT(&h, buf, n)'),'interruptions : rend la main tout de suite'],
[c('HAL_UART_Transmit_DMA(&h, buf, n)')+' · '+c('HAL_UART_Receive_DMA(&h, buf, n)'),'par DMA'],
[c('HAL_I2C_Mem_Write(&h, adr, reg, 1, buf, n, ms)')+' · '+c('HAL_I2C_Mem_Read(…)'),'registre reg de l’esclave. adr déjà décalée'],
[c('HAL_I2C_Master_Transmit(&h, adr, buf, n, ms)')+' · '+c('HAL_I2C_Master_Receive(…)'),'octets simples'],
[c('HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4)'),'groupe 0 à 4'],
[c('HAL_NVIC_SetPriority(IRQn, pre, sub)')+' · '+c('HAL_NVIC_EnableIRQ(IRQn)')+' · '+c('DisableIRQ'),'priorité · autoriser · interdire'],
[c('HAL_NVIC_SetPendingIRQ(IRQn)')+' · '+c('ClearPendingIRQ')+' · '+c('GetPendingIRQ'),'mettre en attente · annuler · lire'],
[c('HAL_SYSTICK_Config(n)')+' · '+c('HAL_Delay(ms)')+' · '+c('HAL_GetTick()'),'tick de n cycles · attendre · temps en ms'],
[c('__HAL_UART_ENABLE_IT(&h, UART_IT_RXNE)')+' · '+c('__HAL_UART_GET_FLAG(&h, UART_FLAG_RXNE)'),'autoriser un flag · le lire']],[66,34],'n s')
+p('Retour : '+c('HAL_OK')+' 0, '+c('HAL_ERROR')+' 1, '+c('HAL_BUSY')+' 2, '+c('HAL_TIMEOUT')+' 3. Callbacks : {{hal}}. GPIO_InitTypeDef : {{masques}}.'),
si='tu dois écrire du code HAL et il te manque un champ, une constante ou un paramètre.',idx=['HAL, fonctions','UART_HandleTypeDef','DMA_HandleTypeDef','I2C_HandleTypeDef','HAL_UART_Transmit','HAL_UART_Receive_DMA','HAL_DMA_Start_IT','HAL_I2C_Mem_Read','HAL_NVIC_SetPriority','HAL_OK'])

page('ah','H','Le fichier .h minimal à recopier',
p('Si le sujet ne donne aucune définition, recopie seulement ce dont tu as besoin. Dans chaque structure, l’<b>ordre</b> des champs donne les offsets : 0x00, 0x04, 0x08…')
+code('mini_f103.h',cls='s')
+two(h('Les types')+tb([['Type','Octets','Valeurs'],['uint8_t','1','0 à 255'],['int8_t','1','−128 à 127'],['uint16_t','2','0 à 65 535'],['uint32_t','4','0 à 4 294 967 295'],['float','4','décimal']],[34,22,44],'s n'),
h('Sans structure')+code('''#define CCR5 (*(volatile uint32_t*) 0x40020058)
CCR5 |= 1;
uint32_t *p = (uint32_t*) 0x20000100;
*p = 5;          // écrit 4 octets
p++;             // avance de 4 octets
adresse = (uint32_t) tableau;''',['0x40020058'],cls='s'))
+note('piege','Un trou dans les offsets = un champ '+c('RESERVED')+'. Dans NVIC, il manque 24 mots entre ISER et ICER, d’où '+c('R0[24]')+'.'),
si='on te demande d’écrire les définitions, ou tu écris du code sans aucun .h fourni.',idx=['fichier .h','typedef struct','struct de registres','types C','firmware, écrire'])

page('ainit','H','Tout initialiser à partir de rien',
p('<b>L’ordre, toujours le même :</b> 1. horloges, 2. broches, 3. le périphérique, 4. son bit d’interruption, 5. priorité et NVIC, 6. démarrer en dernier.')
+code('programmes.c',['7500','72000','EXTI0_IRQHandler','20'],cls='s')
+tb([['Pour changer de…','Tu modifies'],['pin du bouton (Pxn)','APB2ENR du port, CRL ou CRH, EXTICR[n/4] champ n%4, RTSR et IMR bit n, IRQ et nom du handler'],['USART','horloge (APB1ENR pour 2 et 3), broches, IRQ 38 ou 39, canal DMA 6 pour USART2_RX'],['vitesse','BRR = horloge / débit'],['front','RTSR montant, FTSR descendant, les deux pour tout changement']],[24,76],'n s')
+note('verif','Ce programme est compilé avec le .h de la page précédente, puis exécuté dans le simulateur STM32 du Hub : bouton, réception et DMA répondent comme prévu.'),
si='on te demande toute la configuration, par registres, sans rien te donner.',idx=['initialisation complète','ordre de configuration','EXTI, configurer','USART, configurer','DMA, configurer'])

for n,a,_ in [('GPIOA',0x40020000,0),('GPIOB',0x40020400,1),('GPIOC',0x40020800,2),('GPIOD',0x40020C00,3),('RCC',0x40023800,None),('SYSCFG',0x40013800,None),('EXTI',0x40013C00,None),('USART1',0x40011000,None),('USART2',0x40004400,None),('USART6',0x40011400,None),('DMA1',0x40026000,None),('DMA2',0x40026400,None)]:F4B[n]=a
page('af4','H','Si le sujet est sur STM32F4',
p('Le cours montre la HAL sur F4 (Nucleo F401RE : LED PA5, bouton PC13). <b>NVIC, SysTick et SCB : identiques.</b> EXTI : mêmes registres, autre adresse.')
+two(h('Bases')+tb([['GPIOA / B / C / D','0x4002 0000 / 0400 / 0800 / 0C00'],['RCC','0x4002 3800'],['SYSCFG (à la place d’AFIO)','0x4001 3800'],['EXTI','0x4001 3C00'],['USART1 / 2 / 6','0x4001 1000 / 0x4000 4400 / 0x4001 1400'],['DMA1 / DMA2','0x4002 6000 / 0x4002 6400']],[42,58],'s',False),
h('Horloges (RCC)')+rt('RCC',[('AHB1ENR',0x30,'{GPIOAEN:0}, {GPIOBEN:1}, {GPIOCEN:2}, {GPIODEN:3}, {DMA1EN:21}, {DMA2EN:22}'),('APB1ENR',0x40,'{TIM2EN:0}, {USART2EN:17}, {I2C1EN:21}'),('APB2ENR',0x44,'{USART1EN:4}, {SPI1EN:12}, {SYSCFGEN:14}')],(22,14,64),log=F4R))
+h('GPIO : 2 bits par pin, décalage 2 × n')
+rt('GPIO',[('MODER',0,'00 entrée · 01 sortie · 10 alternative · 11 analogique'),('OTYPER',4,'1 bit : 0 push-pull · 1 open-drain'),('OSPEEDR',8,'vitesse : 00 lente … 11 très rapide'),('PUPDR',0xC,'00 rien · 01 pull-up · 10 pull-down'),('IDR',0x10,'lire. <b>ODR</b> : 0x14, écrire'),('BSRR',0x18,'bit n : à 1 · bit n + 16 : à 0. Il n’y a pas de BRR'),('AFR[0]',0x20,'pins 0 à 7, 4 bits par pin : AF7 USART1, 2 · AF8 USART6 · AF5 SPI · AF4 I2C · AF1, 2 timers'),('AFR[1]',0x24,'pins 8 à 15')],log=F4R)
+h('DMA : 8 streams, et un canal à choisir dans chacun')
+rt('DMA_Stream',[('CR',0,'{EN:0} · {TEIE:2} · {HTIE:3} · {TCIE:4} · {DIR:7-6} (00 P→M, 01 M→P, 10 M→M) · {CIRC:8} · {PINC:9} · {MINC:10} · {PSIZE:12-11} · {MSIZE:14-13} · {PL:17-16} · {CHSEL:27-25} canal'),('NDTR',4,'nombre de données'),('PAR',8,'adresse périphérique (la source en M→M)'),('M0AR',0xC,'adresse mémoire (la destination en M→M)'),('FCR',0x14,'FIFO')],log=F4R)
+p('Adresse = base + <b>0x10 + 0x18 × stream</b> + offset. Flags : LISR (0x00) et HISR (0x04) ; effacer avec LIFCR (0x08) et HIFCR (0x0C).')
+tb([['Stream','0 ou 4','1 ou 5','2 ou 6','3 ou 7'],['HT · TC (streams 0 à 3 dans LISR, 4 à 7 dans HISR)','4 · 5','10 · 11','20 · 21','26 · 27']],[48,13,13,13,13],'s k')
+two(tb([['Demande','DMA, stream, canal'],['USART2_RX / TX','DMA1, S5 / S6, canal 4'],['USART1_RX / TX','DMA2, S2 ou S5 / S7, canal 4'],['ADC1','DMA2, S0 ou S4, canal 0'],['SPI1_RX / TX','DMA2, S0 ou S2 / S3 ou S5, canal 3'],['mémoire → mémoire','<b>DMA2 seulement</b>']],[38,62],'s n'),
tb([['Handler F4','IRQ'],['EXTI et USART1, 2','comme sur F1'],['USART6','71'],['DMA1_Stream0 à 6 · 7','11 à 17 · 47'],['DMA2_Stream0 à 4 · 5 à 7','56 à 60 · 68 à 70']],[62,38],'s n'))
+code('''RCC->AHB1ENR |= (1u << 0) | (1u << 2);                  // ports A et C
GPIOA->MODER = (GPIOA->MODER & ~(3u << 10)) | (1u << 10);      // PA5 sortie
RCC->APB2ENR |= 1u << 14;                                      // SYSCFG
SYSCFG->EXTICR[3] = (SYSCFG->EXTICR[3] & ~(0xFu << 4)) | (2u << 4);   // ligne 13 : port C
EXTI->FTSR |= 1u << 13;  EXTI->IMR |= 1u << 13;  NVIC->ISER[1] = 1u << 8;   // IRQ 40''',['10','13','3','4'],'Bouton PC13 et LED PA5, par registres',cls='s'),
si='le sujet parle de MODER, AHB1ENR, SYSCFG, d’un « stream » ou de STM32F4.',idx=['STM32F4','MODER','SYSCFG','stream','AHB1ENR','AFR'])

GL=[('ACK','Acknowledge','le récepteur répond « bien reçu » (0) en I2C'),('ADC','Analog to Digital Converter','transforme une tension en nombre','aper'),('AFIO','Alternate Function I/O','choisit quel port est relié à chaque ligne EXTI','handlers'),('AHB, APB','Advanced High-performance / Peripheral Bus','les bus rapide et lents de la puce','carte'),('AIRCR','Application Interrupt and Reset Control Register','groupe de priorité, avec la clé 0x05FA','nvicreg'),('ARR','Auto-Reload Register','dernière valeur d’un timer','aper'),
('BASEPRI','Base Priority','bloque les priorités de valeur ≥ x','cortex'),('BRR','Bit Reset Register','GPIO : met des pins à 0','gpio'),('BRR','Baud Rate Register','USART : la vitesse','ausart'),('BSRR','Bit Set/Reset Register','met un pin à 1 ou à 0 sans toucher aux autres','gpio'),('CCR','Channel Configuration Register','DMA : comment copier','ccr'),('CIRC','Circular','le DMA recommence sans fin','htc'),
('CMAR','Channel Memory Address Register','DMA : adresse côté mémoire','ccr'),('CMSIS','Cortex Microcontroller Software Interface Standard','les .h communs à tous les Cortex'),('CNDTR','Channel Number of Data Register','DMA : combien de données restent','ccr'),('CNF','Configuration','2 bits hauts du quartet d’un pin','gpio'),('CPAR','Channel Peripheral Address Register','DMA : adresse côté périphérique','ccr'),('CPOL, CPHA','Clock Polarity, Clock Phase','SPI : repos de l’horloge, front de lecture','spi'),
('CRL, CRH','Configuration Register Low / High','mode des pins 0 à 7 / 8 à 15','gpio'),('CTRL','Control','SysTick : marche, interruption, horloge','acoeur'),('DIR','Direction','DMA : 0 = CPAR vers CMAR','ccr'),('DMA','Direct Memory Access','circuit qui copie sans le processeur','ccr'),('DMAR, DMAT','DMA Receive / Transmit','USART : demander au DMA','ausart'),('DR','Data Register','la donnée reçue ou à envoyer','ausart'),
('EN','Enable','met en marche, toujours en dernier','ccr'),('EXTI','External Interrupt','surveille les fronts des pins','handlers'),('EXTICR','External Interrupt Configuration Register','port relié à une ligne','agpio'),('FAULTMASK','Fault Mask','bloque tout sauf NMI','cortex'),('FIFO','First In, First Out','file d’attente'),('FSM','Finite State Machine','machine à états','fsm'),
('FTSR','Falling Trigger Selection Register','réagir au front descendant','agpio'),('GPIO','General Purpose Input/Output','les pins','gpio'),('HAL','Hardware Abstraction Layer','bibliothèque de ST','ahal'),('HCLK','AHB Clock','l’horloge du processeur','nombres'),('HT','Half Transfer','DMA : la moitié est copiée','htc'),('I2C','Inter-Integrated Circuit','bus à 2 fils avec adresses','serie'),
('IABR','Interrupt Active Bit Register','handler commencé, pas fini','nvicreg'),('ICER','Interrupt Clear-Enable Register','écrire 1 interdit l’IRQ','nvicreg'),('ICPR','Interrupt Clear-Pending Register','écrire 1 annule l’attente','nvicreg'),('ICSR','Interrupt Control and State Register','demander PendSV','acoeur'),('IDR','Input Data Register','lire les pins','gpio'),('IE','Interrupt Enable','suffixe : ce flag peut sonner','ausart'),
('IFCR','Interrupt Flag Clear Register','DMA : effacer les flags','adma'),('IMR','Interrupt Mask Register','EXTI : lignes autorisées','agpio'),('IP','Interrupt Priority','priorité, bits 7 à 4','nvicreg'),('IPSR','Interrupt Program Status Register','numéro de l’exception en cours','cortex'),('IRQ','Interrupt Request','la demande d’interruption','regles'),('ISER','Interrupt Set-Enable Register','écrire 1 autorise l’IRQ','nvicreg'),
('ISPR','Interrupt Set-Pending Register','IRQ en attente','nvicreg'),('ISR','Interrupt Service Routine','le handler','recette'),('ISR','Interrupt Status Register','DMA : flags HT, TC, TE','adma'),('LOAD','Reload value','SysTick : période − 1','acoeur'),('MEM2MEM','Memory to Memory','DMA : copie de tableau à tableau','ccr'),('MINC, PINC','Memory / Peripheral Increment','l’adresse avance','ccr'),
('MISO, MOSI','Master In Slave Out, Master Out Slave In','les deux fils de données SPI','spi'),('MSIZE, PSIZE','Memory / Peripheral Size','taille d’une donnée de chaque côté','ccr'),('MSP, PSP','Main / Process Stack Pointer','pile du noyau / des tâches','cortex'),('NMI','Non-Maskable Interrupt','impossible à bloquer','cortex'),('NVIC','Nested Vectored Interrupt Controller','reçoit toutes les IRQ, choisit la plus forte','nvicreg'),('ODR','Output Data Register','écrire les pins','gpio'),
('ORE','Overrun Error','octet perdu : DR pas lu à temps','ausart'),('PendSV','Pendable Service Call','travail remis à plus tard, changement de tâche','cortex'),('PL','Priority Level','priorité entre canaux DMA','ccr'),('PLL','Phase-Locked Loop','multiplie l’horloge : 8 → 72 MHz','carte'),('POP, PUSH','','reprendre / sauver 8 registres, 12 cycles','regles'),('PR','Pending Register','EXTI : front arrivé, écrire 1 efface','agpio'),
('PRIMASK','Priority Mask','bloque toutes les interruptions','cortex'),('PSC','Prescaler','diviseur d’un timer','aper'),('PWM','Pulse Width Modulation','signal dont on règle la durée à 1','briques'),('RCC','Reset and Clock Control','donne l’horloge aux périphériques','carte'),('RTOS','Real-Time Operating System','partage le processeur, temps prévisible','race'),('RTSR','Rising Trigger Selection Register','réagir au front montant','agpio'),
('RXNE','Receive data register Not Empty','un octet est arrivé','ausart'),('SCB','System Control Block','réglages du cœur','acoeur'),('SCL, SDA','Serial Clock, Serial Data','les deux fils I2C','serie'),('SHP','System Handler Priority','priorités de SVC, PendSV, SysTick','acoeur'),('SPI','Serial Peripheral Interface','bus série avec horloge','spi'),('SR','Status Register','les flags','ausart'),
('/SS, NSS','Slave Select','0 = cet esclave est choisi','spi'),('STIR','Software Trigger Interrupt Register','lancer une IRQ par logiciel','acoeur'),('SVC','Supervisor Call','demander un service à l’OS, tout de suite','cortex'),('SysTick','System Tick timer','compteur 24 bits du cœur','acoeur'),('TC','Tail Chaining','d’un handler au suivant, 6 cycles','regles'),('TC','Transfer / Transmission Complete','DMA ou USART : tout est fini','htc'),
('TE, RE','Transmitter / Receiver Enable','USART : émettre, recevoir','ausart'),('TXE','Transmit data register Empty','DR est vide, écris l’octet suivant','ausart'),('UART','Universal Asynchronous Receiver Transmitter','série sans horloge','serie'),('UE','USART Enable','met l’USART en marche','ausart'),('UIF','Update Interrupt Flag','le timer a fini un tour','aper'),('VAL','Current value','SysTick : valeur actuelle','acoeur'),
('VTOR','Vector Table Offset Register','adresse de la table des vecteurs','nvicreg'),('WFI','Wait For Interrupt','dormir jusqu’à la prochaine interruption','race')]
MOTS=[('Anti-rebond','ignorer les faux fronts d’un bouton','rebond'),('Callback','ta fonction, appelée par la HAL','hal'),('Canal','une tâche de copie du DMA','ccr'),('Data race','une ISR arrive entre le test et l’action','race'),('Double buffer','on traite une moitié, le DMA remplit l’autre','htc'),('Exception','mot général : IRQ et évènements du cœur','cortex'),('Flag','bit mis à 1 par le matériel','prio'),('Front','passage 0 → 1 (montant) ou 1 → 0 (descendant)','handlers'),('Global (interruption)','une seule ligne IRQ pour tous les flags d’un périphérique','qc1'),('Handler','fonction lancée par une interruption','recette'),('Late arrival','une plus forte arrive pendant le PUSH et passe','regles'),('Little endian','l’octet de poids faible est rangé en premier','dma24'),('Masque','nombre qui choisit des bits','masques'),('Pending bit','la demande attend','prio'),('Polling','demander sans arrêt « c’est prêt ? »','serie'),('Préemption','qui peut interrompre qui','prio'),('Section critique','quelques lignes, interruptions coupées','race'),('Snapshot','copie prise dans la section critique','race'),('Sous-priorité','qui passe d’abord parmi ceux qui attendent','prio'),('Superloop','while(1) qui appelle les tâches une à une','race'),('Top / bottom half','l’urgent dans le handler, le reste dans main','race'),('Vecteur','adresse du handler, rangée dans la table','avect'),('volatile','relire la variable à chaque fois','race')]
def gl(L):return '<div class="gl">'+''.join(f'<div><b>{a}</b>'+(f' <i>{e}</i>' if e else '')+f' : {t}'+(f'. {{{{{r[0]}}}}}' if r else '.')+'</div>' for a,e,t,*r in L)+'</div>'
page('glos1','H','Glossaire : les abréviations, A à I',p('Le sigle, son nom complet, ce que c’est en une phrase, et la page où on s’en sert.')+gl([g for g in GL if g[0].strip('/')[0].upper()<='I'])+h('Sources')+p('Classroom 2026-2027 : Ch. 1 à 6, conception d’applications, exercices 00, 01, 05, 06, 08, 09, 10 et corrigés, DS 2026 corrigé. Sujets GL3 de 2019, 2021, 2022, 2024 et 2026. Le sujet 2023 n’est pas dans le Drive ; celui de 2025 est le sujet RT3. La feuille réponses et les annexes 1 à 3 du sujet 2026 manquent dans le scan.')
+p('Document non officiel. Les chronogrammes sont recalculés par programme, et les codes longs sont compilés et testés en simulation sur PC, pas sur une carte. Les adresses, les bits et les numéros d’IRQ de la partie H sont comparés automatiquement avec les fichiers officiels de ST (stm32f103xe.h, stm32f401xe.h, core_cm3.h).'),si='tu as oublié ce que veut dire un sigle.',idx=['glossaire','abréviations'])
page('glos2','H','Glossaire : L à W, et les mots du cours',gl([g for g in GL if g[0].strip('/')[0].upper()>'I'])+h('Les mots du cours')+gl([(a,'',t,r) for a,t,r in MOTS]),si='tu as oublié ce que veut dire un sigle ou un mot du cours.',idx=['glossaire','abréviations','interruption globale','polling','late arrival'])
