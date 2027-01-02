from core import *
def dmab():
    o=box(4,34,104,52,'USART1','DR','#CFE0E6')+box(250,16,190,88,'Canal DMA','CPAR : d’où\nCMAR : vers où\nCNDTR : combien\nCCR : comment','#D5E6D3')
    o+=''.join(f'<rect x="{560+i*24}" y="46" width="24" height="28" fill="#F4E2B8" stroke="{INK}"/>' for i in range(6))+T(632,94,'tableau en mémoire',10.5)
    o+=arrow(110,60,248,60)+T(178,52,'1 donnée prête',10)+arrow(442,60,558,60)+T(498,52,'copie',10)+T(345,120,'Le processeur configure, puis fait autre chose. HT et TC le préviennent.',10.5)
    return svg(720,126,o)
def ccr():
    N=[('14','MEM2MEM',1),('13-12','PL',2),('11-10','MSIZE',2),('9-8','PSIZE',2),('7','MINC',1),('6','PINC',1),('5','CIRC',1),('4','DIR',1),('3','TEIE',1),('2','HTIE',1),('1','TCIE',1),('0','EN',1)]
    u=720/15.2;x=2;o='';col=['#E4D8EE','#E5E1D6','#F4E2B8','#F4E2B8','#CFE0E6','#CFE0E6','#D5E6D3','#F3D3CC','#E5E1D6','#E5E1D6','#E5E1D6','#F3D3CC']
    for (b,n,k),f in zip(N,col):
        o+=f'<rect x="{x:.1f}" y="16" width="{k*u:.1f}" height="28" fill="{f}" stroke="{INK}"/>'+T(x+k*u/2,11,b,9.5,f='m')+T(x+k*u/2,34,n,9 if k==1 and len(n)>5 else 10.5,w=600);x+=k*u
    for i,a in enumerate([3,7,11]):o+=f'<path d="M{2+a*u:.1f} 46v8" stroke="{RED}" stroke-width="2"/>'
    for i,(a,b_) in enumerate([(0,3),(3,7),(7,11),(11,15)]):o+=T(2+(a+b_)/2*u,60,f'chiffre hexa {4-i}',9.5,c=RED)
    return svg(720,66,o)
page('ccr','C','DMA : les 4 registres et CCR bit par bit',p('<b>Direct Memory Access</b> : un circuit qui copie des données à la place du processeur.')+dmab()+ccr()
+tb([['Bits','Nom','Valeur 0','Valeur 1'],['14','MEM2MEM','un périphérique demande','mémoire → mémoire, part dès EN'],['13-12','PL','00 faible · 01 moyenne','10 haute · 11 très haute'],['11-10','MSIZE','00 = 8 bits · 01 = 16 bits','10 = 32 bits : taille côté <b>CMAR</b>'],['9-8','PSIZE','00 = 8 bits · 01 = 16 bits','10 = 32 bits : taille côté <b>CPAR</b>'],['7 · 6','MINC · PINC','adresse fixe (registre DR)','adresse qui avance (tableau)'],['5','CIRC','N données puis arrêt','recommence sans fin'],['4','DIR','<b>CPAR → CMAR</b> (réception)','<b>CMAR → CPAR</b> (émission)'],['3 · 2 · 1','TE · HT · TC','pas d’interruption','interruption : erreur · moitié · fin'],['0','EN','prêt mais arrêté','démarre : à écrire en dernier']],[11,17,35,37],'s n')
+two(h('Retrouver un registre')+p('<span class="big">base + 0x08 + (x − 1) × 0x14 + reg</span>')+tb([['Canal','1','2','3','4','5','6','7'],['+','08','1C','30','44','58','6C','80']],None,'s k m')+p('CPAR du canal 5 de DMA2 : 0x40020400 + 0x58 + 0x08 = <b>0x40020460</b>.')+p('<b>À l’envers</b>, pour 0x4002040C : base 0x40020400 (DMA2), reste 0x0C = 0x08 + 0x04. Canal 1, CNDTR.'),
h('Quel canal ? (DMA1)')+tb([['Canal','Demandes'],['1','ADC1, TIM2_CH3, TIM4_CH1'],['2','SPI1_RX, USART3_TX, TIM1_CH1'],['3','SPI1_TX, USART3_RX, TIM1_CH2'],['4','<b>USART1_TX</b>, SPI2_RX, I2C2_TX'],['5','<b>USART1_RX</b>, SPI2_TX, I2C2_RX'],['6','<b>USART2_RX</b>, I2C1_TX'],['7','<b>USART2_TX</b>, I2C1_RX']],[16,84],'s n'))
+h('Valeurs de CCR toutes faites (8 bits, priorité faible)')
+tb([['Situation','Bits à 1','CCR'],['Réception → tableau, une fois, TC','MINC, TCIE, EN','0x0083'],['Réception → tableau, circulaire, HT et TC','MINC, CIRC, HTIE, TCIE, EN','<b>0x00A7</b>'],['Tableau → émission, une fois, TC','MINC, DIR, TCIE, EN','0x0093'],['Mémoire → mémoire, 8 bits, TC','MEM2MEM, MINC, PINC, TCIE, EN','0x40C3'],['Mémoire → mémoire, 32 bits, TC','+ MSIZE 10, PSIZE 10','0x4AC3'],['ADC1 (16 bits) → tableau, circulaire, HT et TC','MSIZE 01, PSIZE 01, MINC, CIRC, HTIE, TCIE, EN','0x05A7']],[42,42,16],'s n')
+note('att','Sans son horloge, le DMA ignore tout : '+c('RCC->AHBENR |= 1u << 0;')+' pour DMA1, '+c('1u << 1')+' pour DMA2. Toutes les adresses et les flags : {{adma}}.')
+note('piege','CNDTR compte des <b>données</b>, pas des octets. Et à niveau PL égal, le canal de plus petit numéro passe d’abord.'),
si='le sujet montre des adresses 0x4002…, ou demande CPAR, CMAR, CNDTR, CCR.',idx=['CCR','CPAR','CMAR','CNDTR','MEM2MEM','MINC, PINC','MSIZE, PSIZE','DIR','CIRC','canaux DMA','DMA, adresses'])

