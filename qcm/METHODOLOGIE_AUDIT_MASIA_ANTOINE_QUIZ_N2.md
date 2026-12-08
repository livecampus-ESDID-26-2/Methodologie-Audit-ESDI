# Méthodologie d'Audit

**Étudiant :** MASIA Antoine  
**Livrable :** QUIZ N2  
**Chapitres couverts :** 2  
**Modalité :** Travail individuel  
**Professeur :** À compléter  

---

## Consignes

- Répondez aux questions suivantes en détaillant et argumentant votre réponse.
- Appuyez-vous sur les notions du chapitre 2 (exécution de l'audit technique).
- Évitez les listes à puces sans explication : développez et justifiez chaque idée.
- Format de dépôt attendu : `METHODOLOGIE_AUDIT_MASIA_ANTOINE_QUIZ_N2.pdf`

---

## Questions

### Question 1

Expliquez pourquoi la phase d'exécution est considérée comme le cœur opérationnel d'un audit technique de sécurité. Détaillez votre réponse.

La phase d'exécution est considérée comme le **cœur opérationnel** d'un audit technique de sécurité parce qu'elle concrétise sur le terrain toutes les orientations définies lors de la préparation (objectifs, périmètre, méthodes, planification). Tant que l'audit reste au stade du cadrage, l'organisation ne dispose d'aucune mesure factuelle de sa sécurité réelle.

C'est durant l'exécution que l'auditeur mène l'ensemble des actions techniques productrices de preuves :

- la **collecte d'informations** et la **reconnaissance** (passive et active) pour comprendre le système tel qu'il existe réellement ;
- la **cartographie** du réseau, des systèmes et des flux pour visualiser la surface d'attaque ;
- l'**analyse des vulnérabilités** pour détecter les faiblesses techniques ;
- les **tests d'exploitation encadrés** pour vérifier si ces failles sont réellement exploitables ;
- la **documentation rigoureuse des constatations** avec preuves techniques à l'appui.

Elle conditionne directement toute la suite de la mission : si l'exécution est incomplète, imprécise ou mal documentée, l'analyse des risques sera biaisée et les recommandations finales manqueront de pertinence. À l'inverse, une exécution méthodique et factuelle garantit la crédibilité et la valeur opérationnelle de l'ensemble de l'audit.

---

### Question 2

Présentez les objectifs de la collecte des informations lors de l'exécution d'un audit technique. Argumentez vos choix.

La collecte des informations constitue le **point de départ opérationnel** de la phase d'exécution. Elle vise plusieurs objectifs complémentaires :

1. **Comprendre l'architecture réelle du système d'information :** identifier les composants en place (serveurs, applications, équipements réseau, bases de données, accès distants) et la manière dont ils interagissent. Sans cette vision, les tests risquent d'être menés à l'aveugle ou de passer à côté d'actifs critiques.
2. **Confronter la théorie à la réalité :** la documentation d'une organisation est souvent partielle ou obsolète. La collecte permet de repérer les écarts entre l'architecture déclarée et l'architecture effectivement déployée (services oubliés, équipements non recensés, flux non documentés).
3. **Préparer efficacement les phases suivantes :** les données recueillies alimentent directement la cartographie, orientent le choix des tests de vulnérabilités et évitent de perdre du temps sur des pistes non pertinentes.
4. **Sécuriser l'exécution dans le périmètre validé :** en identifiant précisément les systèmes sensibles, les dépendances et les contraintes d'exploitation, l'auditeur adapte ses tests afin de ne pas perturber la production et de rester strictement dans les limites autorisées.

En résumé, la collecte transforme un périmètre contractuel en une **connaissance technique exploitable**, indispensable pour cibler les analyses avec rigueur.

---

### Question 3

Identifiez les principales sources d'information utilisées lors de la collecte et expliquez leur utilité. Détaillez votre réponse.

Lors de la phase de collecte, l'auditeur croise quatre grandes sources d'information afin d'obtenir une vision fiable et complète du périmètre audité :

1. **La documentation technique existante** (schémas d'architecture, inventaires d'actifs, matrices de flux, procédures d'administration) : elle fournit rapidement une vue d'ensemble de l'organisation du SI, des zones réseau et des choix techniques initiaux. Elle sert de référentiel de départ à vérifier sur le terrain.
2. **Les entretiens avec les équipes techniques et les responsables des systèmes** : ils apportent le contexte opérationnel que la documentation ne reflète pas toujours (historique des migrations, contraintes de production, équipements fragiles, contournements existants, règles de gestion des accès).
3. **L'analyse des configurations des systèmes, applications et équipements réseau** (règles de pare-feu, paramètres serveurs, gestion des comptes, politiques de chiffrement) : elle permet de disposer de faits techniques exacts sur le niveau réel de durcissement et d'identifier rapidement des écarts par rapport aux bonnes pratiques.
4. **L'observation directe des services exposés et des comportements des systèmes** (bannières, ports ouverts, réponses applicatives, flux observés) : elle valide de manière objective ce qui est réellement actif et accessible, en mettant au jour les services non documentés ou les erreurs de déploiement.

Le croisement de ces quatre sources est essentiel : chacune comble les angles morts des autres et réduit le risque de fonder l'audit sur des informations incomplètes ou périmées.

---

### Question 4

Expliquez la différence entre reconnaissance passive et reconnaissance active. Argumentez votre réponse.

La distinction fondamentale entre reconnaissance passive et reconnaissance active repose sur l'**existence ou non d'une interaction directe avec les systèmes audités**.

La **reconnaissance passive** consiste à collecter des informations **sans envoyer de requêtes directes vers la cible**. Elle s'appuie sur des données accessibles publiquement ou indirectement (enregistrements DNS publics, certificats TLS, moteurs de recherche, registres WHOIS, informations publiées par l'organisation ou ses prestataires). Ses caractéristiques principales sont :

- **aucun impact technique** sur la disponibilité ou la charge des systèmes audités ;
- un **très faible risque de détection** par les dispositifs de supervision ;
- une **vision globale mais parfois partielle ou datée**, car elle dépend des informations disponibles en dehors du système cible.

La **reconnaissance active**, à l'inverse, implique des **interactions directes avec les systèmes ciblés** (requêtes réseau, balayages de ports, interrogations de services, collecte de bannières). Elle permet :

- d'**identifier précisément les services réellement exposés** à l'instant de l'audit ;
- de **détecter les versions logicielles et certaines configurations** en place ;
- d'**affiner la compréhension technique** de l'environnement.

En contrepartie, la reconnaissance active laisse des traces dans les journaux, peut déclencher des alertes de sécurité et présente un risque technique si elle est mal calibrée. Elle doit donc être strictement **autorisée, maîtrisée et documentée**.

---

### Question 5

Montrez en quoi les techniques de reconnaissance passive et active sont complémentaires. Détaillez votre réponse.

Utilisées séparément, la reconnaissance passive et la reconnaissance active présentent chacune des limites : la première peut manquer de précision technique, tandis que la seconde, menée sans préparation, risque d'être bruyante, incomplète ou mal ciblée. Leur combinaison suit une logique progressive très efficace :

- **La reconnaissance passive prépare et oriente la reconnaissance active :** elle dresse un premier inventaire sans risque (noms de domaine, sous-domaines, plages IP publiques, technologies annoncées, prestataires identifiés) et révèle parfois des actifs oubliés que l'entreprise n'avait pas mentionnés.
- **La reconnaissance active vérifie et approfondit les hypothèses issues du passif :** elle confirme quels services sont effectivement actifs, identifie les ports ouverts, précise les versions logicielles et révèle les comportements réels des systèmes.
- **Le croisement améliore la fiabilité et réduit le bruit :** au lieu de scanner massivement et à l'aveugle, l'auditeur cible précisément ses requêtes actives sur les actifs repérés en amont, ce qui limite l'impact opérationnel sur l'infrastructure.

Les deux approches fonctionnent donc comme un **entonnoir** : le passif donne la largeur de vue en toute discrétion, et l'actif apporte la précision technique indispensable à l'analyse des vulnérabilités.

---

### Question 6

Expliquez l'intérêt de la cartographie du réseau et des systèmes dans le cadre d'un audit technique. Argumentez vos choix.

La cartographie consiste à représenter de manière **structurée et intelligible** l'architecture du système d'information audité : équipements réseau (routeurs, pare-feu, commutateurs), serveurs et services hébergés, relations entre composants, flux de données internes et externes, ainsi que points d'exposition vers Internet.

Son intérêt est multiple tout au long de l'audit :

1. **Disposer d'un support fondamental pour l'analyse des vulnérabilités :** une faille ne s'évalue pas isolément. La cartographie permet de visualiser immédiatement si un serveur vulnérable est exposé sur Internet, s'il est cloisonné ou s'il peut servir de point de rebond vers une base de données critique ou le réseau interne.
2. **Repérer les faiblesses d'architecture :** la mise à plat des flux et de la segmentation met en évidence les défauts de cloisonnement, les points d'entrée non maîtrisés (accès prestataires, services redondants) ou les chemins d'attaque potentiels.
3. **Faciliter la communication et justifier les constats dans le rapport final :** un schéma clair rend les constats techniques immédiatement compréhensibles par des publics non experts (direction, responsables métiers) comme par les équipes techniques, ce qui accélère la prise de décision et la planification des correctifs.

La cartographie transforme ainsi une accumulation de données techniques brutes en une **vision globale et stratégique** de l'exposition du système d'information.

---

### Question 7

Présentez les objectifs de l'analyse des vulnérabilités et les limites des outils automatisés. Détaillez votre réponse.

L'**analyse des vulnérabilités** a pour objectif d'identifier de manière systématique les faiblesses techniques présentes sur le périmètre audité — qu'il s'agisse d'erreurs ou d'insuffisances de configuration, de logiciels obsolètes ou non corrigés, de mécanismes d'authentification faibles, de contrôles d'accès mal implémentés ou de failles applicatives connues ou spécifiques. Sa finalité est de **distinguer les vulnérabilités théoriques des risques réels** auxquels l'organisation est exposée.

Les **outils automatisés** (scanners de vulnérabilités, analyseurs de configuration) sont utiles pour couvrir rapidement un grand nombre d'actifs et détecter des failles connues, mais ils présentent des limites importantes :

- **Présence de faux positifs :** un scanner peut signaler une vulnérabilité sur la base d'un simple numéro de version alors que le correctif a été rétroporté ou que le composant est protégé par une mesure compensatoire.
- **Présence de faux négatifs :** les outils peinent à détecter les failles de logique métier, les défauts complexes de contrôle d'accès, les erreurs d'architecture ou les enchaînements de plusieurs faiblesses mineures formant un scénario d'attaque critique.
- **Absence de compréhension du contexte métier :** un outil ne sait pas évaluer la sensibilité réelle des données hébergées ni l'impact opérationnel d'une compromission pour l'entreprise.

L'automatisation ne peut donc jamais remplacer l'**expertise humaine** : l'auditeur doit analyser, recouper, éliminer les faux positifs et compléter les scans par des vérifications manuelles ciblées.

---

### Question 8

Expliquez le rôle des tests d'exploitation des vulnérabilités et les précautions à respecter lors de leur réalisation. Argumentez votre réponse.

Les **tests d'exploitation** interviennent après l'identification des vulnérabilités. Leur rôle n'est pas de mener une intrusion complète ou destructive, mais d'**évaluer concrètement le niveau de risque associé** à une faille. Ils remplissent trois fonctions clés :

- **confirmer l'exploitabilité réelle** d'une vulnérabilité (et écarter définitivement les faux positifs) ;
- **mesurer l'impact potentiel** sur la confidentialité, l'intégrité et la disponibilité (DIC) des systèmes et des données ;
- **hiérarchiser les vulnérabilités** selon leur gravité effective dans le contexte de l'organisation.

Parce qu'ils impliquent d'exploiter activement des failles sur un environnement réel, ces tests doivent être **strictement encadrés** par des précautions impératives :

- **Respect strict du périmètre autorisé :** aucune tentative en dehors des actifs, comptes et plages horaires formellement validés lors de la préparation.
- **Absence de dégradation des systèmes :** interdiction des actions susceptibles de provoquer une indisponibilité, une corruption de données ou un arrêt de production (ex. pas de déni de service, tests intrusifs privilégiés en préproduction ou sur créneaux maîtrisés).
- **Interdiction de toute compromission durable :** l'auditeur s'arrête dès que la preuve d'exploitabilité est établie, ne laisse aucune porte dérobée, ne modifie pas durablement les données et nettoie tout artefact de test à l'issue de la vérification.
- **Traçabilité et alerte immédiate :** chaque action est horodatée et toute faille critique active est remontée sans délai au point focal client.

---

### Question 9

Montrez en quoi les tests d'exploitation permettent une meilleure priorisation des vulnérabilités. Détaillez votre réponse.

Sans tests d'exploitation, une organisation ne dispose que d'une **gravité théorique** (par exemple un score générique issu d'un scanner), qui ne reflète pas toujours le risque réel encouru. Les tests d'exploitation améliorent nettement la priorisation pour quatre raisons :

1. **Élimination des faux positifs et des failles inexploitables en pratique :** une vulnérabilité classée « critique » sur le papier peut s'avérer inexploitable en raison d'un pare-feu, d'une configuration spécifique ou d'un correctif partiel. L'équipe technique évite ainsi de mobiliser des ressources sur des urgences fictives.
2. **Révélation de l'impact concret (DIC) :** démontrer qu'une faille permet effectivement d'accéder à une base de données sensible ou d'élever ses privilèges en administrateur prouve sa gravité réelle de manière incontestable.
3. **Prise en compte des scénarios d'enchaînement :** deux faiblesses jugées « moyennes » isolément peuvent, une fois combinées lors d'un test d'exploitation, aboutir à une compromission critique. Le test révèle cette criticité cumulée.
4. **Évaluation de la facilité d'exploitation :** l'auditeur mesure concrètement le niveau de compétence, d'accès préalable et d'effort requis pour réussir l'attaque, ce qui affine la vraisemblance du risque.

Les tests d'exploitation permettent donc de concentrer les efforts de correction et les budgets sur les **vulnérabilités réellement dangereuses**, plutôt que de traiter une liste théorique dans le désordre.

---

### Question 10

Expliquez l'importance de la documentation des constatations dans un audit technique de sécurité. Argumentez vos choix.

La **documentation des constatations** est le fil conducteur qui donne sa valeur probante et opérationnelle à toute la phase d'exécution. Un constat technique non documenté, imprécis ou non reproductible perd presque toute utilité dès la fin des tests.

Pour être exploitable, chaque constatation doit être **claire, précise et factuelle**, **appuyée par des preuves techniques** (captures d'écran, extraits de requêtes ou de configurations, journaux horodatés), **localisée exactement dans le périmètre audité** et **associée à un niveau de gravité** justifié.

Une documentation rigoureuse apporte trois bénéfices majeurs :

- **Compréhension claire des problèmes identifiés :** elle évite toute ambiguïté entre l'auditeur, la direction et les équipes techniques, et empêche les contestations lors de la restitution.
- **Traçabilité complète des analyses réalisées :** elle prouve ce qui a été testé, quand et comment, ce qui est indispensable sur le plan contractuel, réglementaire ou en cas d'incident survenant pendant l'audit.
- **Exploitation efficace par les équipes techniques :** grâce aux preuves et à la localisation précise, les administrateurs et développeurs peuvent reproduire la faille, concevoir le bon correctif et vérifier ensuite que la vulnérabilité est bien résolue.

En définitive, la qualité de la documentation conditionne directement la **crédibilité de l'audit**, la qualité du rapport final et l'**efficacité opérationnelle des recommandations** qui en découleront.
