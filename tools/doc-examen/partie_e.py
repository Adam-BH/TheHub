from core import *
import math
def node(x,y,t,s,f='#fff',r=34):
    L=s.split('\n');o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="1.4"/>'+T(x,y-3 if s else y+4,t,12,w=700)
    for i,l in enumerate(L if s else []):o+=T(x,y+10+i*11,l,9.5)
    return o
def arc(a,b,t,k=0,r=34,dx=0,dy=0):
    x1,y1=a;x2,y2=b;d=math.hypot(x2-x1,y2-y1);ux,uy=(x2-x1)/d,(y2-y1)/d;nx,ny=-uy,ux
    mx,my=(x1+x2)/2+nx*k,(y1+y2)/2+ny*k
    a1=math.atan2(my-y1,mx-x1);a2=math.atan2(my-y2,mx-x2)
    sx,sy=x1+r*math.cos(a1),y1+r*math.sin(a1);ex,ey=x2+r*math.cos(a2),y2+r*math.sin(a2)
    g=math.atan2(ey-my,ex-mx);P=' '.join(f'{ex-8*math.cos(g+q):.1f},{ey-8*math.sin(g+q):.1f}' for q in(.4,-.4))
    return f'<path d="M{sx:.1f} {sy:.1f}Q{mx:.1f} {my:.1f} {ex-5*math.cos(g):.1f} {ey-5*math.sin(g):.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/><polygon points="{ex:.1f},{ey:.1f} {P}" fill="{INK}"/>'+T((sx+2*mx+ex)/4+dx,(sy+2*my+ey)/4+dy+4,t,10.5,w=600,c=RED)
def loop(x,y,t,r=34,side=-1):
    return f'<path d="M{x-14} {y+side*(r-3)}C{x-34} {y+side*(r+38)} {x+34} {y+side*(r+38)} {x+14} {y+side*(r+2)}" fill="none" stroke="{INK}" stroke-width="1.4"/><polygon points="{x+14},{y+side*(r-3)} {x+13},{y+side*(r+7)} {x+22},{y+side*(r+3)}" fill="{INK}"/>'+T(x,y+side*(r+31)+(10 if side>0 else 0),t,10.5,w=600,c=RED)
def dess():
    A,B,C,D=(90,80),(290,80),(490,80),(660,80)
    return svg(720,168,node(*A,'StA','OutX',FILL[1])+node(*B,'StB','OutY',FILL[2])+node(*C,'StC','OutZ',FILL[3])+node(*D,'StD','OutW',FILL[4])+loop(90,80,'0, 3')+arc(A,B,'1, 2',-22,dy=-9)+arc(B,A,'1',-22,dy=9)+arc(B,C,'2, 3',0,dy=-9)+arc(B,D,'0',-120,dy=-6)+arc(C,D,'2, 3',-20,dy=-9)+arc(D,C,'toujours',-20,dy=10)+arc(C,A,'0, 1',-120,dy=12))
page('fsm','E','Machine à états : du dessin au C',p('<b>FSM</b>, <i>Finite State Machine</i> : on est toujours dans <b>un seul</b> état. Chaque état a une sortie. Une entrée fait passer à un autre état.')+dess()
+h('1. Le dessin devient un tableau')+tb([['État','N°','Sortie','Entrée 0','Entrée 1','Entrée 2','Entrée 3','Attente'],['StA','0','OutX','StA','StB','StB','StA','T0'],['StB','1','OutY','StD','StA','StC','StC','T1'],['StC','2','OutZ','StA','StA','StD','StD','T2'],['StD','3','OutW','StC','StC','StC','StC','T3']],None,'s k')
+p('Une ligne par état, une colonne par valeur d’entrée. Numérote à partir de 0 : ces nombres seront les <b>indices</b>.')
+two(h('2. Une ligne = une struct')+code('''#define StA 0
#define StB 1
#define StC 2
#define StD 3
typedef struct {
  void    (*Fct)(void);  // facultatif
  uint32_t StateOut;
  uint8_t  next[4];
  uint16_t Wait_msec;    // facultatif
} SystemState;''',['4'],cls='s'),h('3. Le tableau = un array')+code('''const SystemState FSM[4] = {
 { f0, OutX, {StA, StB, StB, StA}, T0 },
 { f1, OutY, {StD, StA, StC, StC}, T1 },
 { f2, OutZ, {StA, StA, StD, StD}, T2 },
 { f3, OutW, {StC, StC, StC, StC}, T3 }
};''',cls='s')+p('Une fonction s’appelle avec ses parenthèses : '+c('FSM[s].Fct();')+'. Les diapos écrivent '+c('.FctPtr;')+', qui n’appelle rien.'))
+h('4. Le moteur, toujours le même')
+code('''uint8_t s = StA;                          // état initial
while (1) {
  sortie(FSM[s].StateOut);                // 1. appliquer la sortie
  HAL_Delay(FSM[s].Wait_msec);            // 2. attendre
  uint8_t in = convertir(lire_capteurs()); // 3. entrée ramenée à 0, 1, 2, 3
  s = FSM[s].next[in];                    // 4. état suivant
}''',['StA'])
+h('Trouver les états d’un énoncé')+ol('Liste les <b>sorties</b> possibles, puis garde les combinaisons permises : chacune est un état.','Une durée différente ou une suite différente, c’est un <b>autre</b> état, même avec la même sortie.','Pour chaque état, réponds pour <b>toutes</b> les entrées. Case vide = erreur.','Entrée sur 2 bits : 4 colonnes. Sur 3 bits : 8 colonnes.')
+h('Exercice éclair')+p('On part de StB. Entrées : 0, 2, 1. Où est-on ? StB –0→ StD, StD –2→ StC, StC –1→ <b>StA</b>.')
+note('astuce','Nouveau comportement demandé à la dernière question ? Change une ligne du <b>tableau</b>, pas le moteur. Dis-le dans ta réponse.'),
si='le sujet décrit des états, des transitions, ou un contrôleur.',idx=['FSM','machine à états','tableau de transitions','pointeur de fonction'])

