from core import *
def flow():
    o=box(4,12,108,44,'Front sur un pin','EXTI','#CFE0E6')+box(4,68,108,44,'Octet reçu','USART, RXNE','#CFE0E6')+box(4,124,108,44,'Le temps passe','SysTick','#CFE0E6')
    o+=box(206,12,150,44,'EXTIx_IRQHandler','démarre, compte, note','#fff')+box(206,68,150,44,'USARTx_IRQHandler','lit DR, décide','#fff')+box(206,124,150,44,'SysTick_Handler','compte, agit à l’heure','#fff')
    o+=box(452,50,150,80,'Variables volatile','compteur de temps\nétape, indices\ndrapeau « occupé »','#F4E2B8')
    o+=box(640,68,76,44,'main','initialise\npuis dort')
    for y in(34,90,146):o+=arrow(114,y,204,y)
    o+=arrow(358,34,450,70)+arrow(358,90,450,90)+arrow(358,146,450,112)+arrow(638,90,604,90)
    return svg(720,176,o)
page('recette','B','La recette du code sans blocage',p('<b>L’idée :</b> personne n’attend. Chaque handler fait une petite chose, range l’information dans une variable globale et sort. '+c('SysTick')+' donne l’heure.')+flow()
+two(h('Les 7 étapes')+ol('<b>Les évènements</b> : un front = EXTI, un octet = USART, une durée = SysTick, un bloc de données = DMA.','<b>Le tick</b> : la plus petite durée demandée, souvent 1 µs. '+c('SysTick_Config(SystemCoreClock / 1000000)')+'.','<b>Dessine le signal</b> et découpe-le en étapes : 0, 1, 2…','<b>Les variables</b>, toutes '+c('volatile')+' : temps écoulé, étape, indice de bit, indice d’octet, occupé.','<b>Le départ</b> remet tout à zéro, puis lance SysTick.','<b>SysTick</b> : j’incrémente. Pas encore l’heure ? '+c('return')+'. Sinon : l’action de l’étape, puis l’étape suivante.','<b>La fin</b> : arrêter ou libérer, réautoriser l’EXTI.'),
h('Le squelette à recopier')+code('''volatile uint32_t us, etape;
volatile uint8_t  occupe = 0;

void EXTIx_IRQHandler(void) {
  if (EXTI->PR & (1u << x)) {
    EXTI->PR = 1u << x;    // efface
    us = 0; etape = 0;
    occupe = 1;
  }
}

void SysTick_Handler(void) {
  if (!occupe) return;
  if (++us < DUREE) return;
  us = 0;
  switch (etape) {
    case 0: /* action */ etape = 1; break;
    case 1: /* action */ occupe = 0; break;
  }
}''',['x','DUREE','EXTIx_IRQHandler']))
+h('Les réponses à préparer avant le code (3 points en 2024)')
+tb([['Interruption','Configuration (évènement)','Handler','Rôle'],['EXTI13 (PC13)','front montant','EXTI15_10_IRQHandler','compter les fronts'],['USART2','RXNE, caractère reçu','USART2_IRQHandler','démarrer, arrêter'],['SysTick','toutes les 1 µs','SysTick_Handler','mesurer le temps']],[20,28,28,24],'s')
+tb([['Variable','Type','Rôle','Valeur de départ'],[c('us'),c('volatile uint32_t'),'temps écoulé dans l’étape','0'],[c('etape'),c('volatile uint8_t'),'où on en est dans le dessin','0'],[c('occupe'),c('volatile uint8_t'),'1 pendant le travail','0']],[16,26,36,22],'s')
+two(note('piege','Interdit dans un handler : '+c('while (attendre)')+', '+c('HAL_Delay()')+'. Un '+c('if')+' est permis, une boucle qui attend non.'),note('piege','Il n’y a qu’<b>un seul</b> SysTick. Deux durées à suivre = deux compteurs dans le même handler, pas deux handlers.')),
si='le sujet dit « sans code bloquant », « uniquement avec des interruptions », « donner le code des handlers ».',idx=['handler','volatile','SysTick_Handler','variables globales','code bloquant'])

