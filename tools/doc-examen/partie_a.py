from core import *
def algo():
    R=RED;G='#3B6B45';o=''
    def st(x,y,w,n,t,s,col=INK,f='#fff'):
        return f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="4" fill="{f}" stroke="{col}" stroke-width="1.6"/>'+f'<circle cx="{x+15}" cy="{y+16}" r="10" fill="{col}"/>'+T(x+15,y+20,n,11.5,c='#fff',w=700)+T(x+30,y+20,t,12,'start',w=700)+''.join(T(x+9,y+37+k*14,l,10,'start') for k,l in enumerate(s))
    o+=st(4,8,170,1,'Lis tout le sujet',['5 min, sans rien écrire','que des lettres A à H'])+arrow(176,39,204,39)
    o+=st(206,8,160,2,'Page 2 : la lettre',['le mot du sujet donne','la lettre et le chemin'])+arrow(368,39,396,39)
    o+=st(398,8,148,3,'Suis le chemin',['ouvre les pages','dans l’ordre écrit'])+arrow(548,39,576,39)
    o+=st(578,8,138,4,'Recopie, adapte',['change seulement','ce qui est surligné'])
    o+=arrow(647,72,647,100)
    o+=f'<path d="M647 102L716 136L647 170L578 136Z" fill="#F4E2B8" stroke="{INK}" stroke-width="1.6"/>'+T(647,133,'Bloqué depuis',10.5,w=600)+T(647,147,'3 minutes ?',10.5,w=600)
    o+=arrow(576,136,548,136,R)+T(562,128,'oui',10.5,c=R,w=700)
    o+=st(398,105,148,'H','Cherche 1 minute',['un mot : p. 51, 52','un registre : p. 40 à 50'],R,'#FBEDEA')+arrow(396,136,368,136,R)
    o+=st(206,105,160,'↷','Toujours bloqué ?',['laisse 10 lignes vides,','passe à la question suivante'],R,'#FBEDEA')
    o+=f'<path d="M286 105V74" fill="none" stroke="{R}" stroke-width="1.6"/>'+arrow(286,90,286,72,R)
    o+=arrow(647,172,647,202,G)+T(660,191,'non',10.5,'start',c=G,w=700)
    o+=st(578,204,138,5,'Vérifie',['les cases de la p. 38','pour cette question'],G,'#F3F8F0')+arrow(576,235,548,235,G)
    o+=f'<path d="M472 202L546 235L472 268L398 235Z" fill="#F4E2B8" stroke="{INK}" stroke-width="1.6"/>'+T(472,232,'Encore une',10.5,w=600)+T(472,246,'question ?',10.5,w=600)
    o+=f'<path d="M396 235H190V60" fill="none" stroke="{INK}" stroke-width="1.6"/>'+arrow(190,62,190,46)+T(300,228,'oui : retour à la page 2',10.5,w=600)
    o+=arrow(472,270,472,288,G)+T(482,283,'non',10.5,'start',c=G,w=700)
    o+=f'<rect x="206" y="290" width="510" height="26" rx="4" fill="{G}"/>'+T(461,307,'5 dernières minutes : reviens aux lignes vides, puis relis tout avec la page 38',11,c='#fff',w=600)
    return svg(720,320,o)
page('cover','0','Couverture','''<h1>Bas niveau : le document d’examen</h1><p class="sub">Ch. 1 à 6, conception d’applications et toute l’annexe des registres. Le sujet ne donne rien : tout est ici.</p>'''
+h('L’algorithme')+algo()
+two(h('Le temps, sur 1 h 30')+tb([['0 à 5','lire, mettre les lettres'],['5 à 30','le chronogramme : points sûrs, commence par lui'],['30 à 70','l’application en C : tableau des handlers d’abord, code ensuite'],['70 à 85','DMA ou questions de cours'],['85 à 90','relire, page 38']],[18,82],'s',False),
h('La veille')+ul('Agrafé, recto verso.','Post-it : {{choisir,regles,recette,briques,ccr,nvicreg,carte}}.','Papier quadrillé : 1 carreau = 2 cycles. Règle, 3 couleurs.','Les diapos du cours, au cas où.'))

+h('Toutes les pages')+'@@TOC@@')