def cells(L,y,lab,f,w=36,x0=86,sub=None,hot=()):
    o=T(2,y+18,lab,10.5,'start',w=600)
    for i,t in enumerate(L):
        o+=f'<rect x="{x0+i*w}" y="{y}" width="{w}" height="26" fill="{f if i in hot or not hot else "#fff"}" stroke="{INK}" stroke-width=".9"/>'+T(x0+i*w+w/2,y+17,t,10.5,f='m',w=600)
    return o
def sz():
    A='A B C D E F G H I J K L M N O P'.split()
    hot=[i for i in range(16) if i%4<2]
    o=cells(A,4,'msg1, lue',FILL[1],hot=hot)+cells('A B E F I J M N'.split()+['15','14','00','04','17','16','19','18'],74,'msg2, écrite',FILL[2],hot=range(8))
    for k in range(4):o+=arrow(86+k*144+36,31,86+k*72+36,72)+f'<path d="M{86+k*144} 1V34" stroke="{RED}" stroke-width="2"/>'
    return svg(720,106,o)
page('dma24','C','Résolu : retrouver la configuration (2024)',note('sujet',c('CPAR = msg1')+' (16 octets « ABCDEFGHIJKLMNOP »), '+c('CMAR = msg2')+' (8 mots de 16 bits : 0x1011, 255, 0x1213, 256, 0x1415, 1024, 0x1617, 0x1819), '+c('CNDTR = Size')+', '+c('CCR = Conf')+', puis '+c('CCR |= 1')+'. Donner Conf, Size et les adresses finales dans 2 cas. Bits sans effet à 0.')
+h('La méthode')+ol('<b>Qui a changé ?</b> C’est la destination. CMAR : DIR = 0. CPAR : DIR = 1.','<b>Deux tableaux</b> : MEM2MEM = 1, MINC = PINC = 1.','<b>Écris les octets un par un</b>, petit bout d’abord (<i>little endian</i>) : 0x1011 est rangé 11 puis 10.','<b>Le pas dans la source</b> donne sa taille. <b>Le pas dans la destination</b> donne la sienne. On ne copie que la plus petite des deux.','<b>Size</b> = nombre de paquets copiés. Adresse finale = départ + Size × taille du côté.')
+h('Cas 1 : msg2 commence par A B E F I J M N')+sz()
+p('On lit 2 octets, on en saute 2 : lecture tous les 4 octets, <b>PSIZE = 32 bits</b>. On écrit à la suite, 2 par 2 : <b>MSIZE = 16 bits</b>. msg2 a changé : <b>DIR = 0</b>.')
+p('MEM2MEM 1 · PL 00 · MSIZE 01 · PSIZE 10 · MINC 1 · PINC 1 · CIRC 0 · DIR 0 · 000 · EN 0 → 0100 0110 1100 0000 = <b>0x46C0</b>')
+p('<b>Size = 4</b> (16 octets lus par 4). À la fin : <b>CPAR = msg1 + 16</b>, <b>CMAR = msg2 + 8</b>.')
+note('ecart','Le sujet écrit « ABEFIJM<b>NOP</b> », soit 10 octets changés. Or 4 lectures épuisent msg1, et une 5<sup>e</sup> lirait après sa fin. « O P » ne peut pas sortir de ce transfert. Écris Size = 4 et dis pourquoi. Si on compte les 5 cases écrites du sujet, Size = 5.')
+h('Cas 2 : msg1 devient 11 10 C D FF 00 G H 13 12 K L 00 01 O P')
+p('msg1 a changé, msg2 est la source : <b>DIR = 1</b>. On lit msg2 à la suite, 2 par 2 : MSIZE = 16. On écrit tous les 4 octets : PSIZE = 32.')
+p('Mêmes bits que le cas 1, plus DIR : 0100 0110 1101 0000 = <b>0x46D0</b>. <b>Size = 4</b>. À la fin : CPAR = msg1 + 16, CMAR = msg2 + 8.')
+tb([['Mot de msg2','Octets rangés','Dans msg1'],['0x1011','11 10','cases 0 et 1'],['255 = 0x00FF','FF 00','cases 4 et 5'],['0x1213','13 12','cases 8 et 9'],['256 = 0x0100','00 01','cases 12 et 13']],[30,30,40],'s')
+note('ecart','Dans le sujet, C et D restent intacts : suis ce modèle. Le manuel ST dit autre chose : une écriture de 32 bits avec une donnée de 16 bits complète par des zéros. Et sur F1, CPAR et CMAR relus gardent leur valeur de départ. Le cours dit qu’ils avancent : réponds comme le cours.'),
si='on te donne deux tableaux avant et après, et il faut trouver Conf et Size.',idx=['examen 2024','Conf, Size','little endian','adresses finales DMA'])