def extip():
    o=''
    for i,t in enumerate(['PA4','PB4','PC4','PD4']):o+=box(4,6+i*27,46,22,t,s=10.5)+arrow(52,17+i*27,112,62)
    o+=box(114,34,92,56,'AFIO','choisit le port\nEXTICR','#F4E2B8')+arrow(208,62,246,62)+box(248,22,150,80,'EXTI, ligne 4','RTSR / FTSR : quel front\nIMR : autorisée ?\nPR : arrivée','#CFE0E6')+arrow(400,62,438,62)+box(440,30,110,64,'NVIC','ISER : autorisée ?\nIP : priorité','#D5E6D3')+arrow(552,62,590,62)+box(592,38,124,48,'EXTI4_IRQHandler')
    return svg(720,116,o)
page('handlers','B','Pin, ligne, handler, configuration',extip()
+p('Le numéro du <b>pin</b> donne la ligne EXTI. PA4, PB4 et PC4 partagent la ligne 4 : un seul des trois à la fois.')
+two(tb([['Pins','Handler','IRQ (F1)'],['P<i>x</i>0','EXTI0_IRQHandler','6'],['P<i>x</i>1','EXTI1_IRQHandler','7'],['P<i>x</i>2','EXTI2_IRQHandler','8'],['P<i>x</i>3','EXTI3_IRQHandler','9'],['P<i>x</i>4','EXTI4_IRQHandler','10'],['P<i>x</i>5 à P<i>x</i>9','EXTI9_5_IRQHandler','23'],['P<i>x</i>10 à P<i>x</i>15','EXTI15_10_IRQHandler','40']],[30,50,20],'s'),
tb([['Source','Handler','IRQ (F1)'],['SysTick','SysTick_Handler','−1'],['USART1 / 2 / 3','USARTx_IRQHandler','37 / 38 / 39'],['DMA1 canal 1 à 7','DMA1_Channelx_IRQHandler','11 à 17'],['DMA2 canal 1, 2, 3','DMA2_Channelx_IRQHandler','56, 57, 58'],['TIM2 / 3 / 4','TIMx_IRQHandler','28 / 29 / 30'],['SPI1 / SPI2','SPIx_IRQHandler','35 / 36'],['ADC1 et ADC2','ADC1_2_IRQHandler','18']],[32,46,22],'s'))
+note('piege','Lignes 5 à 9 et 10 à 15 : un seul handler pour plusieurs pins. Teste '+c('EXTI->PR & (1u << n)')+' pour savoir qui a sonné. Et le nom doit être <b>exactement</b> celui du fichier startup.')
+h('La même chose, écrite de trois façons')
+tb([['But','Registres','Firmware (sujets)','HAL (cours)'],
['Front arrivé ?',c('EXTI->PR & (1u<<4)'),c('EXTI_GetITStatus(EXTI_Line4)'),c('__HAL_GPIO_EXTI_GET_IT(…)')],
['Effacer',c('EXTI->PR = 1u<<4'),c('EXTI_ClearITPendingBit(EXTI_Line4)'),c('__HAL_GPIO_EXTI_CLEAR_IT(…)')],
['Lire un pin',c('(GPIOA->IDR >> 4) & 1'),c('GPIO_ReadInputDataBit(GPIOA, GPIO_Pin_4)'),c('HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_4)')],
['Pin à 1',c('GPIOA->BSRR = 1u<<5'),c('GPIO_SetBits(GPIOA, GPIO_Pin_5)'),c('HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, 1)')],
['Pin à 0',c('GPIOA->BRR = 1u<<5'),c('GPIO_ResetBits(GPIOA, GPIO_Pin_5)'),c('HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, 0)')],
['Tick de 1 µs',c('SysTick_Config(HCLK/1000000)'),'identique',c('HAL_SYSTICK_Config(HCLK/1000000)')],
['Arrêter SysTick',c('SysTick->CTRL = 0'),'identique',c('HAL_SYSTICK_Config(0)')+' (diapos)'],
['Octet reçu',c('USART1->SR & (1u<<5)'),c('USART_GetITStatus(USART1, USART_IT_RXNE)'),'callback'],
['Lire l’octet',c('c = USART1->DR'),c('c = USART_ReceiveData(USART1)'),c('HAL_UART_Receive_IT(&h, &c, 1)')]],[13,25,31,31],'s n')
+h('Configurer PA4 en EXTI, front montant (si on te le demande)')
+two(code('''RCC->APB2ENR |= (1u<<0) | (1u<<2); // AFIO, GPIOA
GPIOA->CRL &= ~(0xFu << 16);       // PA4
GPIOA->CRL |=  (0x4u << 16);       // entrée flottante
AFIO->EXTICR[1] &= ~(0xFu << 0);   // ligne 4 : port A
EXTI->RTSR |= 1u << 4;             // front montant
EXTI->IMR  |= 1u << 4;             // autorisée
NVIC->IP[10]   = 1u << 4;          // priorité 1
NVIC->ISER[0]  = 1u << 10;         // IRQ 10''',['4','16','10','1'],cls='s'),
p('<b>EXTICR</b> : registre n / 4, champ de 4 bits à 4 × (n % 4). Port A = 0, B = 1, C = 2, D = 3. Pour PC13 : EXTICR[3], décalage 4, valeur 2.')+p('<b>USART1 en réception</b> : '+c('USART1->CR1 |= 1u << 5;')+' (RXNEIE), puis '+c('NVIC->ISER[1] = 1u << 5;')+' (IRQ 37).')+p('Sur STM32F4, AFIO s’appelle <b>SYSCFG</b>.'),r='a'),
si='on te demande « quelles interruptions, quels handlers » ou la configuration d’un pin.',idx=['EXTI','EXTI9_5','EXTI15_10','AFIO','SYSCFG','EXTICR','numéros d’IRQ','IMR, RTSR, FTSR, PR','USART_IRQHandler','SysTick_Config','firmware, noms des fonctions'])

