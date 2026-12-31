"""Briques des scripts de reels. Un reel = (id, chapitre, titre, [scène, ...]) ; une scène = (titre, [brique, ...]).
Dernier argument de chaque brique = la phrase dite par la voix. Sans phrase : la brique apparaît avec la suivante.
Dans une phrase : [mot] = prononcé en français ; ^A = la lettre A ; {affiché|prononcé} ; "..." = 1,1 s de silence."""
def H(t,s=None):return('h',t,s)            # accroche en très grand (1re scène)
def F(t,s=None):return('f',t,s)            # formule ou ligne de code sur bandeau sombre
def C(a,b,s=None,c=''):return('c',[a,b,c],s) # carte : terme, sens, couleur red|blu|grn
def D(n,f,w,s=None):return('d',[n,f,w],s)  # ligne de preuve ou de calcul : numéro, contenu, justification
def P(t,s=None):return('p',t,s)            # texte court
def T(rows,s=None):return('t',rows,s)      # tableau, 1re ligne = en-tête
def W(s=''):return('w','',s)               # compte à rebours de 5 s (exercice)