page('dma19','C','Résolu : décoder une configuration (2019)',note('sujet',c('REG1 = 0x40020408')+', '+c('REG2 = 0x4002040C')+', '+c('REG3 = 0x40020410')+', '+c('REG4 = 0x40020414')+'. '+c('*REG3 = First_Buffer; *REG4 = Second_Buffer; *REG2 = 0x0A; *REG1 = 0x46C6;')+' Plus tard, dans EXTI1 : '+c('*REG1 |= 0x01;'))
+h('Question 1 : le rôle du code')+tb([['Registre','Calcul','C’est','Valeur'],['REG1','0x40020400 + 0x08 + 0x00','CCR, canal 1 de DMA2','0x46C6'],['REG2','… + 0x04','CNDTR','10 données'],['REG3','… + 0x08','CPAR','First_Buffer'],['REG4','… + 0x0C','CMAR','Second_Buffer']],[14,36,28,22],'s')
+p('<span class="big">0x46C6 = 0100 0110 1100 0110</span>')
+tb([['Bits','Valeur','Sens'],['MEM2MEM','1','mémoire → mémoire'],['PL','00','priorité faible'],['MSIZE','01','écrit 16 bits'],['PSIZE','10','lit 32 bits'],['MINC · PINC','1 · 1','les deux adresses avancent'],['CIRC · DIR','0 · 0','une fois, CPAR → CMAR, donc First → Second'],['TE · HT · TC','0 · 1 · 1','interruptions à la moitié et à la fin'],['EN','<b>0</b>','configuré, <b>pas démarré</b>']],[20,16,64],'s n')
+note('rep','« Le code configure le canal 1 de DMA2 pour copier 10 données de First_Buffer vers Second_Buffer, en lisant des mots de 32 bits et en écrivant des demi-mots de 16 bits, avec les interruptions HT et TC. Le transfert ne démarre pas : EN = 0. Il démarre à la dernière ligne de EXTI1. »')
+h('Question 5 : le contenu final')+p('À chaque transfert, seuls les 16 bits de <b>poids faible</b> passent. 0x01020304 donne 0304. Deux morceaux remplissent une case de 32 bits, le premier en bas.')
+tb([['Second_Buffer','[0]','[1]','[2]','[3]','[4]','[5] à [9]'],['valeur','0x07080304','0x0F100B0C','0x17181314','0x1F201B1C','0x27282324','0']],[16,15,15,15,15,15,9],'s k m')
+h('Tableau des tailles')+p('Source en mémoire : A B C D E F G H… (un octet par lettre)')
+tb([['PSIZE → MSIZE','Lu','Écrit','La destination contient'],['8 → 8','A','A','A B C D'],['16 → 8','A B','A','A C E G'],['32 → 8','A B C D','A','A E I M'],['32 → 16','A B C D','A B','A B E F I J M N'],['8 → 16','A','A 0','A 0 B 0 C 0'],['8 → 32','A','A 0 0 0','A 0 0 0 B 0 0 0'],['16 → 32','A B','A B 0 0','A B 0 0 C D 0 0']],[20,20,20,40],'s n')
+note('verif','Le calcul de Q5 est fait par programme. Le corrigé officiel ne traite pas cette question.')
+note('piege','CNDTR = 10 compte 10 <b>lectures</b> de 32 bits. L’écriture avance de 2 octets à chaque fois : 20 octets au total, donc 5 cases de 32 bits.'),
si='on te donne des adresses et des valeurs hexadécimales, et il faut dire ce que fait le code.',idx=['examen 2019','0x46C6','tailles différentes DMA','Exercice 08'])