b=open(ICI+'/code/briques.c').read().split('\n\n')
bb=[x for x in b]
page('briques','B','Briques prêtes à recopier',p('Des morceaux courts, à assembler. Les fonctions '+c('tick_…')+' sont des lignes à mettre dans '+c('SysTick_Handler')+'.')
+''.join(code(x,hi,cls='s') for x,hi in zip(bb,[['1000','5','0'],['500','5'],['3','10','0'],['1'],['32','31']]))
+h('Autres réflexes')+tb([['Besoin','La ligne'],['Compter des fronts','dans EXTI : '+c('if (actif) nb++;')],['Un appui sur deux',c('etat ^= 1;')],['Basculer entre deux valeurs',c('S = (S == val1) ? val2 : val1;')],['Extraire le bit i',c('(x >> i) & 1')],['Poser le bit i dans une variable à 0',c('x |= bit << i;')],['Parité paire',c('parite ^= bit;')+' pour chaque bit : vaut 1 si le nombre de 1 est impair'],['Moyenne','une somme en '+c('uint32_t')+', puis <b>une seule</b> division à la fin'],['Pourcentage entier',c('a * 100 / b')+' : multiplie d’abord']],[34,66],'s')
+note('verif','Les cinq briques ont été compilées et testées en simulation sur PC : LED 1000 ticks, clignotement, PWM 3/10, largeur d’impulsion, message « Bonjour ».'),
si='tu cherches un petit mécanisme : minuterie, clignotement, mesure de durée, réception de message.',idx=['clignoter','minuterie sans Delay','PWM logiciel','mesurer une durée','parité','moyenne','pourcentage','recevoir un message'])

