from core import *
def path():
    o=box(2,20,112,56,'Périphérique','flag + IT enable','#CFE0E6')+box(170,8,120,38,'ISPR','en attente ?','#F4E2B8')+box(170,58,120,38,'ISER','autorisée ?','#F4E2B8')+box(338,30,56,42,'ET')+box(440,20,122,60,'Priorité','IP : plus forte que\nce qui tourne ?','#D5E6D3')+box(610,24,106,52,'CPU','PUSH, vecteur,\nhandler')
    o+=arrow(116,44,168,30)+T(140,26,'IRQ',9.5)+arrow(292,27,336,44)+arrow(292,77,336,58)+arrow(396,51,438,51)+arrow(564,51,608,51)
    return svg(720,102,o)
page('nvicreg','D','NVIC : registres, numéros, priorités',path()
+two(h('Registre et bit')+p('<span class="big">reg = n / 32 &nbsp; bit = n % 32</span>')+p('USART1 : n = 37 → ISER[1], bit 5. EXTI15_10 : n = 40 → ISER[1], bit 8. EXTI4 : n = 10 → ISER[0], bit 10.')
+tb([['Registre','Offset','Écrire 1 au bit n'],['ISER / ICER','00 / 80','autoriser / interdire'],['ISPR / ICPR','100 / 180','mettre en attente / annuler'],['IABR','200','lecture : handler en cours ?'],['IP[n]','300 + n','8 bits par IRQ, seuls 7 à 4 servent'],['STIR = n','E00','déclencher par logiciel']],[29,22,49],'s')+p('Base 0xE000 E100. Toutes les adresses : {{acoeur}}.'),
h('Code')+code('''uint8_t n = 37;
NVIC->ISER[n >> 5] = 1u << (n & 0x1F);
NVIC->ICER[n >> 5] = 1u << (n & 0x1F);
NVIC->ICPR[n >> 5] = 1u << (n & 0x1F);

// groupe 2 : clé 05FA obligatoire
SCB->AIRCR = (SCB->AIRCR & 0x0000F8FF)
           | (0x05FAu << 16) | (5u << 8);

// préemption 1, sous-priorité 2
NVIC->IP[n] = ((1 << 2) | 2) << 4;   // 0x60''',['37'],cls='s')+p('En HAL : '+c('HAL_NVIC_SetPriority(USART1_IRQn, 1, 2)')+' puis '+c('HAL_NVIC_EnableIRQ(USART1_IRQn)')+'.'))
+h('Couper les 4 bits de priorité')
+tb([['Groupe','Code AIRCR','Préemption','Sous-priorité','Valeur dans IP[n]'],['0 (reset)','111','0 bit','4 bits : 0 à 15','sub &lt;&lt; 4'],['1','110','1 bit : 0, 1','3 bits : 0 à 7','(pre &lt;&lt; 3 | sub) &lt;&lt; 4'],['2','101','2 bits : 0 à 3','2 bits : 0 à 3','(pre &lt;&lt; 2 | sub) &lt;&lt; 4'],['3','100','3 bits : 0 à 7','1 bit : 0, 1','(pre &lt;&lt; 1 | sub) &lt;&lt; 4'],['4 (conseillé)','011','4 bits : 0 à 15','0 bit','pre &lt;&lt; 4']],[17,15,20,20,28],'s n')
+h('Table des vecteurs')+p('<span class="big">adresse du vecteur = VTOR + 4 × (n + 16)</span>')
+p('Les 16 premières cases appartiennent au cœur. USART1 : 4 × 53 = 212 = <b>0xD4</b>. Case 0 : sommet de pile (MSP). Case 1 (0x04) : Reset_Handler.')
+tb([['Exception','1 Reset','2 NMI','3 HardFault','11 SVCall','14 PendSV','15 SysTick','16 + n'],['Priorité','−3','−2','−1','réglable','réglable','réglable','réglable']],[15,11,10,14,13,13,13,11],'s k')
+h('IRQ du STM32F103 (liste complète {{avect}})')
+tb([['6 à 10','11 à 17','18','23','28 à 30','31, 32','33, 34','35, 36','37 à 39','40','56 à 59'],['EXTI0 à 4','DMA1 c1 à c7','ADC1_2','EXTI9_5','TIM2 à 4','I2C1 ev, er','I2C2 ev, er','SPI1, 2','USART1 à 3','EXTI15_10','DMA2']],None,'s k m')
+note('piege','ISER, ICER, ISPR, ICPR : <b>écrire 0 ne fait rien</b>. Pour désactiver, écris 1 dans ICER. Et ISER prend le numéro d’<b>IRQ</b>, pas le numéro d’exception. SysTick (−1) n’est pas dans ISER.'),
si='le sujet parle de ISER, IP, AIRCR, d’un numéro d’IRQ ou d’une adresse de vecteur.',idx=['ISER','ICER','ISPR','ICPR','IABR','IP[n]','AIRCR','groupe de priorité','table des vecteurs','VTOR','numéros d’IRQ','NVIC'])