def L_(k,t):return f'<span style="display:inline-block;min-width:6mm;text-align:center;background:{PARTS[k][1]};color:#fff;font-weight:700;font-size:12pt;padding:.3mm 1mm;margin-right:1.5mm">{k}</span>{t}'
def ch(*a):return '<br>'.join(f'<b>{i}.</b> {{{{{k}}}}} : {t}' for i,(k,t) in enumerate(a,1))
def cas(*a):return '<br>'.join(f'{t} → {{{{{k}}}}}' for t,k in a)
page('choisir','0','Quelle lettre, quel chemin ?',p('Lis les lignes de haut en bas et <b>arrête-toi à la première qui va</b>. Une question peut avoir deux lettres : par exemple un code avec un DMA = B, puis C.')
+tb([['Dans la question, tu vois…','Le chemin : ces pages, dans cet ordre','Cas précis : va directement'],
[L_('A','<b>des flèches sur un axe en cycles</b>, « tracer le chronogramme », « début et fin de chaque handler »'),ch(('prio','classe les sources'),('methode','remplis le tableau et la grille'),('regles','à chaque flèche, pose les questions'),('ch22','compare avec un sujet résolu'),('fin','coche')),cas(('pending bit remis à 0 ?','prio'),('SysTick dans l’axe','ch24'),('un DMA dans l’axe','ch19'),('même priorité','ch24'))],
[L_('B','<b>« sans code bloquant »</b>, « donner le code des handlers », un signal, un bouton, un capteur'),ch(('recette','les 7 étapes, les 2 tableaux'),('handlers','pin → nom du handler'),('briques','prends les morceaux utiles'),('ainit','si on veut l’initialisation'),('fin','coche')),cas(('bouton qui rebondit','rebond'),('lire un signal bit par bit','rx'),('produire une trame','tx'),('SPI','spi,spi3'),('compter, mesurer','pm'),('sous quel tick ?','nombres'))],
[L_('C','<b>0x4002…, CCR, CNDTR</b>, deux tableaux avant et après, « DMA »'),ch(('ccr','retrouve le registre, puis les bits'),('dma24','ou {{dma19}} : suis le sujet résolu'),('adma','adresse, flag, canal'),('fin','coche')),cas(('trouver Conf et Size','dma24'),('expliquer un code','dma19'),('données sans arrêt, taille','htc'))],
[L_('D','<b>ISER, IP, AIRCR, PRIMASK</b>, SVC, PendSV, un numéro d’IRQ, HAL_…_IT'),ch(('nvicreg','registre n / 32, bit n % 32'),('acoeur','l’adresse exacte'),('cortex','modes, silence, SVC')),cas(('callback, HAL','hal'),('numéro ou vecteur','avect'))],
[L_('E','<b>des états, des transitions</b>, un feu, un ascenseur, un portail'),ch(('fsm','dessin → tableau → struct'),('feu','suis l’exemple'),('feu2','le code complet')),cas(('volatile, data race, RTOS','race'),('dormir, WFI','feu2'))],
[L_('F','<b>un pin, un masque</b>, une mémoire, une trame, « écrire le .h »'),ch(('gpio','les 4 étapes'),('masques','le bon masque'),('agpio','l’adresse')),cas(('relier une mémoire','mem'),('trame I2C, UART, nombre signé','serie'),('firmware, Init','lcd'),('écrire les définitions','ah'))],
[L_('G','<b>« expliquer », « justifier »</b>, vrai ou faux'),ch(('qc1','la réponse prête'),('qc2','vrai ou faux')),cas(('le mot est inconnu','glos1,glos2'),('pas trouvé','index'))],
[L_('H','<b>il te manque</b> une adresse, un bit, un nom, une fonction'),ch(('carte','bases et horloges'),('glos1','le sens d’un sigle')),cas(('USART, BRR','ausart'),('SPI, I2C, ADC, timer','aper'),('fonctions HAL','ahal'),('STM32F4','af4'))]],[31,38,31],'n s alg')
+two(h('Ce qui est tombé')+tb([['Sujet GL3','Exercices','Résolu'],['2026','chronogramme 4 · SPI, anti-rebond 11,5','{{rebond,spi,spi3}}'],['2024','DMA 5 · chronogramme 7,5 · capteur 7,5','{{dma24,ch24,pm}}'],['2022','questions 6 · chronogramme 7 · série 7','{{qc1,ch22,rx}}'],['2021','chronogramme 8 · firmware 12','{{lcd,qc1}}'],['2019','DMA et chronogramme','{{dma19,ch19}}']],[15,57,28],'s'),
h('Si rien ne va')+p('Découpe la question : <b>qu’est-ce qui arrive</b> (front, octet, temps, bloc de données) ? Un front = EXTI, un octet = USART, du temps = SysTick, un bloc = DMA. Puis {{recette}}. Une réponse en français avec le tableau des handlers rapporte déjà des points.')),idx=['choisir la page','algorithme','bloqué, que faire'])