bw=wave([('Bouton',[(6,0),(4,1),(4,0),(4,1),(4,0),(5,1),(4,0),(30,1)]),('Écoute',[(6,1),(40,0),(15,1)])],marks=[(6,'1er front : j’agis, je coupe','start'),(46,'fin du silence : je réécoute','start')],lab=60,h=22)
page('rebond','B','Anti-rebond (2026, partie 2)',p('Un bouton est une lame de métal : un seul appui donne plusieurs fronts. On réagit au premier, puis on n’écoute plus pendant la durée des rebonds.')+bw
+code('reb.c',['4','40000','EXTI4_IRQHandler','action()'],'Version complète : bouton sur PA4, 40 ms, SysTick à 1 µs',cls='s')
+h('Juger les 3 versions de Desactivate_Int() du sujet')
+p('EXTI4 a le numéro 10. Pour couper proprement, il faut <b>deux choses</b> : bloquer la ligne, et effacer ce qui est déjà en attente.')
+tb([['','Bloque','Efface','Verdict'],
['Version 1','NVIC (ICER) et EXTI (IMR)','PR','<b>La bonne.</b> Le flag est effacé et les rebonds sont arrêtés à la source.'],
['Version 2','NVIC (ICER) seulement','pending du NVIC et PR','Les rebonds passent encore par l’EXTI et remettent PR et pending à 1 pendant le silence. À la réactivation, le handler repart.'],
['Version 3','NVIC (ICER) et EXTI (IMR)','pending du NVIC, <b>pas PR</b>','PR reste à 1 : dès la réactivation, l’interruption repart.']],[12,25,22,41],'n s')
+note('att','Analyse non officielle : la feuille réponses et l’annexe 3 manquent dans le scan, et un nom de registre y est raturé (ICPR ou ISPR). Lis l’annexe du jour avant de recopier.')
+h('Ce que vaut chaque écriture sur le vrai circuit')
+tb([['Écriture','Effet réel'],
[c('EXTI->IMR &= ~(1u << 4)'),'Correct : IMR est un registre ordinaire.'],
[c('NVIC->ICER[0] = 1u << 10'),'Correct. Avec '+c('|=')+', la lecture de ICER rend toutes les IRQ actives, et tu les désactives toutes.'],
[c('EXTI->PR = 1u << 4'),'Correct : PR s’efface en écrivant <b>1</b>.'],
[c('EXTI->PR &= ~(1u << 4)'),'Faux : n’efface pas la ligne 4, et efface les autres lignes en attente.'],
[c('NVIC->ISPR[0] &= ~(1u << 10)'),'Sans effet : écrire 0 ne fait rien. Il faut '+c('ICPR[0] = 1u << 10')+'.']],[36,64],'n s')
+note('rep','« Dans Reactivate_Int(), on efface PR <b>avant</b> de remettre IMR à 1, sinon un rebond arrivé pendant le silence relance aussitôt le handler. »'),
si='un bouton rebondit, ou on te demande d’activer et de désactiver une interruption.',idx=['anti-rebond','Desactivate_Int','Reactivate_Int','ICER','ICPR','examen 2026','registre à écriture de 1'])

rxw=wave([('PC13',[(2,0),(1,1),(1,'X:b0'),(1,'X:b1'),(1,'X:b2'),(1,'X:b3'),(1,'X:b4'),(1,'X:b5'),(1,'X:b6'),(1,'X:b7'),(1,'X:parité'),(1,1),(2,0)])],marks=[(2,'start'),(4-.5,'1,5 T'),(4.5,'T'),(5.5,'T'),(11.5,'parité'),(12.5,'stop')],lab=50)
page('rx','B','Lire un signal série bit par bit (2022)',note('sujet','Repos à 0, start à 1, 8 bits de données, parité, stop à 1, à N × 1000 bit/s sur PC13. Parité fausse : ranger '+c("'P'")+'. Stop à 0 : ranger '+c("'S'")+'. 20 caractères dans un tableau. Aucune attente.')
+rxw+p('Un bit dure <b>T = 1000 / N µs</b>. On attend 1,5 T après le front de départ pour lire au <b>milieu</b> de chaque bit.')
+note('rep','Question 1 : « main configure les périphériques, puis ne fait plus rien. EXTI15_10 détecte le front montant du bit de start : il se désactive et lance SysTick. SysTick compte les µs et lit PC13 à chaque période : 8 bits de données, la parité, puis le stop. Ensuite il range le caractère, s’arrête et réactive EXTI15_10. »')
+code('rx.c',['13','GPIOC','20','EXTI15_10_IRQHandler',"'P'","'S'",'8'],'Question 2 : le code',cls='s')
+h('Adapter à une autre trame')+tb([['Le sujet change…','Tu changes…'],['Repos à 1 et start à 0 (vrai UART)','EXTI sur front <b>descendant</b>'],['Poids fort d’abord',c('car = (car << 1) | bit;')+' à la place de '+c('car |= bit << nbBits;')],['Pas de parité','retire le bloc parité, le stop devient le bit 8'],['9 bits de données',c('uint16_t car')+' et '+c('nbBits < 9')]],[36,64],'s n')
+note('ecart','Le corrigé du TD a 4 points à reprendre : '+c('HCLK/10000000')+' donne 0,1 µs (il faut 1 000 000) ; '+c('Parity = ~Parity')+' donne 255 (il faut '+c('^= 1')+') ; le caractère et la parité ne sont pas remis à 0 ; la lecture tombe sur le front entre deux bits.')
+note('verif','Compilé et testé en simulation : A, 0xFF, parité fausse → P, stop faux → S, 0x00, z.'),
si='il faut recevoir des données sur un simple pin, sans UART.',idx=['SoftwareSerial','réception série logicielle','examen 2022','Exercice 10','bit de start','échantillonnage'])

