/* Catalogue du Hub : la seule liste à modifier quand on ajoute une page.
   Chaque matière a ses docs, rangés par type : resume | ds | examen | extra.
   pour   : "ds" | "examen" = le contrôle pour lequel ce doc sert. S'affiche en badge.
   titre  : commence par les chapitres couverts, ex. "Ch. 1–3 · Propositions et prédicats".
   doc    : true = document à imprimer et à apporter. Badge DOC et bouton « Imprimer » ; la page lance l'impression avec #imprimer.
   avenir : true = pas encore publié. Pas de path : la carte est grisée et ne s'ouvre pas.
   Dossiers : pages/<niveau>/<semestre>/<matiere>.html (résumé principal)
              pages/<niveau>/<semestre>/<matiere>/{cours,ds,examen,extra}/*.html */
window.HUB_CATALOG = [
  {
    id: "recherche-operationnelle", niveau: "gl3", sem: "sem1", nom: "Recherche opérationnelle",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/recherche-operationnelle.html", titre: "Ch. 1–2 · Programmation linéaire", desc: "Terminologie, formulation, graphique, simplexe pas à pas, glossaire.", mots: "PL simplexe variables d'écart DS" },
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/recherche-operationnelle/cours/plne-graphes.html", titre: "Ch. 3–4 · PLNE et graphes", desc: "Variables 0/1, Branch & Bound, Dijkstra, Bellman, Ford, Floyd, Kruskal, avec les trois TD corrigés.", mots: "B&B bellman euler arbre couvrant PVC glouton charge fixe big M sac à dos coloration transport examen RT GL" },
      { type: "ds", pour: "ds", path: "pages/gl3/sem1/recherche-operationnelle/ds/ds-2025-corrige.html", titre: "Ch. 1–2 · DS 03/11/2025, corrigé", desc: "Les 35 QCU expliquées, mode entraînement avec score." },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/recherche-operationnelle/examen/examen-2026-corrige.html", titre: "Ch. 3 · Examen janvier 2026, corrigé", desc: "Usines et dépôts (localisation à charges fixes) et gardes du musée (couverture par ensembles).", mots: "Tomo conserve tomate musee gardes set covering PLNE" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/recherche-operationnelle/examen/examen-2025-gl-corrige.html", titre: "Ch. 2–3 · Examen GL3 mai 2025, corrigé", desc: "Mélange (médicament générique) et coloration de graphe (planning d'examens).", mots: "PL PLNE formulation blending" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/recherche-operationnelle/examen/examen-2025-rt-corrige.html", titre: "Ch. 2 et 4 · Examen RT3 janvier 2025, corrigé", desc: "Dijkstra, cycle négatif avec Bellman-Ford, transport d'électricité.", mots: "PL graphes" },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/recherche-operationnelle/extra/reels.html", titre: "Ch. 1–4 · Reels, 32 vidéos à faire défiler", desc: "37 min en anglais, termes en français. 10 pour le DS (badge bleu), 22 pour l'examen (badge rouge) : l'idée derrière chaque algorithme de graphe, puis l'examen de janvier 2026.", mots: "video tiktok simplexe branch bound dijkstra ford floyd kruskal bellman DS" }
    ]
  },
  {
    id: "logique", niveau: "gl3", sem: "sem1", nom: "Logique formelle",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/logique.html", titre: "Ch. 1–3 · Propositions et prédicats", desc: "Tables de vérité, FNC/FND, conséquence logique, quantificateurs, forme prénexe.", mots: "LP0 LP1 FNP" },
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/logique/cours/systemes-formels-resolution.html", titre: "Ch. 4–7 · Systèmes formels et résolution", desc: "Axiomes, déduction, Skolem, unification, résolution, avec le TD3 corrigé et « C'est quel chapitre ? ».", mots: "SA1 SA2 SA3 modus ponens deduction LP0 LP1 Pr herbrand clause Marcus" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/logique/examen/examen-2022-corrige.html", titre: "Ch. 2–5 · Examen janvier 2022, corrigé", desc: "Vrai ou faux, variables libres, interprétation, traduction. Avec les questions des ch. 4–5 de 2016 et 2017.", mots: "polycopiés classeurs predicats" },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/logique/extra/reels.html", titre: "Ch. 1–7 · Reels, 23 vidéos à faire défiler", desc: "49 min en anglais, termes en français : ch. 1–7, TD3 corrigé, examens de janvier 2026, mai 2024 et janvier 2022 pas à pas.", mots: "video tiktok systeme formel deduction skolem herbrand unification resolution modus ponens" }
    ]
  },
  {
    id: "modelisation", niveau: "gl3", sem: "sem1", nom: "Modélisation des systèmes",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/modelisation.html", titre: "Ch. 1–4 · Automates et réseaux de Petri", desc: "Machines à états communicantes, automates temporisés, bases des réseaux de Petri.", mots: "FSM CFSM" },
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/modelisation/cours/petri-methode-b-markov.html", titre: "Ch. 4, 5, 7, 8 · Petri, Petri colorés, B, Markov", desc: "Interblocage, dépliage, preuves en B, raffinement, Poisson et Markov, avec simulateurs et les TD 3 et 6 corrigés.", mots: "RdP coloré vivant borné machine abstraite invariant obligation de preuve B événementiel processus stochastiques chaines distribution invariante trains piscine bibliothèque" },
      { type: "ds", pour: "ds", path: "pages/gl3/sem1/modelisation/ds/ds-2025-video.html", titre: "Ch. 2–4 · DS 2025, corrigé vidéo", desc: "6 min sous-titrées : digicode, drones + station, réseaux de Petri." },
      { type: "ds", pour: "ds", path: "pages/gl3/sem1/modelisation/ds/drones-simulateur.html", titre: "Ch. 3 · DS 2025, ex. 2, simulateur drones", desc: "Clique les synchronisations, fais avancer le temps, vérifie C1–C6.", mots: "automates temporisés" },
      { type: "ds", pour: "ds", path: "pages/gl3/sem1/modelisation/ds/feux-controleur.html", titre: "Ch. 3 · DS 2023-24, ex. 2, feux + contrôleur", desc: "Deux feux, les signaux, le contrôleur, puis la composition.", mots: "simulateur animation" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/modelisation/examen/examen-2026-corrige.html", titre: "Ch. 5, 7, 8 · Examen janvier 2026, corrigé", desc: "Dépliage et requêtes clients, réservation de trains en B, Poisson et météo en Markov.", mots: "reservation ferroviaire ampoule banque Z" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/modelisation/examen/examen-2024-corrige.html", titre: "Ch. 5, 7, 8 · Examen janvier 2024, corrigé", desc: "Dépliage et trains, ascenseur en B, promeneur et machines en panne. Sans l'exercice Z.", mots: "inhibiteur ascenseur panne" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/modelisation/examen/examen-2023-corrige.html", titre: "Ch. 4, 5, 7, 8 · Examen janvier 2023, corrigé", desc: "Dépliage, station de transbordement, carrefour en B, météo en Markov.", mots: "feux chariot camion" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/modelisation/examen/examen-2021-corrige.html", titre: "Ch. 5, 8 · Examen janvier 2021, corrigé", desc: "Dépliage, fautes d'impression (Poisson), météo. Sans Z ni les réseaux communicants." },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/modelisation/examen/examen-2020-corrige.html", titre: "Ch. 4, 5 · Examen janvier 2020, corrigé", desc: "Machines en pipeline et cinq philosophes. Sans l'exercice Z.", mots: "fourchettes asynchrone" },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/modelisation/extra/reels.html", titre: "Ch. 1–8 · Reels, 30 vidéos à faire défiler", desc: "38 min en anglais, termes en français. 13 pour le DS (badge bleu), 17 pour l'examen (badge rouge), avec les TD, le DS 2025 et l'examen de janvier 2026.", mots: "video tiktok automate temporise petri depliage methode B markov poisson DS" }
    ]
  },
  {
    id: "reseau", niveau: "gl3", sem: "sem1", nom: "Protocoles et réseaux",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/reseau.html", titre: "Ch. 1–5 · IPv4, IPv6, adressage, routage", desc: "En-têtes, fragmentation, sous-réseaux, NAT, CIDR, VLSM, RIP et OSPF.", mots: "ingénierie TCP/IP" },
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/reseau/cours/ingenierie-protocoles.html", titre: "Ch. 6 · Ingénierie des protocoles", desc: "ARQ et calcul de U, ABP en FSM/CFSM, graphe d'accessibilité.", mots: "go-back-n selective repeat idle RQ" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/reseau/examen/examen-2026-corrige.html", titre: "Ch. 4 et 6 · Examen janvier 2026, corrigé", desc: "Graphe d'accessibilité, plan d'adressage VLSM et 7 QCM expliqués.", mots: "interblocage deadlock VLSM CFSM" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/reseau/examen/examen-2024-corrige.html", titre: "Ch. 6 · Examen 2024, corrigé", desc: "20 QCM, chaque option expliquée. Méthode W, mode entraînement." },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/reseau/extra/reels.html", titre: "Ch. 6 et VLSM · Reels, 15 vidéos à faire défiler", desc: "21 min en anglais, termes en français : ARQ, FSM et CFSM, graphe d'accessibilité, les 6 erreurs, VLSM, examen de janvier 2026 pas à pas.", mots: "video tiktok ARQ go-back-n ABP CFSM accessibilite interblocage VLSM" }
    ]
  },
  {
    id: "conception", niveau: "gl3", sem: "sem1", nom: "Conception des logiciels",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/conception.html", titre: "Ch. 1–4 · SOLID et design patterns", desc: "Cinq patrons de création, sept de structure, diagrammes et exercices corrigés.", mots: "UML analyse" },
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/conception/cours/patrons-comportement.html", titre: "Patrons de comportement · les 11, depuis zéro", desc: "Stratégie, Observateur, État, Commande… : code, diagrammes, exercice 5 du TD et quiz.", mots: "design patterns comportementaux strategy observer template method state command memento chain mediator iterator visitor interpreter" },
      { type: "ds", pour: "ds", path: "pages/gl3/sem1/conception/ds/ds-2025-corrige.html", titre: "Ch. 1–4 · DS 04/11/2025, corrigé", desc: "20 QCU + 10 QCM, chaque réponse justifiée." },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/conception/examen/qcm-examen.html", titre: "Ch. 1–4 · QCM blanc, 80 questions", desc: "Type examen : code, scénarios, vrai/faux. Entraînement ou chronométré." },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/conception/extra/reels.html", titre: "Ch. 1–4 et comportement · Reels, 27 vidéos à faire défiler", desc: "34 min en anglais, termes en français : SOLID, les 23 patrons, et les 6 exercices du TD.", mots: "video tiktok design patterns strategie observateur etat commande decorateur composite bridge singleton factory" }
    ]
  },
  {
    id: "bas-niveau", niveau: "gl3", sem: "sem1", nom: "Programmation bas niveau",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/bas-niveau.html", titre: "Ch. 1–5 · L'essentiel (jusqu'à la diapo 52)", desc: "Interfaçage mémoire, GPIO, masquage, HAL, UART/I2C, interruptions et NVIC.", mots: "STM32 architecture matérielle" },
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/bas-niveau/cours/interruptions-dma.html", titre: "Ch. 5 (suite) et 6 · Interruptions HAL, DMA", desc: "Chronogrammes avec simulateur, SysTick, EXTI, UART, handlers sans blocage, DMA et FSM, triés par ce qui tombe.", mots: "NVIC callback polling PUSH POP tail chaining anti-rebond SPI CCR HT TC volatile section critique RTOS examen" },
      { type: "examen", pour: "examen", doc: true, path: "pages/gl3/sem1/bas-niveau/examen/document-examen.html", titre: "Ch. 1–6 · Le document à apporter à l'examen", desc: "52 pages A4 : l’algorithme pour s’en servir, règles et méthodes, modèles de code, sujets 2019 à 2026 résolus, et une annexe avec tous les registres, bits, IRQ, fonctions HAL et abréviations.", mots: "documents autorisés pdf A4 fiche annexe registres adresses offsets table des vecteurs glossaire abréviations BRR STM32F4 HAL chronogramme SPI anti-rebond capteur DMA CCR NVIC FSM GPIO corrigé 2024 2022 2021" },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/bas-niveau/extra/simulateur-stm32.html", titre: "Ch. 2–6 · Simulateur STM32, 21 scénarios", desc: "La puce qui exécute du vrai code C : registres expliqués bit par bit, interruptions et DMA évènement par évènement, avec les TD et les examens 2019 à 2026.", mots: "simulation registre GPIO EXTI NVIC SysTick USART DMA chronogramme PRIMASK PendSV SPI anti-rebond capteur FSM" },
      { type: "extra", pour: "ds", path: "pages/gl3/sem1/bas-niveau/extra/hal-mindmap.html", titre: "Ch. 3 · Carte HAL GPIO + simulateur", desc: "De GPIO_TypeDef au main, registres RCC/CRH/ODR ligne par ligne." },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/bas-niveau/extra/reels.html", titre: "Ch. 1–6 et conception d'applications · Reels, 34 vidéos à faire défiler", desc: "53 min en anglais, termes en français : rappel des ch. 1–4, puis interruptions, DMA et FSM en détail, avec les TD et le DS 2026 résolus. La dernière résout l'examen 2024 avec le document à apporter.", mots: "video tiktok NVIC EXTI SysTick DMA chronogramme FSM RTOS exercice" }
    ]
  },
  {
    id: "dotnet", niveau: "gl3", sem: "sem1", nom: "Frameworks de développement (.NET)",
    docs: [
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/dotnet.html", titre: "Ch. 1–9 · Résumé pour l’examen", desc: "CLR, MVC, EF Core, LINQ, vues Razor, Identity, Web API, architectures, triés par ce qui tombe.", mots: "dotnet C# ASP.NET Entity Framework frameworks middleware injection" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/dotnet/examen/qcm-annales.html", titre: "Ch. 1–9 · QCM 2023 à 2026", desc: "76 questions des examens 2024, 2025, 2026 et du DS 2023, avec score et explications.", mots: "dotnet QCM annales entrainement" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/dotnet/examen/problemes-corriges.html", titre: "Ch. 3–9 · Problèmes 2024 à 2026, corrigés", desc: "Architectes et parcelles, vente de produits, bibliothèque : classes, vues et LINQ.", mots: "dotnet annotations relations layout RenderBody ViewModel" },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/dotnet/extra/reels.html", titre: "Ch. 1–9 · Reels, 30 vidéos à faire défiler", desc: "33 min en anglais, termes en français : le cours en 20 reels, puis les QCM 2023 à 2026 avec compte à rebours et le problème 2026.", mots: "video tiktok dotnet QCM" }
    ]
  },
  {
    id: "unix", niveau: "gl3", sem: "sem1", nom: "Administration UNIX",
    docs: [
      { type: "resume", pour: "examen", path: "pages/gl3/sem1/unix.html", titre: "Administration système · Résumé pour l’examen", desc: "Script, démarrage, modules, comptes, processus, sécurité, réseau, sauvegarde, et 24 questions courtes.", mots: "linux runlevel shell init inittab bash" },
      { type: "examen", pour: "examen", path: "pages/gl3/sem1/unix/examen/scripts-annales.html", titre: "Scripts d’examen 2019 à 2026, corrigés", desc: "Les 12 scripts demandés chaque année, et le sujet de janvier 2026 corrigé.", mots: "adminboot ufstool adminmod pstool admintool secadmin lsfils" },
      { type: "extra", pour: "examen", path: "pages/gl3/sem1/unix/extra/reels.html", titre: "Cours et examens · Reels, 19 vidéos à faire défiler", desc: "17 min en anglais, termes en français : le squelette de script, chaque sujet de l’examen, et le sujet 2026 pas à pas.", mots: "video tiktok linux script" }
    ]
  },
  {
    id: "sociologie", niveau: "gl3", sem: "sem1", nom: "Sociologie des organisations",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/sociologie.html", titre: "Cours du DS et DS 2025 corrigé", desc: "Écoles de pensée, de Taylor à la théorie Z, flashcards, plans rédigés.", mots: "Ford Fayol Weber Mayo Herzberg Sloan Drucker socio" },
      { type: "resume", pour: "examen", avenir: true, titre: "Partie examen", desc: "S'ajoutera dans le même fichier, d'après le cours de cette année.", mots: "socio leadership structures" }
    ]
  },
  {
    id: "commerce", niveau: "gl3", sem: "sem1", nom: "Commerce international",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/commerce.html", titre: "Ch. 0–1 · Cours du DS, DS 2025 et 2024 corrigés", desc: "Smith, Ricardo, HOS, Vernon, Krugman, avec simulateurs.", mots: "avantage comparatif Leontief protectionnisme" },
      { type: "resume", pour: "examen", avenir: true, titre: "Ch. 2–3 · Partie examen", desc: "Accords et organismes, techniques. S'ajoutera dans le même fichier, d'après le cours de cette année.", mots: "GATT OMC Incoterms credit documentaire change" }
    ]
  },
  {
    id: "arabe", niveau: "gl3", sem: "sem1", nom: "Arabe scientifique",
    docs: [
      { type: "resume", pour: "ds", path: "pages/gl3/sem1/arabe.html", titre: "الحاسوب · Cours du DS et DS 2025 corrigé", desc: "Cours en deux langues, glossaire, flashcards, traduction et expression.", mots: "ordinateur" },
      { type: "resume", pour: "examen", avenir: true, titre: "Partie examen", desc: "S'ajoutera dans le même fichier, d'après le cours de cette année." }
    ]
  },
  {
    id: "anglais", niveau: "gl3", sem: "sem1", nom: "Anglais",
    docs: [
      { type: "resume", pour: "examen", avenir: true, titre: "Programme à confirmer", desc: "Le cours est surtout oral, rien n'est encore publié.", mots: "english communication" }
    ]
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
window.HUB_POUR = { ds: "DS", examen: "Examen" };
window.HUB_TYPES = { resume: "Résumé", ds: "Corrigé", examen: "Corrigé", extra: "Extra" };
if (typeof module !== "undefined") module.exports = { catalog: window.HUB_CATALOG, types: window.HUB_TYPES, pour: window.HUB_POUR };