page('nombres','0','Les nombres à avoir sous les yeux',two(
h('Temps')+tb([['PUSH / TC / POP','12 / 6 / 12 cycles'],['SysTick','période en cycles = valeur donnée à SysTick_Config'],['SysTick, en secondes','valeur / HCLK'],['1 µs','SysTick_Config(HCLK / 1 000 000)'],['1 ms','SysTick_Config(HCLK / 1 000)'],['Valeur max','2²⁴ − 1 = 16 777 215'],['Un bit à D bit/s','1 / D s · à N kbit/s : 1000 / N µs']],[40,60],'s',False)
+h('NVIC')+tb([['IRQ n','registre n / 32, bit n % 32'],['Vecteur','VTOR + 4 × (n + 16)'],['ISER · ICER','0xE000 E100 · + 0x80'],['ISPR · ICPR','+ 0x100 · + 0x180'],['IP[n]','0xE000 E400 + n, bits 7 à 4'],['Plus petit nombre','plus prioritaire']],[36,64],'s',False)
+h('SysTick (0xE000 E010)')+tb([['CTRL','+ 0x00','marche 0, interruption 1, HCLK 2'],['LOAD · VAL','+ 0x04 · 0x08','période − 1 · valeur actuelle']],[24,26,50],'s',False)
+h('DMA (STM32F1)')+tb([['DMA1 / DMA2','0x4002 0000 / 0x4002 0400'],['Canal x','+ 0x08 + (x − 1) × 0x14'],['CCR, CNDTR, CPAR, CMAR','+ 0x00, 0x04, 0x08, 0x0C'],['ISR / IFCR','0x00 / 0x04'],['Flags du canal x','TC : bit 4(x−1)+1 · HT : +2 · TE : +3']],[44,56],'s',False)
+h('EXTI (STM32F1 : 0x4001 0400)')+tb([['IMR','0x00','1 = ligne autorisée'],['EMR','0x04','évènement seul'],['RTSR','0x08','front montant'],['FTSR','0x0C','front descendant'],['SWIER','0x10','déclencher par logiciel'],['PR','0x14','en attente ; <b>écrire 1 efface</b>']],[22,20,58],'s',False),
h('Bases des périphériques F1')+tb([['GPIOA / B / C / D','0x4001 0800 / 0C00 / 1000 / 1400'],['RCC','0x4002 1000'],['AFIO','0x4001 0000 · EXTICR1 à 4 : + 0x08 à 0x14'],['USART1 / USART2','0x4001 3800 / 0x4000 4400'],['NVIC · SCB','0xE000 E100 · 0xE000 ED00']],[36,64],'s',False)
+h('Horloges : bit à mettre à 1')+tb([['APB2ENR','+ 0x18','AFIO 0, A 2, B 3, C 4, D 5, USART1 14'],['APB1ENR','+ 0x1C','TIM2 0, USART2 17, USART3 18, I2C1 21'],['AHBENR','+ 0x14','<b>DMA1 0, DMA2 1</b>']],[22,16,62],'s',False)
+h('GPIO')+tb([['CRL CRH IDR ODR BSRR BRR','00 04 08 0C 10 14']],[50,50],'s',False)
+h('USART (F1)')+tb([['SR','0x00','TXE 7, TC 6, RXNE 5, ORE 3, FE 1, PE 0'],['DR','0x04','la donnée'],['BRR','0x08','vitesse'],['CR1','0x0C','UE 13, PCE 10, TXEIE 7, TCIE 6, RXNEIE 5, TE 3, RE 2'],['CR3','0x14','DMAT 7, DMAR 6']],[14,16,70],'s',False)
+h('Puissances de 2')+tb([['2⁴','16','2¹²','4 096 (4 Ko)'],['2⁵','32','2¹⁶','65 536 (64 Ko)'],['2⁸','256','2²⁰','1 048 576 (1 Mo)'],['2¹⁰','1 024 (1 Ko)','2²⁴','16 777 216']],[12,34,14,40],'s',False)
+h('Hexa ↔ binaire')+tb([['0 0000','4 0100','8 1000','C 1100'],['1 0001','5 0101','9 1001','D 1101'],['2 0010','6 0110','A 1010','E 1110'],['3 0011','7 0111','B 1011','F 1111']],None,'s k m',False))
+note('astuce','Il te manque quelque chose ici ? La partie H a <b>tout</b> : adresses {{carte}}, GPIO et EXTI {{agpio}}, NVIC et SysTick {{acoeur}}, vecteurs {{avect}}, USART {{ausart}}, DMA {{adma}}.')
+note('piege','Si le sujet donne quand même une annexe avec d’autres offsets, <b>suis celle du sujet</b>.')
+h('ASCII utile')+p(c("'0'")+' = 0x30 · '+c("'A'")+' = 0x41 · '+c("'a'")+' = 0x61 · '+c("'P'")+' = 0x50 · '+c("'S'")+' = 0x53 · '+c("'G'")+' = 0x47 · fin de chaîne = 0 · '+c("'\\n'")+' = 0x0A'),idx=['adresses','offsets','SysTick_Config','ASCII','hexadécimal'])