txw=wave([('PB6',[(2,1),(1,0),(1,'X:b0'),(1,'X:b1'),(1,'X:b2'),(1,'X:b3'),(1,'X:b4'),(1,'X:b5'),(1,'X:b6'),(1,'X:b7'),(1,1),(2,1)])],marks=[(2.5,'phase 0'),(3.5,'1'),(4.5,'2'),(10.5,'8'),(11.5,'9')],lab=50)
page('tx','B','Produire un signal série bit par bit',p('Le miroir de la page précédente. Trame UART classique : repos à 1, start à 0, 8 bits <b>poids faible d’abord</b>, stop à 1. Un bit dure T µs.')+txw
+code('tx.c',['6','22','GPIOB','T','9','8'],'Émission de n octets sur PB6, sans attente',cls='s')
+p('Une <b>phase</b> par bit. Au début du bit ('+c('us == 0')+') on pose le niveau, puis on laisse passer T ticks.')
+h('Variantes')+tb([['Besoin','Changement'],['Parité paire','une phase de plus entre 8 et le stop ; cumule '+c('parite ^= niveau;')+' pendant les phases 1 à 8'],['Poids fort d’abord',c('(buf[iCar] >> (8 - phase)) & 1')],['Deux bits de stop','laisse le niveau à 1 pendant 2 × T, ou ajoute la phase 10'],['Impulsions d’un seul pin (sonar, servo)','deux phases : haut pendant H µs, bas pendant le reste']],[32,68],'s n')
+note('astuce',c('GPIOB->BSRR = 1u << 22')+' met PB6 à 0 : les bits 16 à 31 de BSRR remettent à 0 (22 = 6 + 16). '+c('GPIOB->BRR = 1u << 6')+' fait la même chose.')
+h('Avec un vrai UART, en interruption')+p('Si le sujet te donne un USART libre, n’écris pas les bits : écris des octets dans DR.')
+code('''volatile uint8_t *pTx; volatile uint32_t reste;
void Envoyer_IT(uint8_t *data, uint32_t n) {
  pTx = data; reste = n;
  USART1->CR1 |= 1u << 7;              // TXEIE : « préviens-moi quand DR est vide »
}
void USART1_IRQHandler(void) {
  if ((USART1->SR & (1u << 7)) && (USART1->CR1 & (1u << 7))) {
    USART1->DR = *pTx++;               // écrire DR efface TXE
    if (--reste == 0) USART1->CR1 &= ~(1u << 7);   // sinon TXE relance sans fin
  }
}''',['USART1','USART1_IRQHandler'],cls='s')
+note('verif','L’émission logicielle est compilée et testée en simulation : « Ok! » ressort en 3000 ticks avec T = 100.'),
si='il faut envoyer des données sur un simple pin, ou en interruption avec l’USART.',idx=['émission série logicielle','TXEIE','bit de stop','BSRR, bits 16 à 31'])