def states():
    o=box(20,44,120,46,'Inactive','pend 0, act 0','#fff')+box(220,44,130,46,'En attente','pend 1, act 0','#F4E2B8')+box(430,44,130,46,'Active','pend 0, act 1','#F3D3CC')+box(600,44,116,46,'Active et\nen attente','','#E4D8EE')
    o+=arrow(142,60,218,60)+T(180,52,'IRQ monte',10)+arrow(352,60,428,60)+T(390,52,'démarre',10)+arrow(562,60,598,60)+T(580,38,'IRQ encore',9.5)
    o+=f'<path d="M495 92V112H80" fill="none" stroke="{INK}" stroke-width="1.4"/>'+arrow(80,112,80,92)+T(180,107,'le handler finit, IRQ à 0',10)+f'<path d="M285 42V20H80" fill="none" stroke="{INK}" stroke-width="1.4"/>'+arrow(80,20,80,42)+T(182,15,'ICPR : annulée',10)
    o+=f'<path d="M658 92V134H285" fill="none" stroke="{INK}" stroke-width="1.4"/>'+arrow(285,134,285,92)+T(480,129,'le handler finit : elle repart',10)
    return svg(720,140,o)
page('cortex','D','Cortex-M : états, silence, modes, SVC',h('La vie d’une interruption')+states()
+ul('<b>pending</b> monte quand la ligne IRQ monte, ou si elle est encore à 1 à la fin du handler.','Un seul bit : 3 impulsions avant le démarrage = <b>1</b> exécution.','Interdite dans ISER mais en attente : elle partira <b>dès</b> qu’on l’autorise. Pour l’éviter, écris ICPR avant ISER.')
+h('« Ne pas déranger » (registres du cœur, sans adresse : MRS, MSR)')
+tb([['Registre','Bloque','Fonction'],['PRIMASK = 1','tout, sauf NMI et HardFault',c('__disable_irq()')+' / '+c('__enable_irq()')],['FAULTMASK = 1','tout, sauf NMI',c('__set_FAULTMASK(1)')],['BASEPRI = x','les priorités de valeur <b>≥ x</b>. 0 = ne bloque rien',c('__set_BASEPRI(0xB0)')],['IPSR','rien : numéro de l’exception en cours, 0 hors handler',c('__get_IPSR() != 0')]],[18,46,36],'n s')
+p('<b>Exemple.</b> Priorités 0xA0, 0xB0, 0xD0 et BASEPRI = 0xB0 : 0xB0 et 0xD0 sont bloquées, 0xA0 passe.')
+h('Modes et droits')
+two(tb([['Mode','Quand','Droits'],['Thread','main, tâches','selon PRIV'],['Handler','tout handler','toujours privilégié']],[24,40,36],'s')+tb([['CONTROL','0 (reset)','1'],['PRIV (bit 0)','privilégié','non privilégié'],['SPSEL (bit 1)','pile MSP','pile PSP']],[34,32,34],'s'),
tb([['Qui','PRIV','SPSEL'],['Tâche utilisateur','1','1'],['Tâche de l’OS','0','1'],['Noyau, handlers','0','0']],[50,25,25],'s')+p('Privilégié → non privilégié : on écrit PRIV = 1. <b>Dans l’autre sens, impossible seul</b> : il faut une exception (SVC), dont le handler remet PRIV à 0.'))
+h('SVC, PendSV, SysTick dans un OS')
+tb([['','Déclenchée par','Type','Priorité','Rôle'],['SVC','l’instruction SVC','synchrone : tout de suite','la plus haute réglable','une tâche demande un service ; démarrer la 1<sup>re</sup> tâche'],['PendSV',c('SCB->ICSR = 1u << 28'),'asynchrone : quand c’est calme','la plus basse','changer de tâche'],['SysTick','le timer','périodique','basse','donner le tick de l’OS']],[11,24,23,17,25],'n s')
+note('rep','« Le changement de tâche est dans PendSV car il n’est pas urgent : avec la plus basse priorité, il attend la fin de toutes les interruptions. Il peut aussi être demandé d’ailleurs que de SysTick. »')
+note('piege','Exécuter SVC dans un handler de priorité égale ou plus forte provoque un <b>HardFault</b> : SVC doit passer tout de suite et ne le peut pas.')
+p('<b>Synchrone</b> : causé par une instruction (division par 0, accès interdit, SVC). <b>Asynchrone</b> : vient de l’extérieur du programme (bouton, UART, timer, PendSV).'),
si='question sur PRIMASK, BASEPRI, les modes, les piles, SVC ou PendSV.',idx=['PRIMASK','BASEPRI','FAULTMASK','IPSR','CONTROL','mode Handler, mode Thread','MSP, PSP','SVC','PendSV','privilégié','HardFault','synchrone, asynchrone','pending et active'])