# ───────── A
def mini(irq,fin,**k):return chrono(irq,fin,w=350,lab=52,step=10,**k)[0]
R1=mini([('E1',1,0,20,20,[0]),('E2',1,1,20,20,[5])],70)
R2=mini([('E1',1,0,16,16,[20]),('E2',2,0,20,20,[0])],76)
R3=mini([('E1',1,0,20,20,[8]),('E2',2,0,20,20,[0])],70)
R4=mini([('E1',1,0,16,16,[38]),('E2',2,0,20,20,[0])],72)
R5=mini([('E1',1,0,14,14,[29]),('E2',2,0,14,14,[10]),('E3',3,0,20,20,[0])],76)
R6=mini([('E1',1,3,20,20,[0]),('E2',1,0,20,20,[16])],70)
page('regles','A','Les règles du chronogramme',p('Trois nombres suffisent : <b>PUSH 12</b> (sauver le contexte), <b>TC 6</b> (passer d’un handler au suivant), <b>POP 12</b> (revenir). Une case blanche barrée = PUSH ou POP. Trait rouge = phase coupée.')
+two(fc(R1,'<b>1. Un handler finit, un autre attend</b> → TC, sans POP ni PUSH.'),fc(R2,'<b>2. Plus forte préemption pendant un handler</b> → PUSH, elle passe, POP, puis le premier finit ses cycles restants (8 faits, 12 à faire).'))
+two(fc(R3,'<b>3. Plus forte pendant le PUSH</b> → un seul PUSH, et c’est elle qui démarre à 12.'),fc(R4,'<b>4. Pendant un POP</b> → POP abandonné, TC de 6.'))
+two(fc(R5,'<b>5. Plus forte pendant un TC</b> → le TC repart de zéro vers elle : ici coupé à 29, nouveau TC 29 → 35.'),fc(R6,'<b>6. Même préemption</b> → elle attend la fin, même avec une meilleure sous-priorité.'))
+tb([['Question à se poser, à chaque fin de phase ou à chaque flèche','Réponse'],
['Une flèche arrive et son pending bit est déjà à 1 ?','Rien. L’évènement est <b>perdu</b> : barre-le.'],
['Je suis dans un handler. La nouvelle a une préemption <b>strictement plus petite</b> ?','Oui : PUSH tout de suite. Non : elle attend.'],
['Je suis dans un POP qui revient vers un handler interrompu ?','Seule une préemption plus petite que <b>ce handler</b> coupe le POP.'],
['Je suis dans un POP qui revient vers main ?','N’importe quelle IRQ coupe le POP.'],
['Un handler finit. Qui attend ?','Le plus fort : préemption, puis sous-priorité, puis plus petit numéro d’IRQ. Personne : POP.'],
['Il reste un handler interrompu dans la pile et une IRQ en attente ?','Compare : si l’IRQ a une préemption plus petite, TC. Sinon POP vers l’interrompu.']],[60,40],'n')
+note('piege','Un PUSH n’est jamais coupé. Un POP et un TC, oui. « Les phases PUSH et POP ne sont jamais interrompues » est donc <b>faux</b>.'),
si='le sujet donne des flèches sur un axe en cycles et demande qui s’exécute quand.',idx=['PUSH','POP','TC, tail chaining','tail chaining','préemption','late arrival','évènement perdu','imbrication'])

