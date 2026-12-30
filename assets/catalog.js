/* Catalogue du Hub : la seule liste à modifier quand on ajoute une page.
   Chaque matière a ses docs, rangés par type : resume | ds | examen | extra.
   Dossiers : pages/<niveau>/<semestre>/<matiere>.html (résumé principal)
              pages/<niveau>/<semestre>/<matiere>/{cours,ds,examen,extra}/*.html */
window.HUB_CATALOG = [
  {
    id: "recherche-operationnelle", niveau: "gl3", sem: "sem1", nom: "Recherche opérationnelle",
    docs: [
      { type: "resume", path: "pages/gl3/sem1/recherche-operationnelle.html", titre: "Ch. 1–2 · Programmation linéaire", desc: "Terminologie, formulation, graphique, simplexe pas à pas, glossaire.", mots: "PL simplexe variables d'écart DS" },
      { type: "resume", path: "pages/gl3/sem1/recherche-operationnelle/cours/plne-graphes.html", titre: "Ch. 3–4 · PLNE et graphes", desc: "Après le DS : variables 0/1, Branch & Bound, Dijkstra, Ford, Floyd, Kruskal, avec les TD et les examens 2025 corrigés.", mots: "B&B bellman euler arbre couvrant PVC glouton charge fixe big M sac à dos coloration transport examen RT GL", nouveau: true },
      { type: "ds", path: "pages/gl3/sem1/recherche-operationnelle/ds/ds-2025-corrige.html", titre: "DS 03/11/2025, corrigé", desc: "Les 35 QCU expliquées, mode entraînement avec score." }
    ]
  },
  {
    id: "logique", niveau: "gl3", sem: "sem1", nom: "Logique formelle",
    docs: [
      { type: "resume", path: "pages/gl3/sem1/logique.html", titre: "Propositions et prédicats", desc: "Tables de vérité, FNC/FND, conséquence logique, quantificateurs, forme prénexe.", mots: "LP0 LP1 FNP" }
    ]
  },
  {
    id: "modelisation", niveau: "gl3", sem: "sem1", nom: "Modélisation des systèmes",
    docs: [
      { type: "resume", path: "pages/gl3/sem1/modelisation.html", titre: "Automates et réseaux de Petri", desc: "Machines à états communicantes, automates temporisés, bases des réseaux de Petri.", mots: "FSM CFSM" },
      { type: "ds", path: "pages/gl3/sem1/modelisation/ds/ds-2025-video.html", titre: "DS 2025, corrigé vidéo", desc: "6 min sous-titrées : digicode, drones + station, réseaux de Petri." },
      { type: "ds", path: "pages/gl3/sem1/modelisation/ds/drones-simulateur.html", titre: "DS 2025, ex. 2 · Simulateur drones", desc: "Clique les synchronisations, fais avancer le temps, vérifie C1–C6.", mots: "automates temporisés" },
      { type: "ds", path: "pages/gl3/sem1/modelisation/ds/feux-controleur.html", titre: "DS 2023-24, ex. 2 · Feux + contrôleur", desc: "Deux feux, les signaux, le contrôleur, puis la composition.", mots: "simulateur animation" }
    ]
  },
  {
    id: "reseau", niveau: "gl3", sem: "sem1", nom: "Protocoles et réseaux",
    docs: [
      { type: "resume", path: "pages/gl3/sem1/reseau.html", titre: "IPv4, IPv6, adressage, routage", desc: "En-têtes, fragmentation, sous-réseaux, NAT, CIDR, VLSM, RIP et OSPF.", mots: "ingénierie TCP/IP" },
      { type: "resume", path: "pages/gl3/sem1/reseau/cours/ingenierie-protocoles.html", titre: "Ingénierie des protocoles", desc: "Après le DS : ARQ et calcul de U, ABP en FSM/CFSM, graphe d'accessibilité.", mots: "go-back-n selective repeat idle RQ" },
      { type: "examen", path: "pages/gl3/sem1/reseau/examen/examen-2024-corrige.html", titre: "Examen 2024, corrigé", desc: "20 QCM, chaque option expliquée. Méthode W, mode entraînement." }
    ]
  },
  {
    id: "conception", niveau: "gl3", sem: "sem1", nom: "Conception des logiciels",
    docs: [
      { type: "resume", path: "pages/gl3/sem1/conception.html", titre: "SOLID et design patterns", desc: "Cinq patrons de création, sept de structure, diagrammes et exercices corrigés.", mots: "UML analyse" },
      { type: "ds", path: "pages/gl3/sem1/conception/ds/ds-2025-corrige.html", titre: "DS 04/11/2025, corrigé", desc: "20 QCU + 10 QCM, chaque réponse justifiée." },
      { type: "examen", path: "pages/gl3/sem1/conception/examen/qcm-examen.html", titre: "QCM blanc, 80 questions", desc: "Type examen : code, scénarios, vrai/faux. Entraînement ou chronométré." }
    ]
  },
  {
    id: "bas-niveau", niveau: "gl3", sem: "sem1", nom: "Programmation bas niveau",
    docs: [
      { type: "resume", path: "pages/gl3/sem1/bas-niveau.html", titre: "Ch. 1–5 · L'essentiel", desc: "Interfaçage mémoire, GPIO, masquage, HAL, UART/I2C, interruptions et NVIC.", mots: "STM32 architecture matérielle" },
      { type: "extra", path: "pages/gl3/sem1/bas-niveau/extra/hal-mindmap.html", titre: "Carte HAL GPIO + simulateur", desc: "De GPIO_TypeDef au main, registres RCC/CRH/ODR ligne par ligne." }
    ]
  },
  {
    id: "sociologie", niveau: "gl3", sem: "sem1", nom: "Sociologie des organisations",
    docs: [{ type: "resume", path: "pages/gl3/sem1/secondary-subjects.html#socio", titre: "Résumé + DS 2024-25 corrigé", desc: "Dans la page des matières secondaires." }]
  },
  {
    id: "commerce", niveau: "gl3", sem: "sem1", nom: "Commerce international",
    docs: [{ type: "resume", path: "pages/gl3/sem1/secondary-subjects.html#commerce", titre: "Résumé + DS 2024-25 corrigé", desc: "Smith, Ricardo, HOS, Vernon, Incoterms, avec simulateurs." }]
  },
  {
    id: "arabe", niveau: "gl3", sem: "sem1", nom: "Arabe",
    docs: [{ type: "resume", path: "pages/gl3/sem1/secondary-subjects.html#arabe", titre: "Résumé + DS 2024-25 corrigé", desc: "Arabe scientifique (الحاسوب), avec flashcards." }]
  },
  {
    id: "analyse", niveau: "gl2", sem: "sem2", nom: "Analyse",
    docs: [{ type: "resume", path: "pages/gl2/sem2/analyse.html", titre: "Fonctions à plusieurs variables", desc: "Topologie de R^m, normes, continuité, différentielles, Taylor, extrema." }]
  },
  {
    id: "algebre", niveau: "gl2", sem: "sem2", nom: "Algèbre",
    docs: [{ type: "resume", path: "pages/gl2/sem2/algebre.html", titre: "Algèbre linéaire et espaces euclidiens", desc: "Diagonalisation, formes bilinéaires, Gram-Schmidt, théorème spectral." }]
  }
];
window.HUB_TYPES = { resume: "Résumé", ds: "DS", examen: "Examen", extra: "Extra" };
if (typeof module !== "undefined") module.exports = { catalog: window.HUB_CATALOG, types: window.HUB_TYPES };