spw=wave([('/SS',[(1,1),(20,0),(1,1)]),('SCLK',[(3,0)]+[(1,0),(1,1)]*8+[(3,0)]),('MOSI',[(3,0)]+[(2,f'X:b{i}') for i in range(7,-1,-1)]+[(3,0)])],marks=[(1,'DEBUT','start'),(3.5,'BAS'),(4.5,'HAUT','start'),(19,'FIN','start')],lab=50,h=22,gap=9)
page('spi','B','Maître SPI logiciel (2026, partie 1)',note('sujet','PB7 = SCLK, PB6 = MOSI, PB5 = /SS. Envoyer Len octets, poids fort d’abord, T = 2 × N µs. /SS descend T avant le premier bit et remonte T après le dernier. MOSI change quand SCLK descend ; l’esclave lit quand SCLK monte. '+c('SPI_Send()')+' est appelée par main. Pas de code bloquant.')
+spw+tb([['Étape','Dure','À la fin de l’étape'],['DEBUT','2N','pose le 1<sup>er</sup> bit sur MOSI'],['BAS','N','SCLK monte : l’esclave lit'],['HAUT','N','SCLK descend, puis bit suivant, ou FIN si c’était le dernier'],['FIN','2N','/SS = 1, c’est terminé']],[16,12,72],'s')
+code('spi.c',['5','6','7','GPIOB','data_To_Send','Len'],'main appelle SPI_Send()',cls='s')+code('spi_tick.c',['5','7','GPIOB','N','Len'],'Le moteur, une étape à la fois',cls='s')+code('spi_h1.c',cls='s')
+p('<b>Recevoir aussi (MISO)</b> : dans '+c('case BAS')+', ajoute '+c('recu = (recu << 1) | ((GPIOB->IDR >> miso) & 1);')+'.')
+note('verif','Compilé et testé : 0xA5, 0x01, 0xFE relus sur les fronts montants, N = 5 : premier front à 15 µs, puis tous les 10 µs. Les noms de variables de l’annexe 2 manquent dans le scan : garde ceux de ta feuille.'),
si='il faut produire une horloge et des données : SPI, registre à décalage, protocole dessiné dans le sujet.',idx=['SPI logiciel','MOSI, SCLK, /SS','examen 2026','machine à étapes'])

page('spi3','B','SPI, débit et deux boutons (2026, partie 3)',note('sujet','PA6 double le débit (400 kbit/s au plus), PA8 le divise par 2 (1 kbit/s au moins), même pendant l’envoi. Boutons à 1 au repos, 0 appuyés. Rebonds de 100 µs au plus. Quels handlers, et quel code ?')
+h('Réfléchir avant d’écrire')+ul('<b>Handlers</b> : PA6 et PA8 sont sur les lignes 6 et 8, donc <b>EXTI9_5</b>, un seul handler, front <b>descendant</b>. Et <b>SysTick</b>.','<b>Débit → N</b> : débit = 1 / T = 1000 / (2N) kbit/s. Doubler le débit = diviser N par 2.','<b>Limites</b> : 400 kbit/s demande 2N ≥ 2,5, donc N ≥ 2. 1 kbit/s demande 2N ≤ 1000, donc N ≤ 500.','<b>Tests</b> : on divise si N / 2 ≥ 2, soit '+c('N >= 4')+'. On multiplie si 2N ≤ 500, soit '+c('N <= 250')+'.','<b>Un seul SysTick</b> à 1 µs fait les deux travaux : l’horloge SPI et le silence des boutons. Il ne s’arrête donc <b>jamais</b> à la fin de l’envoi.')
+tb([['Interruption','Configuration','Handler','Rôle'],['EXTI6 et EXTI8','front descendant','EXTI9_5_IRQHandler','lire le bouton, changer N, couper 100 µs'],['SysTick','1 µs','SysTick_Handler','étapes du SPI, fin du silence']],[18,20,26,36],'s')
+code('spi_h3.c',['6','8','4','250','100','EXTI9_5_IRQHandler'],'Les deux handlers ('+c('spi_tick()')+' est celui de la page précédente)',cls='s')
+code('deact.c',['6','8'],'Les deux fonctions (le sujet autorise à les appeler sans les écrire)',cls='s')
+note('rep','« EXTI9_5 : le premier front change N et coupe les lignes 6 et 8. SysTick décompte 100 µs, puis les réactive. Comme la durée d’une étape est relue à chaque tick, le nouveau débit s’applique dès l’étape en cours, sans arrêter la transmission. »')
+two(note('piege','On lit PR <b>avant</b> d’appeler '+c('Desactivate_Int()')+', car cette fonction l’efface. Sinon on ne sait plus quel bouton a sonné.'),note('piege','Un '+c('SysTick_Config')+' dans le handler du bouton relancerait l’horloge du SPI et casserait le signal.'))
+p('<b>Même schéma ailleurs :</b> LED dont un bouton change la vitesse, chronomètre avec start et stop, PWM réglé par deux boutons. Travail 1 : compter la période. Travail 2 : le silence des boutons.')
+note('verif','Compilé et testé : pendant l’envoi de 3 octets, un appui avec 2 rebonds fait passer N de 5 à 10 une seule fois, et les octets restent corrects.'),
si='le système doit faire deux choses en même temps : un signal et des boutons.',idx=['EXTI9_5','débit','examen 2026','deux compteurs dans SysTick'])