page('prio','A','Priorités et pending bit',h('Classer les sources')+ol('Lis <b>PreemptionPriority</b> : la plus petite gagne, et elle seule permet d’interrompre.','Égalité : lis <b>SubPriority</b>. Elle choisit qui passe d’abord parmi ceux qui <b>attendent</b>.','Encore égalité : le plus petit numéro d’IRQ. SysTick est une exception du cœur (IRQ −1), donc avant toutes les IRQ.')
+note('piege','Si le code ne redonne pas une ligne (par exemple '+c('SubPriority')+') entre deux '+c('NVIC_Init')+', la structure garde l’<b>ancienne valeur</b>. C’est le piège du sujet 2022 : EXTI4 reprend 3 / 3 de EXTI2.')
+note('rep','« SysTick a la préemption la plus petite (0), donc il est le plus prioritaire et peut interrompre les autres. USART1, EXTI2 et EXTI4 ont la même préemption (3) : aucun n’interrompt l’autre. La sous-priorité place USART1 (1) avant EXTI2 et EXTI4 (3). Ces deux-là sont à égalité : le plus petit numéro d’IRQ passe d’abord, EXTI2 (8) avant EXTI4 (10). »')
+h('Quand le pending bit retombe-t-il ?')+tb([['Ce que tu vois dans le handler','Le bit retombe','Conséquence'],
[c('ClearPendingBit')+' en <b>première</b> ligne','au 1er cycle','Un évènement pendant le reste du handler compte : une autre exécution suivra.'],
[c('ClearPendingBit')+' en <b>dernière</b> ligne','au dernier cycle','Tout évènement pendant le handler est perdu.'],
['Aucune ligne qui efface','jamais','Le handler recommence sans fin.'],
['SysTick','tout seul, au début','Ne l’efface pas.'],
[c('x = USARTx->DR;')+' (réception)','au cycle de cette ligne','Lire DR efface RXNE. Réponse à 2022 Q1-a : <b>oui, il est remis à 0</b>.'],
[c('USARTx->DR = x;')+' (émission)','au cycle de cette ligne','Écrire DR efface TXE.'],
['DMA : '+c('ClearPendingBit(HT | TC)'),'au cycle de cette ligne','Efface les deux d’un coup.']],[36,22,42],'n')
+fc(chrono([('EXTI0',1,0,20,1,[0,20])],90,w=720)[0],'<b>Effacé au 1er cycle :</b> la flèche à 20 arrive pendant le handler, son bit est déjà retombé, donc une 2<sup>e</sup> exécution suit.')
+fc(chrono([('EXTI0',1,0,20,20,[0,20])],90,w=720)[0],'<b>Effacé au dernier cycle :</b> la même flèche est perdue.')
+h('Combien d’exécutions ?')+p('Un handler <b>interrompu puis repris</b> compte pour <b>une</b> exécution, en deux morceaux. Écris les deux : « 46 → 50, puis 82 → 90 ».')
+note('ecart','Deux modèles existent. Les diapos du NVIC disent que le bit ISPR retombe quand le handler démarre. Les exercices le gardent à 1 jusqu’à '+c('ClearPendingBit')+' (c’est le flag du périphérique). <b>Dans un chronogramme, suis les exercices.</b>'),
si='il faut classer les sources, ou savoir si un évènement est perdu.',idx=['priorité','sous-priorité','pending bit','ClearPendingBit','RXNE','TXE'])

def blank():
    H=150;o=''.join(f'<path d="M{80+i*6.3:.1f} 4V{H}" stroke="{"#9a917e" if i%5==0 else "#e0d9c9"}" stroke-width="{.9 if i%5==0 else .5}"/>' for i in range(101))
    o+=''.join(T(80+i*31.5,H+10,i*10,8,f='m') for i in range(21))
    for k in range(4):o+=f'<path d="M4 {30+k*26}H712" stroke="{INK}" stroke-width=".9"/>'
    o+=f'<rect x="80" y="{H-28}" width="630" height="24" fill="none" stroke="{INK}"/>'+T(4,H-12,'CPU',11,'start',w=700)
    return svg(720,H+14,o)
page('methode','A','Méthode et grille à remplir',ol('<b>Tableau des sources.</b> Pour chacune : préemption, sous-priorité, numéro, durée totale du handler, cycle où le bit retombe.',
'<b>Flèches.</b> Recopie les instants. SysTick : calcule T, 2T, 3T… à partir de l’instant de '+c('SysTick_Config')+'.',
'<b>Avance phase par phase.</b> Écris le nombre de fin sous chaque case : 0 → 12 → 24 → 30…',
'<b>À chaque flèche</b>, arrête-toi et relis le tableau {{regles}}.',
'<b>Handler coupé</b> : écris tout de suite à côté « reste 8 ».',
'<b>Tableau de réponse</b> : nombre d’exécutions, puis début et fin de chaque morceau.')
+h('Le tableau à préparer au brouillon')+tb([['Source','Préemption','Sous-prio.','N° IRQ','Durée','Bit effacé au cycle','Instants']]+[['&nbsp;']*7]*4,[18,13,12,11,11,17,18])
+h('Grille 1 (un petit carreau = 2 cycles)')+blank()+h('Grille 2')+blank()
+h('Le tableau à rendre')+tb([['Handler','Nombre','1<sup>re</sup> exécution','2<sup>e</sup> exécution','3<sup>e</sup> exécution'],['USART1','2','12 → 24','46 → 50 et 82 → 90',''],['&nbsp;','','','','']],[18,12,22,28,20])
+note('astuce','Contrôle : pour chaque handler, la somme de ses morceaux doit donner sa durée. Ici 4 + 8 = 12.'),
si='tu commences un chronogramme.',idx=['grille vierge','méthode chronogramme'])