def feu():
    A,B,C,D=(120,62),(330,62),(540,62),(330,160)
    return svg(720,206,node(*A,'GoW','W vert, S rouge\n30 s','#D5E6D3',42)+node(540,62,'GoS','S vert, W rouge\n30 s','#D5E6D3',42)+node(*B,'SlowW','W jaune\n5 s',FILL[3],42)+node(*D,'SlowS','S jaune\n5 s',FILL[3],42)
     +arc(A,B,'10, 11',0,42,dy=-10)+arc(B,C,'toujours',0,42,dy=-10)+arc(C,D,'01, 11',-14,42,dx=22,dy=10)+arc(D,A,'toujours',-14,42,dx=-28,dy=10)
     +f'<path d="M84 41C30 10 30 120 82 82" fill="none" stroke="{INK}" stroke-width="1.4"/><polygon points="85,80 77,79 81,88" fill="{INK}"/>'+T(26,66,'00, 01',10.5,w=600,c=RED)+f'<path d="M576 41C632 10 632 120 578 82" fill="none" stroke="{INK}" stroke-width="1.4"/><polygon points="575,80 583,79 579,88" fill="{INK}"/>'+T(648,66,'00, 10',10.5,w=600,c=RED))
page('feu','E','Résolu : le feu tricolore, états et tableau',note('sujet','Deux routes, South et West. Capteurs PC9 (South) et PC8 (West). Lumières West : PB7, PB6, PB5. Lumières South : PA5, PA4, PA3. Vert au moins 30 s, jaune 5 s. Pas de voiture : rester vert. Voitures des deux côtés : parcourir les 4 états. Jamais vert ou jaune sur les deux routes.')
+h('1. Les états')+p('9 combinaisons de couleurs. Une route au rouge, une seule : il en reste <b>4</b>.')
+feu()+h('2. Les transitions')+p('Entrée = <b>PC9 PC8</b> : 00 personne, 01 West, 10 South, 11 les deux.')
+tb([['État','West RYG','South RYG','Attente','00','01','10','11'],['GoW','001','100','30 s','GoW','GoW','SlowW','SlowW'],['SlowW','010','100','5 s','GoS','GoS','GoS','GoS'],['GoS','100','001','30 s','<b>GoS</b>','SlowS','<b>GoS</b>','SlowS'],['SlowS','100','010','5 s','GoW','GoW','GoW','GoW']],None,'s k')
+h('3. La version simple : polling')+p('Avec la struct et le tableau FSM de la page suivante.')
+code('''uint8_t s = GoW;
while (1) {
  SetLights(s);                               // 1. lumières
  HAL_Delay(FSM[s].Waitsec * 1000);           // 2. attendre, en ms
  uint8_t in = (GPIOC->IDR >> 8) & 3;         // 3. PC9 PC8 ramenés en bits 1 et 0
  s = FSM[s].next[in];                        // 4. état suivant
}''',['GPIOC','8','3','GoW'])
+p('<b>Défaut :</b> le processeur attend 30 s à pleine puissance, et rien d’autre ne peut tourner.')
+h('4. Les trois versions par interruptions')
+tb([['Version','SysTick','EXTI','main','Problème'],['Tout dans les handlers','compte, change d’état, écrit les lumières','lit les capteurs','dort','handlers longs'],['Top half, bottom half',c('TimeCnt++')+' seulement','lit les capteurs','teste, change d’état, écrit','data race sur TimeCnt'],['Finale',c('TimeCnt++')+' seulement','lit les capteurs','section critique courte + snapshot','aucun des trois']],[20,24,16,24,16],'s')
+note('ecart','Le tableau et le code des diapos envoient GoS vers GoW pour 00 et 10. Le dessin et la règle disent de <b>rester</b> GoS. Les diapos échangent aussi les ports entre le dessin et le code : suis le dessin du sujet.')
+note('astuce','Un ascenseur, un portail ou un distributeur suivent les mêmes 4 parties. Commence toujours par la liste des sorties permises.'),
si='un contrôleur avec capteurs, durées et lumières : feu, ascenseur, portail, distributeur.',idx=['feu tricolore','machine à états'])
page('feu2','E','Résolu : le feu tricolore, le code complet',code('feu.c',['7','8','9','5','3','EXTI9_5_IRQHandler','30','1000u'],'Version finale du cours : SysTick compte, EXTI lit, main décide puis dort')
+h('Lire le code')+ul('<b>SetLights</b> efface 3 bits, puis écrit les 3 bits de la couleur, sans toucher aux autres pins.','<b>EXTI9_5</b> : PC8 et PC9, sur les deux fronts, car on veut savoir quand une voiture arrive <b>et</b> quand elle part.','<b>snapshot</b> : la décision est prise une fois, dans la section critique. Dehors, TimeCnt peut déjà avoir changé.','<b>__WFI()</b> : le processeur dort. SysTick le réveille chaque ms, et la boucle refait le test.')
+note('ecart','PC8 et PC9 sont sur <b>EXTI9_5</b>. Les diapos écrivent EXTI15_10. Elles comparent aussi TimeCnt (en ms) à Waitsec sans × 1000 dans les dernières versions.')
+note('verif','Compilé et testé avec des voitures simulées : aucune transition vert → rouge sans jaune, verts de 30 s ou plus, jaunes de 5 s.'),
si='le contrôleur doit utiliser les interruptions et laisser dormir le processeur.',idx=['feu tricolore','snapshot','__WFI','TimeCnt','EXTI9_5'])