def halp():
    o=box(2,8,150,44,'EXTI15_10_IRQHandler','stm32f4xx_it.c')+box(196,8,186,44,'HAL_GPIO_EXTI_IRQHandler','efface le flag','#E5E1D6')+box(426,8,170,44,'HAL_GPIO_EXTI_Callback','<b>toi</b>'.replace('<b>','').replace('</b>',''),'#D5E6D3')
    o+=arrow(154,30,194,30)+arrow(384,30,424,30)+T(656,26,'La seule fonction',10)+T(656,39,'que tu écris',10)
    return svg(720,58,o)
page('hal','D','Interruptions avec la HAL',p('Le fichier généré appelle la HAL, la HAL efface le flag, puis appelle <b>ta</b> fonction. '+c('__weak')+' : version vide par défaut, remplacée par la tienne si elle a le même nom.')+halp()
+tb([['Je lance','Ce qui arrive','Ma fonction'],
['mode '+c('GPIO_MODE_IT_RISING')+' ou '+c('FALLING'),'un front sur le pin',c('HAL_GPIO_EXTI_Callback(uint16_t pin)')],
[c('HAL_UART_Receive_IT(&h, buf, N)'),'N octets reçus',c('HAL_UART_RxCpltCallback(h)')],
[c('HAL_UART_Transmit_IT(&h, buf, N)'),'N octets envoyés',c('HAL_UART_TxCpltCallback(h)')],
[c('HAL_UART_Receive_DMA(&h, buf, N)'),'moitié, puis tout',c('HAL_UART_RxHalfCpltCallback')+', puis '+c('RxCpltCallback')],
['une erreur UART','ORE, FE, PE',c('HAL_UART_ErrorCallback(h)')],
[c('HAL_DMA_Start_IT(&hdma, s, d, n)'),'mémoire copiée','celle donnée à '+c('HAL_DMA_RegisterCallback')],
[c('HAL_SYSTICK_Config(HCLK / 1000)'),'chaque ms',c('HAL_SYSTICK_Callback()')]],[38,22,40],'n s')
+two(h('Bouton PC13, LED PA5')+code('''GPIO_InitTypeDef s = {0};
__HAL_RCC_GPIOC_CLK_ENABLE();
s.Pin  = GPIO_PIN_13;
s.Mode = GPIO_MODE_IT_FALLING;
s.Pull = GPIO_PULLUP;
HAL_GPIO_Init(GPIOC, &s);
HAL_NVIC_SetPriority(EXTI15_10_IRQn, 4, 0);
HAL_NVIC_EnableIRQ(EXTI15_10_IRQn);

void HAL_GPIO_EXTI_Callback(uint16_t pin) {
  if (pin == GPIO_PIN_13)
    HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
}''',['GPIO_PIN_13','GPIOC','EXTI15_10_IRQn','GPIO_PIN_5','GPIO_MODE_IT_FALLING'],cls='s'),
h('UART : recevoir « Bonjour »')+code('''uint8_t msg[7];
HAL_UART_Receive_IT(&huart2, msg, 7);

void HAL_UART_RxCpltCallback(
                UART_HandleTypeDef *h) {
  if (memcmp(msg, "Bonjour", 7) == 0) {
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, 1);
    HAL_UART_Transmit_IT(h, (uint8_t*)"OK", 2);
  } else {
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, 0);
    HAL_UART_Transmit_IT(h, (uint8_t*)"KO", 2);
  }
  HAL_UART_Receive_IT(h, msg, 7); // relancer
}''',['7','"Bonjour"','huart2'],cls='s'))
+h('Ce que font Transmit_IT et le handler, à l’intérieur')
+ul(c('HAL_UART_Transmit_IT')+' <b>n’envoie rien</b> : elle range pointeur, taille et compteur dans le handle, puis met TXEIE à 1.','À chaque TXE, le handler écrit <b>un</b> octet dans DR, avance le pointeur, décrémente le compteur.','Compteur à 0 : TXEIE = 0, puis '+c('TxCpltCallback')+'. Sans TXEIE = 0, un DR vide redéclenche sans fin.')
+h('HAL_Delay et SysTick')+p(c('HAL_Init()')+' règle SysTick à 1 ms. Son handler fait '+c('uwTick++')+', et '+c('HAL_Delay(d)')+' attend que '+c('HAL_GetTick() - départ')+' atteigne d.')
+note('piege',c('HAL_Delay')+' dans un handler qui a la même préemption que SysTick, ou une plus forte : uwTick n’avance plus, attente infinie. C’est le même bug que le sujet 2024 {{ch24}}.')
+note('ecart','La diapo de '+c('UART_Transmit_IT')+' décrémente le compteur deux fois. Une seule suffit. Une autre diapo place PR à 0x10 : c’est SWIER, PR est à <b>0x14</b>.'),
si='le sujet utilise des fonctions HAL_… et des callbacks.',idx=['callback','__weak','HAL_GPIO_EXTI_Callback','HAL_UART_RxCpltCallback','HAL_UART_Transmit_IT','HAL_UART_Receive_IT','HAL_Delay','HAL_SYSTICK_Config'])