I22=[('SysTick',0,1,8,0,[50,100,150,200]),('USART1',3,1,12,1,[10,40,190]),('EXTI2',3,3,8,8,[20,110]),('EXTI4',3,3,12,1,[0])]
s22,r22=chrono(I22,210,end=240)
page('ch22','A','Résolu : janvier 2022, quatre sources',note('sujet','Groupe 2. EXTI2 (IRQ 8) : 3 / 3. EXTI4 (IRQ 10) : mêmes valeurs. USART1 (IRQ 37) : 3 / 1. SysTick : préemption 0, période 50. Handlers : EXTI2 = 7 + effacement 1 ; EXTI4 = effacement 1 + 11 ; SysTick = 8 ; USART1 = lecture de DR 1 + 11. Évènements : EXTI4 à 0, USART1 à 10, 40 et 190, EXTI2 à 20 et 110.')
+tb([['Source','Préempt.','Sous-prio.','Durée','Bit effacé','Rang'],['SysTick','0','–','8','seul','1, interrompt tous les autres'],['USART1','3','1','12','cycle 1 (lecture DR)','2'],['EXTI2','3','3','8','cycle 8','3 (IRQ 8)'],['EXTI4','3','3','12','cycle 1','4 (IRQ 10)']],[18,12,12,10,22,26],'s')
+s22+h('Pas à pas')
+tb([['Cycle','Ce qui se passe','Règle'],
['0 → 12','PUSH pour EXTI4. À 10, USART1 arrive : même préemption, mais meilleure sous-priorité, et rien n’a démarré.','3'],
['12 → 24','USART1. À 20, EXTI2 attend.','6'],
['24 → 38','TC, puis EXTI2 (30 → 38) : il passe avant EXTI4, plus petit numéro.','1'],
['38 → 46','TC vers EXTI4. À 40, USART1 arrive : meilleur rang, le TC repart.','5'],
['46 → 50','USART1, 4 cycles faits. À 50, SysTick : préemption 0, il coupe. <b>Reste 8.</b>','2'],
['50 → 90','PUSH, SysTick 62 → 70, POP, puis USART1 finit : 82 → 90.','2'],
['90 → 140','TC, EXTI4 96 → 100, coupé à 100 par SysTick (112 → 120), fin 132 → 140.','2'],
['140 → 186','TC, EXTI2 146 → 150, coupé à 150 par SysTick (162 → 170), fin 182 → 186.','2'],
['186 → 200','POP vers main, coupé à 190 par USART1. TC, puis USART1 dès 196. À 200, SysTick coupe.','4']],[15,74,11],'n s')
+h('Réponse')+tb([['Handler','Nombre','1<sup>re</sup>','2<sup>e</sup>','3<sup>e</sup>'],['USART1','3','12 → 24','46 → 50 et 82 → 90','196 → 200, suite après 210'],['EXTI2','2','30 → 38','146 → 150 et 182 → 186',''],['EXTI4','1','96 → 100 et 132 → 140','',''],['SysTick','3','62 → 70','112 → 120','162 → 170']],[16,11,25,26,22],'s')
+note('verif','Recalculé par le simulateur du Hub. Pas de corrigé officiel. À 200, SysTick est demandé : son handler démarre à 212, après la fenêtre du sujet.'),
si='plusieurs sources, des sous-priorités, et SysTick au-dessus de tout le monde.',idx=['examen 2022'])