page('race','E','Interruptions et main : 5 problèmes, 5 remèdes',p('Passer du polling aux interruptions fait dormir le processeur ('+c('__WFI()')+'), mais apporte ces problèmes, dans cet ordre.')
+tb([['Problème','Ce qui se passe','Remède'],
['1. Handler trop long','Les autres IRQ attendent, des évènements sont perdus, la pile se remplit.','<b>Top half / bottom half</b> : l’urgent dans le handler, le reste dans main.'],
['2. main ne voit pas la variable changer','Le compilateur la garde dans un registre.',c('volatile')+' sur toute variable partagée entre un handler et main.'],
['3. Data race','Le handler passe entre la lecture et l’écriture de main.','<b>Section critique</b> : '+c('__disable_irq(); … __enable_irq();')],
['4. IRQ coupées trop longtemps','On perd des évènements.','Ne protéger que lire, tester, remettre à 0. Le reste après.'],
['5. La valeur change entre les deux','Après la section, le compteur est déjà à 0.','<b>snapshot</b> : une copie faite dans la section.']],[25,36,39],'n')
+two(h('Le bug')+code('''if (TimeCnt >= attente) {   // lire
  ...            // un tick arrive ici
  TimeCnt = 0;   // et il est perdu
}''',cls='s')+p('<b>Autre exemple du cours :</b> main lit « porte fermée », le handler note « porte ouverte », main fait monter l’ascenseur. Le test était juste, mais déjà passé.'),
h('La version finale')+code('''uint32_t snapshot;
__disable_irq();
snapshot = TimeCnt;
if (snapshot >= attente) TimeCnt = 0;
__enable_irq();

if (snapshot >= attente) {
  s = FSM[s].next[InputVal];
  SetLights(s);
}''',['attente','TimeCnt'],cls='s'))
+note('astuce','<b>Atomique</b> = impossible à couper. '+c('x++')+' ne l’est pas : lire, ajouter, écrire. Pour ne bloquer que certaines IRQ, utilise BASEPRI au lieu de PRIMASK.')
+h('Plusieurs tâches sur un processeur')
+tb([['','Comment','Pour','Contre'],
['Superloop',c('while (1) { T1(); T2(); … }')+' : chaque tâche rend la main','simple','une tâche lente bloque tout, le processeur ne dort jamais, dimensionné pour le pire cas'],
['Interruptions','un handler par tâche','rapide, économe','data races, échéances ratées, famine des petites priorités'],
['RTOS','un noyau choisit la tâche, chacune a sa pile','temps de réponse <b>prévisible</b>','plus de mémoire, plus complexe']],[15,35,20,30],'n s')
+ul('<b>Coopératif</b> : la tâche rend la main elle-même. <b>Préemptif</b> : le noyau la lui prend.','<b>Famine</b> (<i>starvation</i>) : une tâche peu prioritaire ne s’exécute jamais.','<b>États d’une tâche</b> : prête, en cours, bloquée, suspendue.','<b>Temps réel</b> ne veut pas dire rapide, mais <b>dans les délais</b>.')
+note('rep','« TimeCnt est modifiée par SysTick_Handler et lue par main. Sans volatile, le compilateur peut garder une ancienne copie et l’état ne change jamais. »')
+note('rep','« Entre le test et la remise à zéro, SysTick peut incrémenter TimeCnt : ces ticks sont perdus. On place lecture, test et remise à zéro dans une section critique. »')
,
si='question sur volatile, data race, section critique, superloop, RTOS.',idx=['volatile','data race','section critique','snapshot','top half, bottom half','superloop','RTOS','famine','atomique','temps réel','__disable_irq'])