pmw=wave([('out1',[(1,0),(1,1)]*11),('out2',[(2,1),(3,0),(4,1),(4,0),(3,1),(3,0),(3,1)])],marks=[(3,'« G »'),(18,'« S »')],lab=60,h=20,gap=9)
page('pm','B','Mesurer un signal : capteur PM25 (2024)',note('sujet','out1 → PC13, out2 → PA12, ordres par USART2 : « G » lance, « S » arrête. Taux = pourcentage × facteur. Pourcentage = temps où out2 est à 0, × 100 / temps total. Facteur = nombre de fronts montants de out1, divisé par 2 s’il est pair, par 3 s’il est impair. Précision 1 µs. Uniquement des interruptions. « G » et « S » arrivent n’importe quand.')
+pmw
+p('<b>Questions 1 et 2 : les interruptions et les variables</b>')+tb([['Interruption','Config (évènement)','Handler'],['USART2','RXNE : un caractère est reçu','USART2_IRQHandler'],['EXTI13 (PC13)','front montant','EXTI15_10_IRQHandler'],['SysTick','toutes les 1 µs','SysTick_Handler']],[24,40,36],'s')
+tb([['Variable','Rôle'],[c('mesure'),'1 entre « G » et « S ». Les autres handlers ne comptent que si elle vaut 1.'],[c('nbFronts'),'fronts montants de out1'],[c('tTot')+', '+c('tLow'),'durée totale, et durée où out2 est à 0, en µs'],[c('taux'),'le résultat']],[22,78],'s')
+code('pm25.c',['12','13','GPIOA',"'G'","'S'",'USART2_IRQHandler','EXTI15_10_IRQHandler'],'Question 3 : le code',cls='s')
+note('astuce','<b>Pourquoi lire PA12 dans SysTick ?</b> Le niveau de out2 est inconnu au départ et à l’arrivée. En le lisant à chaque µs, on n’a pas à gérer ces deux cas.')
+p('<b>L’autre solution, EXTI12 sur les deux fronts.</b> PA12 partage '+c('EXTI15_10')+' avec PC13 : teste PR pour savoir lequel a sonné. Front descendant : '+c('debut = tTot')+'. Front montant : '+c('tLow += tTot - debut')+'. À « G », lis PA12 : s’il est à 0, '+c('debut = 0')+'. À « S », s’il est à 0, ajoute le dernier morceau.')
+note('verif','Compilé et testé : 1000 µs dont 300 à 0. 8 fronts : 30 × 4 = 120. 9 fronts : 30 × 3 = 90.'),
si='il faut compter des fronts, mesurer des durées ou un pourcentage de temps, entre deux ordres.',idx=['capteur PM25','examen 2024','compter des fronts','mesurer une durée','RXNE'])