I19=[('EXTI1',1,0,18,17,[10,20]),('EXTI0',2,0,14,1,[0,20,30,70,80]),('DMA',3,0,12,12,[60,90])]
s19,r19=chrono(I19,140)
page('ch19','A','Résolu : 2019, boutons et DMA',note('sujet','EXTI1 > EXTI0 > DMA. EXTI1 : code 16, effacement 1, puis '+c('*REG1 |= 0x01')+' 1 (18 cycles). EXTI0 : effacement 1, code 13 (14 cycles). DMA : code 11, effacement HT et TC 1 (12 cycles). Une donnée DMA = 6 cycles, 10 données. EXTI1 à 10 et 20. EXTI0 à 0, 20, 30, 70 et 80.')
+s19+h('Les instants du DMA (questions 2 et 3)')+ul('Le transfert démarre quand EN passe à 1 : dernière ligne de EXTI1, donc à <b>30</b>.','<b>HT</b> (moitié, 5 données) : 30 + 5 × 6 = <b>60</b>. <b>TC</b> (10 données) : 30 + 10 × 6 = <b>90</b>.','À 90, le bit du DMA est déjà à 1, car le handler lancé par HT n’est pas fini. Sa dernière ligne efface HT et TC ensemble : pas de 2<sup>e</sup> exécution.')
+h('Réponse')+tb([['Handler','Nombre','1<sup>re</sup>','2<sup>e</sup>'],['EXTI1','1','12 → 30',''],['EXTI0','2','36 → 50','82 → 96'],['DMA','1','66 → 70 et 108 → 116','']],[20,14,36,30],'s')
+h('Exercice 06 : un handler qui n’efface pas son bit')
+p('Int2 > Int1 > Int0, 20 cycles chacun. Int0 et Int2 effacent au dernier cycle. <b>Int1 n’efface jamais.</b>')
+chrono([('Int2',1,0,20,20,[20,30,40,90]),('Int1',2,0,20,-1,[85]),('Int0',3,0,20,20,[0,50,60])],180)[0]
+ul('30 et 40 : perdus, le bit de Int2 est à 1 depuis 20. 50 et 60 : perdus aussi, Int0 n’a pas encore effacé le sien.','85 coupe le POP. 90 coupe le TC. Int2 passe à 96.','Int1 recommence sans fin : 122 → 142, 148 → 168, 174…')
+note('ecart','Le tableau corrigé écrit 150 → 170 pour la 2<sup>e</sup> exécution de Int1. Avec TC = 6 : 142 + 6 = <b>148</b>.'),
si='un DMA est lancé depuis un handler, ou un handler n’efface pas son pending bit.',idx=['examen 2019','Exercice 08','Exercice 06','HT','TC, transfer complete'])

s24,_=chrono([('SysTick',0,0,6,0,list(range(20,201,20))),('EXTI0',0,0,9999,9999,[30,60,110,130,160,190])],200)
I10=[('SysTick',0,0,6,0,[200,400,600,800]),('EXTI0',1,0,405,405,[300])]
page('ch24','A','Résolu : janvier 2024, SysTick et EXTI0',note('sujet','HCLK = 20 MHz. '+c('SysTick_Config(getHCLKfreq() / 1000000)')+' à l’instant 0. EXTI0 (PA0, front montant) et SysTick ont la même priorité 0 / 0. SysTick : '+c('Ticks++')+', 6 cycles. EXTI0 : '+c('BSRR = 1<<5')+' (2), '+c('myfunc(2)')+', '+c('BSRR = 1<<21')+' (2), effacement (1). '+c('myfunc(n) { Ticks = 0; while (Ticks < n); }'))
+tb([['Question','Réponse'],
['1. Période de SysTick','20 000 000 / 1 000 000 = <b>20 cycles</b>, soit 20 / 20 000 000 = <b>1 µs</b>.'],
['2. Rôle de myfunc','Attendre <b>n ticks</b> de SysTick, donc environ n µs, en restant bloqué dans une boucle.'],
['3. Fonctionnement voulu','À chaque front montant de PA0, mettre PB5 à 1 pendant 2 µs, puis à 0.'],
['4. Instants','SysTick : 20, 40, 60, … 200. EXTI0, fronts montants : <b>30, 60, 110, 130, 160, 190</b>. L’instant 0 n’est pas un front : PA0 est déjà à 1.']],[26,74],'n')
+h('5. Le chronogramme')+s24
+ul('À 20 : PUSH, puis SysTick 32 → 38. EXTI0, arrivé à 30, attend : TC.','À 40, SysTick arrive pendant ce TC. À égalité, il passe d’abord : TC 40 → 46, SysTick 46 → 52, TC, puis EXTI0 à <b>58</b>.','EXTI0 attend que Ticks avance. Mais SysTick a la <b>même préemption</b>, donc il ne peut pas l’interrompre. Ticks reste à 0 : <b>boucle infinie</b>, PB5 reste à 1.')
+note('rep','« Non. SysTick et EXTI0 ont la même préemption, donc SysTick ne peut pas interrompre EXTI0. Ticks n’est plus incrémenté et '+c('while (Ticks < 2)')+' ne finit jamais. Correction : donner à SysTick une préemption plus petite que EXTI0 (0 et 1, avec un groupe qui a au moins 1 bit de préemption). Mieux : ne pas attendre dans le handler. EXTI0 allume et note le départ, SysTick compte et éteint. »')
+two(code('''volatile uint32_t reste = 0;
void EXTI0_IRQHandler(void) {
  EXTI->PR = 1u << 0;
  GPIOB->BSRR = 1u << 5;
  reste = 2;             // 2 ticks
}''',['2','5'],'La version sans attente : plus de blocage'),code('''void SysTick_Handler(void) {
  if (reste != 0 && --reste == 0)
    GPIOB->BRR = 1u << 5;
}''',['5'],'&nbsp;')+p('L’impulsion dure entre 1 et 2 périodes, car l’appui tombe entre deux ticks.'))
+note('astuce','À 20 MHz, un SysTick toutes les 20 cycles occupe déjà tout le processeur : TC 6 + handler 6, et le POP de 12 n’a jamais le temps de finir. Changer la priorité ne suffit donc pas ici : il faudrait aussi une période plus longue, par exemple 10 µs. Une phrase de plus qui montre que tu as compris.')
+note('ecart','Si tu ne laisses pas SysTick couper le TC à 40, EXTI0 démarre à 44 au lieu de 58. La conclusion est la même. Le sujet <b>2026</b> reprend ce signal PA0 et la même période, avec la priorité 0 / 1 pour les deux. Ses handlers sont dans une annexe absente du scan.'),
si='SysTick compte des ticks et un autre handler attend ce compteur.',idx=['examen 2024','examen 2026','blocage dans un handler','boucle infinie','myfunc'])