def dbl():
    o='';y=8
    def row(y,lab,segs):
        s=T(2,y+17,lab,10.5,'start',w=600);x=96
        for w,t,f in segs:
            s+=f'<rect x="{x}" y="{y}" width="{w}" height="25" fill="{f}" stroke="{INK}"/>'+T(x+w/2,y+17,t,10);x+=w
        return s
    a,b=FILL[1],FILL[3]
    o+=row(8,'DMA remplit',[(150,'moitié 1',a),(150,'moitié 2',b),(150,'moitié 1',a),(150,'moitié 2',b)])
    o+=row(56,'CPU traite',[(150,'rien','#fff'),(90,'moitié 1',a),(60,'libre','#fff'),(90,'moitié 2',b),(60,'libre','#fff'),(90,'moitié 1',a),(60,'libre','#fff')])
    for i,t in enumerate(['HT','TC','HT']):o+=arrow(246+i*150,35,246+i*150,55,RED)+T(252+i*150,49,t,11,'start',RED,700)
    return svg(720,88,o)
page('htc','C','Données en continu : HT, TC et moyenne (Ex. 09)',p('<b>Le problème :</b> les données arrivent sans pause. Si tu attends TC, les suivantes écrasent celles que tu traites. <b>La solution :</b> un tableau de <b>2 × N</b>, en circulaire. À HT, traite la première moitié ; à TC, la seconde. Seule condition : traiter plus vite qu’on ne reçoit.')+dbl()

+note('sujet','USART1 reçoit des octets sans arrêt. Tous les 10 octets : moyenne M. Si M > S, LED PA5 allumée, sinon éteinte. Le bouton PB3 fait alterner S entre val1 et val2. DMA et interruptions seulement.')
+tb([['Question','Réponse'],['1. Taille','<b>20</b> = 2 × 10 : pendant que le DMA remplit une moitié, le processeur traite l’autre. Personne n’attend.'],['2. Interruptions','PB3, front montant : <b>EXTI3_IRQHandler</b>. HT et TC du DMA : <b>DMA1_Channel5_IRQHandler</b>.'],['3. Registres','USART1_RX : DMA1, canal 5. CPAR = 0x40013804 (DR), CMAR = Data_received, CNDTR = 20, CCR = <b>0x00A7</b>.']],[18,82],'n')
+code('moy.c',['10','20','5','3','18','17','EXTI3_IRQHandler','DMA1_Channel5_IRQHandler','val1','val2'],'4. Le code',cls='s')
+two(p('<b>Avec le firmware</b> : '+c('DMA_GetITStatus(DMA1_IT_HT5)')+' et '+c('DMA_ClearITPendingBit(DMA1_IT_HT5)')+', puis pareil avec TC5.')+p('<b>Mémoire à mémoire, HAL</b> : '+c('HAL_DMA_RegisterCallback')+', puis '+c('HAL_DMA_Start_IT(&hdma, src, dst, n)')+'.'),h('Avec la HAL')+code('''HAL_UART_Receive_DMA(&huart1, buf, 20);

void HAL_UART_RxHalfCpltCallback(
  UART_HandleTypeDef *h) { traiter(&buf[0]); }
void HAL_UART_RxCpltCallback(
  UART_HandleTypeDef *h) { traiter(&buf[10]); }''',['20','10'],cls='s'))
+note('ecart','Le corrigé écrit CCR = 0x00A0 (sans interruptions ni EN), oublie CNDTR et l’effacement du flag EXTI3, et compte de 1 à 10 au lieu de 0 à 9.')
+note('piege','Sur STM32F4, DMA1 ne sait pas faire mémoire → mémoire : il faut DMA2.'),
si='des données arrivent sans arrêt et il faut les traiter par paquets.',idx=['HT','TC, transfer complete','double buffer','taille optimale','Exercice 09','moyenne','HAL_UART_Receive_DMA','HAL_DMA_Start_IT','stream'])