page('ch05','A','Résolu : exercice 05, l’ordre d’arrivée change tout',p('IRQ1 > IRQ2 > IRQ3 > IRQ4, 20 cycles chacun. IRQ3 à 0, IRQ2 à T, IRQ1 à T + 10, IRQ4 à 80.')
+h('T = 10 : IRQ2 arrive pendant le PUSH')+chrono([('IRQ1',1,0,20,20,[20]),('IRQ2',2,0,20,20,[10]),('IRQ3',3,0,20,20,[0]),('IRQ4',4,0,20,20,[80])],150)[0]
+ul('IRQ2 prend la place de IRQ3 (règle 3). À 20, IRQ1 l’interrompt : 8 faits, 12 à faire.','À 76, IRQ3 attend depuis le début : TC. Fin à <b>140</b>.')
+h('T = 20 : IRQ3 a déjà démarré')+chrono([('IRQ1',1,0,20,20,[30]),('IRQ2',2,0,20,20,[20]),('IRQ3',3,0,20,20,[0]),('IRQ4',4,0,20,20,[80])],150)[0]
+ul('À 20, IRQ2 interrompt IRQ3 : PUSH. À 30, IRQ1 arrive pendant ce PUSH et passe d’abord.','À 80, IRQ4 arrive pendant le POP vers IRQ3. Elle est <b>moins</b> forte que IRQ3 : le POP continue.')
+note('ecart','Pour T = 10, une diapo dessine le POP de 52 à 60. Un POP fait 12 : la fin est à 140 et non 136.')
+h('Mélanger SysTick et un EXTI long')+p('SysTick préemption 0, 8 cycles, période 50. EXTI0 préemption 1, 30 cycles, bit effacé à la fin. Évènements à 10, 60 et 95.')
+chrono([('SysTick',0,0,8,0,[50,100,150]),('EXTI0',1,0,30,30,[10,60,95])],180)[0]
+tb([['Handler','Exécutions','Perdus'],['SysTick','3 : 62 → 70, 106 → 114, 156 → 164','aucun'],['EXTI0','2 : 22 → 50 et 82 → 84, puis 120 → 150','60 : le bit est encore à 1 jusqu’à 84']],[18,52,30],'s')
+p('À 95, EXTI0 coupe le POP. À 100, SysTick coupe le TC : il passe à 106, puis EXTI0 à 120.')
+note('astuce','Refais ces trois dessins sur une feuille, puis compare. Si tes nombres sont les mêmes, tu sais faire l’exercice 2 du sujet.'),
si='tu veux un exemple avec préemption, ou t’entraîner avant le jour J.',idx=['Exercice 05'])
