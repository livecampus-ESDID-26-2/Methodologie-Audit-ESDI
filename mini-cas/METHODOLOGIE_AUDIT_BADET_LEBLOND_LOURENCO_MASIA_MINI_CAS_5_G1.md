# Méthodologie d'Audit

**Livrable :** MINI CAS 5  
**Chapitres couverts :** 5  
**Modalité :** Travail de groupe  
**Groupe :** G1  
**Professeur :** À compléter  
**Membres du groupe :**
- BADET Maël
- LEBLOND Tristan
- LOURENCO Quentin
- MASIA Antoine

---

## Énoncé du mini-cas

### Contexte

Une entreprise de services informatiques réalise régulièrement des audits techniques de sécurité pour ses clients, principalement des PME et des collectivités.

Bien que les audits soient techniquement maîtrisés, la direction constate une hétérogénéité des documents produits : formats variables, niveaux de détail inégaux, difficultés de compréhension pour les clients non techniques et manque de traçabilité entre constats, risques et recommandations.

Afin de professionnaliser ses missions d'audit et d'améliorer la valeur perçue par ses clients, l'entreprise souhaite structurer et standardiser l'ensemble des documents et livrables produits lors d'un audit technique de sécurité.

Elle souhaite également s'appuyer sur les bonnes pratiques de l'ANSSI et intégrer l'usage d'outils d'audit reconnus dans une démarche cohérente et maîtrisée.

### Tâches à réaliser

1. **Identifier les documents à préparer avant le démarrage d'un audit technique de sécurité :** préciser leur rôle respectif.
2. **Proposer une structure de check-list de pré-audit :** indiquer les éléments essentiels à vérifier avant l'exécution de l'audit.
3. **Décrire les principaux éléments devant figurer dans un rapport de vulnérabilité :** expliquer leur utilité pour les équipes techniques.
4. **Présenter les principes de rédaction du rapport final d'audit :** préciser les attentes en termes de clarté, de structure et de hiérarchisation.
5. **Expliquer comment intégrer la documentation ANSSI et les outils d'audit (Nessus, Burp Suite) dans la production des livrables :** montrer en quoi cette intégration renforce la crédibilité de l'audit.

### Livrable attendu

- Une page de garde (école, cours, professeur, membres du groupe) et une page reprenant l'énoncé du mini-cas.
- Une page de synthèse présentant l'organisation des documents d'audit.
- Le détail des modèles et structures proposés, illustré par des schémas.
- Des recommandations priorisées pour améliorer la qualité des livrables, avec pages numérotées.

<div class="question-break" aria-hidden="true"></div>

## Synthèse exécutive

Pour remédier à l'hétérogénéité actuelle des livrables et valoriser son expertise technique auprès des **PME et collectivités**, l'entreprise de services informatiques doit doter ses équipes d'une **chaîne documentaire standardisée** couvrant l'ensemble du cycle de vie d'un audit. Chaque document remplit un rôle précis et s'articule autour d'une **traçabilité unique** reliant chaque constat technique à son risque métier et à sa recommandation.

| Phase de l'audit | Documents & livrables standardisés | Rôle principal | Public cible |
|------------------|------------------------------------|----------------|--------------|
| **1. Préparation** *(avant démarrage)* | Fiche de préparation d'audit · Convention/NDA · Check-list de pré-audit · Modèle de planification | Cadrer la mission, sécuriser juridiquement les tests, vérifier les prérequis (*Go / No-Go*) et maîtriser les délais. | Direction client, DSI, auditeurs |
| **2. Exécution** *(pendant les tests)* | Journal de suivi des tests · Exports qualifiés (Nessus, Burp Suite) · Fiches de vulnérabilités standardisées | Assurer la traçabilité horodatée, éliminer les faux positifs et documenter chaque faille de façon homogène et reproductible. | Équipes techniques client, auditeurs |
| **3. Restitution** *(clôture & suivi)* | Guide de rédaction · Rapport final à double lecture · Plan d'action priorisé · Support de restitution orale | Distinguer constats, risques et recommandations ; rendre l'audit lisible pour des élus ou dirigeants non techniques et directement actionnable pour l'IT. | Direction / élus PME-collectivités & équipes IT |

| Axe de professionnalisation | Apport concret pour l'entreprise et ses clients |
|-----------------------------|-------------------------------------------------|
| **Identifiant unique de traçabilité** (`VULN-XX → RISQUE-XX → RECO-XX`) | Supprime toute rupture entre la détection technique, la cotation du risque et le plan de remédiation. |
| **Ancrage ANSSI** (guide d'hygiène, administration sécurisée, architecture) | Offre un cadre reconnu et objectif, particulièrement attendu par les collectivités et les PME. |
| **Complémentarité Nessus + Burp Suite** | Couvre à la fois l'infrastructure (Nessus) et les applications web (Burp Suite) avec des preuves contextualisées et anonymisées (données sensibles ou personnelles masquées). |

> **Facteur clé de succès :** les modèles seuls ne suffisent pas ; ils doivent être accompagnés d'une **revue qualité systématique par un pair** avant envoi au client et d'une **bibliothèque centralisée de gabarits** utilisée par tous les auditeurs.

## Réponses aux tâches

### 1. Documents à préparer avant le démarrage d'un audit technique

La qualité et la rigueur d'un audit se construisent dès la phase de préparation, avant même le lancement des premiers tests techniques. Les documents de préparation constituent la **colonne vertébrale contractuelle et opérationnelle** de la mission : ils lèvent les ambiguïtés, protègent juridiquement l'entreprise de services et alignent les attentes avec le client.

![Chaîne documentaire standardisée d'un audit technique](images/schema-mini-cas-5-chaine-documentaire.png)
*Schéma 1 — Organisation complète de la chaîne documentaire standardisée : préparation, exécution et restitution.*

#### Catalogue des documents préalables et rôle respectif

| Document à préparer | Contenu essentiel | Rôle spécifique avant démarrage |
|---------------------|-------------------|---------------------------------|
| **Fiche de préparation d'audit** *(document de référence partagé)* | 9 rubriques structurées : informations générales, contexte/motif, objectifs, périmètre inclus/exclu, méthodes et outils autorisés (Nessus, Burp Suite), contraintes/interdictions, planification prévisionnelle, modalités de communication, **signatures de validation**. | Formalise l'accord commun entre le prestataire et la PME/collectivité, évite tout malentendu sur la portée des tests et sécurise juridiquement la mission. |
| **Convention d'audit & accord de confidentialité (NDA)** | Autorisation formelle de test sur le périmètre nominatif, clauses de confidentialité, gestion et destruction des données collectées, responsabilités et assurance. | Protège légalement les auditeurs (cadre pénal des accès aux systèmes) et rassure le client sur la protection de ses données sensibles. |
| **Check-list de pré-audit** | Liste de contrôle des prérequis techniques, documentaires, humains et horaires à valider avant le lancement. | Joue le rôle de verrou **Go / No-Go** : empêche de démarrer une mission avec des accès manquants ou un périmètre flou, évitant blocages et retards. |
| **Modèle de planification et d'organisation** | Découpage des phases (collecte, tests, analyse, restitution), jalons intermédiaires, répartition des responsabilités (RACI), créneaux autorisés et contraintes métiers. | Sert d'outil de pilotage partagé pour maîtriser les délais, coordonner les équipes internes du client et préserver la continuité de service. |
| **Dossier d'entrée client** *(demande de prérequis)* | Demande structurée des schémas réseau, inventaires d'IP/URL, comptes de test dédiés et contacts d'urgence. | Standardise la collecte initiale et réduit le temps perdu en allers-retours par e-mail avec les PME ou collectivités. |

---

### 2. Structure de la check-list de pré-audit

La check-list de pré-audit est remplie conjointement par le chef de mission et le référent client quelques jours avant le démarrage effectif. Elle garantit que **toutes les conditions de réussite et de sécurité opérationnelle** sont réunies.

![Structure de la check-list de pré-audit](images/schema-mini-cas-5-checklist-preaudit.png)
*Schéma 2 — Check-list de pré-audit en cinq blocs de contrôle aboutissant à une décision formelle Go / No-Go.*

#### Modèle de check-list de pré-audit opérationnelle

| Bloc de contrôle | Points essentiels à vérifier avant exécution | Criticité (Go/No-Go) |
|------------------|----------------------------------------------|----------------------|
| **1. Cadre juridique & périmètre** | Fiche de préparation signée ; liste exacte des IP, domaines, applications inclus et exclus ; accord écrit de l'hébergeur/prestataire tiers si ressources hébergées ; NDA signé. | **Bloquant** |
| **2. Accès & prérequis techniques** | Comptes de test créés pour chaque profil (boîte grise/blanche) ; accès VPN ou mise en liste blanche des IP sources des auditeurs ; environnement cible opérationnel (préproduction ou production) ; sauvegardes récentes vérifiées. | **Bloquant** |
| **3. Documentation technique d'entrée** | Schéma d'architecture réseau et applicative disponible ; inventaire des actifs et versions principales ; matrice des flux et identification des systèmes fragiles. | **Structurant** |
| **4. Disponibilité & gouvernance** | Point focal client et référent technique identifiés ; disponibilité confirmée des équipes durant l'audit ; contacts d'urgence et procédure d'arrêt immédiat des tests validés ; dates de suivi et restitution fixées. | **Structurant** |
| **5. Plages horaires & règles d'engagement** | Plages horaires autorisées pour les scans et tests intrusifs validées ; interdictions rappelées (pas de DoS, pas d'exploitation destructive) ; équipe de supervision / SOC informée si requis. | **Bloquant** |

L'usage systématique de cette grille transforme le démarrage d'audit en un processus maîtrisé : **aucun test technique n'est lancé tant qu'un point bloquant reste ouvert**.

---

### 3. Éléments clés d'un rapport de vulnérabilité standardisé

Pour corriger l'inégalité de détail constatée entre auditeurs, chaque faille identifiée doit être formalisée via un **modèle unique de fiche de vulnérabilité**. Ce format homogène garantit que chaque constat est complet, factuel et directement exploitable par les équipes techniques du client.

![Modèle standardisé de fiche de vulnérabilité](images/schema-mini-cas-5-fiche-vulnerabilite.png)
*Schéma 3 — Anatomie d'une fiche de vulnérabilité standardisée assurant reproductibilité et traçabilité complète.*

#### Structure type et utilité pour les équipes techniques

| Élément obligatoire | Contenu formalisé | Utilité directe pour les équipes techniques |
|---------------------|-------------------|---------------------------------------------|
| **Identifiant unique & titre explicite** | Code traçable (ex. `VULN-01`) + intitulé clair résumant la nature de la faille. | Permet le suivi dans un outil de tickets, le croisement exact avec le plan d'action (`RECO-01`) et le suivi en contre-audit. |
| **Description claire de la vulnérabilité** | Explication technique précise du mécanisme défaillant et de sa cause profonde (configuration, obsolescence, contrôle d'accès, code). | Permet aux administrateurs et développeurs de comprendre *pourquoi* la faille existe et d'éviter un correctif superficiel. |
| **Systèmes ou composants concernés** | Localisation exacte dans le périmètre : serveur, adresse IP, port, URL, version logicielle ou module applicatif. | Élimine toute perte de temps en recherche : l'équipe sait immédiatement sur quel équipement ou ligne de code intervenir. |
| **Preuves techniques associées** | Captures annotées, requêtes/réponses HTTP (Burp Suite), extraits de configuration ou résultats qualifiés (Nessus), horodatés et **expurgés de toute donnée sensible, personnelle ou confidentielle** (masquage des identifiants, jetons, mots de passe ou données clients/administrés). | Assure la **reproductibilité** sans exposer d'informations confidentielles dans le rapport : l'équipe IT peut rejouer la faille avant correction, puis vérifier que le correctif l'a bien supprimée. |
| **Impact potentiel & scénario d'attaque** | Conséquences concrètes sur la confidentialité, l'intégrité et la disponibilité (DIC) et conditions d'exploitation observées. | Aide l'équipe technique à mesurer la dangerosité réelle et à justifier l'urgence d'une mise en production auprès des métiers. |
| **Niveau de gravité / risque** | Cotation homogène (Critique, Élevé, Modéré, Faible) basée sur l'impact et la facilité d'exploitation + référence ANSSI / CVE / OWASP. | Permet d'ordonnancer les corrections dans le plan de charge en traitant d'abord les urgences réelles. |
| **Mesure corrective & critère de clôture** | Action technique concrète, mesure palliative temporaire si nécessaire et test de validation final. | Donne une feuille de route prête à appliquer et un critère objectif pour clôturer la vulnérabilité. |

---

### 4. Principes de rédaction du rapport final d'audit

Les clients de l'entreprise étant majoritairement des **PME et des collectivités**, les décideurs (dirigeants, DGS, élus) ne disposent pas toujours d'une culture technique approfondie. Un rapport final ne doit donc pas être un simple catalogue technique : il doit être conçu selon un **guide de rédaction interne** pour devenir un véritable **outil de décision et de pilotage**.

![Principes et structure du rapport final d'audit](images/schema-mini-cas-5-rapport-final.png)
*Schéma 4 — Les quatre principes de rédaction et l'architecture en double lecture du rapport final d'audit.*

#### Attentes clés en termes de clarté, structure et hiérarchisation

1. **Clarté et lisibilité adaptées à des publics variés :**
   - Rédiger une **synthèse managériale** (2 à 4 pages) exempte de jargon technique, traduisant les failles en enjeux compréhensibles pour une PME ou une collectivité (arrêt de service public ou d'activité, fuite de données administrés/clients, responsabilité RGPD).
   - Inclure des **visuels synthétiques** (graphique de répartition par gravité, matrice des risques, cartographie simplifiée) et un glossaire court pour les termes incontournables.
   - Réserver les détails techniques, preuves anonymisées (avec masquage systématique des données sensibles, personnelles ou confidentielles) et commandes de correction au **dossier technique** destiné aux administrateurs ou infogérants.
2. **Structure claire, cohérente et distinction explicite :**
   - Appliquer le **même plan type** pour toutes les missions : (1) contexte, périmètre et méthodologie, (2) synthèse exécutive et maturité globale, (3) cartographie et vue d'ensemble des constats, (4) catalogue des fiches de vulnérabilités, (5) plan d'action priorisé et annexes.
   - **Séparer nettement trois niveaux** qui sont souvent confondus : le **constat** (fait technique observé et prouvé), le **risque** (conséquence métier/DIC si la faille est exploitée) et la **recommandation** (action corrective à mener).
   - Insérer une **matrice de traçabilité** reliant chaque `VULN-XX` à son `RISQUE-XX` et à sa `RECO-XX` afin d'assurer un suivi sans faille.
3. **Hiérarchisation explicite des enjeux :**
   - Classer systématiquement les constats et les recommandations par **niveau de gravité** et par **horizon de mise en œuvre** (actions immédiates *quick wins*, court terme, moyen terme).
   - Mettre également en avant les **points forts observés** pour valoriser le travail des équipes du client et favoriser une réception constructive de l'audit.

---

### 5. Intégration de la documentation ANSSI et des outils d'audit (Nessus, Burp Suite)

Pour passer d'une approche artisanale à une démarche industrialisée et crédible, l'entreprise doit articuler **deux leviers complémentaires** dans la production de ses livrables : des **outils techniques reconnus** pour la collecte de preuves, et la **documentation de l'ANSSI** pour le cadrage et l'interprétation.

![Intégration des outils et de la documentation ANSSI](images/schema-mini-cas-5-anssi-outils.png)
*Schéma 5 — Articulation entre Nessus (infrastructure), Burp Suite (web), validation humaine et référentiels ANSSI.*

#### Rôle complémentaire de Nessus et Burp Suite dans les livrables

| Outil | Périmètre couvert | Apport concret dans la production des livrables | Précaution d'intégration |
|-------|-------------------|-------------------------------------------------|--------------------------|
| **Nessus** | Systèmes, réseaux, équipements et infrastructures. | Offre une **vision globale et automatisée** : recense les vulnérabilités connues (CVE), versions obsolètes, configurations faibles et produit des rapports techniques structurés qui alimentent l'inventaire et les fiches d'infrastructure. | **Ne jamais livrer un export brut :** filtrer les faux positifs, regrouper les constats redondants et contextualiser selon l'exposition réelle. |
| **Burp Suite** | Applications web, portails usagers/clients et API. | Permet une **analyse approfondie et ciblée** des échanges HTTP/HTTPS : révèle les injections, failles d'authentification, défauts de gestion de session et erreurs de logique métier invisibles aux scanners génériques ; fournit des **preuves exactes et reproductibles**. | Respecter strictement le périmètre et les comptes autorisés ; **masquer systématiquement les données sensibles, personnelles ou confidentielles** (identifiants, jetons, données clients/administrés) avant toute intégration dans le rapport. |

#### Intégration de la documentation ANSSI et renforcement de la crédibilité

La documentation de l'ANSSI (guide d'hygiène informatique, guides d'administration sécurisée, recommandations sur la gestion des accès et les architectures) s'intègre directement dans les modèles de l'entreprise :

- **Harmonisation des constats :** chaque fiche de vulnérabilité et chaque rubrique du rapport s'appuie sur la terminologie et les domaines de contrôle de l'ANSSI.
- **Justification objective des recommandations :** les actions proposées ne reposent plus sur l'avis isolé d'un auditeur, mais sur des **références nationales reconnues** — un argument particulièrement décisif pour convaincre les directions de PME et les élus de collectivités.
- **Renforcement de la crédibilité et de la valeur perçue :** combiner la couverture rigoureuse de **Nessus** (infrastructure), la finesse applicative de **Burp Suite** (web), la **validation experte de l'auditeur** et l'**ancrage ANSSI** démontre au client que la mission repose sur une méthode professionnelle, reproductible et conforme à l'état de l'art.

<div class="question-break" aria-hidden="true"></div>

## Recommandations priorisées

Pour déployer efficacement cette standardisation au sein de l'entreprise de services informatiques sans perturber les missions en cours, le chantier est structuré en trois niveaux de priorité.

### Priorité 1 — Fondations documentaires (0 à 30 jours)

| Action recommandée | Responsable | Bénéfice attendu |
|--------------------|-------------|------------------|
| **Créer un kit unique de modèles officiels** (fiche de préparation, check-list de pré-audit, fiche de vulnérabilité, trame de rapport final à double lecture) stocké dans un référentiel centralisé. | Direction technique / Référent audit | Supprime immédiatement l'hétérogénéité de format et de niveau de détail entre auditeurs. |
| **Instaurer un système d'identifiants uniques** (`VULN-XX → RISQUE-XX → RECO-XX`) et une table de traçabilité obligatoire dans chaque rapport. | Référent audit | Résout définitivement le manque de traçabilité entre constats, risques et recommandations. |
| **Rendre obligatoire la check-list de pré-audit (Go / No-Go)** et la fiche de préparation signée avant tout démarrage technique. | Chefs de mission | Sécurise juridiquement les missions et réduit les blocages opérationnels chez les clients. |

### Priorité 2 — Outillage, ANSSI et contrôle qualité (1 à 3 mois)

| Action recommandée | Responsable | Bénéfice attendu |
|--------------------|-------------|------------------|
| **Intégrer un catalogue interne de constats types reliés aux guides ANSSI** (hygiène informatique, administration sécurisée, architecture) dans le modèle de fiche de vulnérabilité. | Équipe d'audit | Accélère la rédaction tout en garantissant l'objectivité et l'alignement ANSSI de chaque recommandation. |
| **Formaliser la procédure d'exploitation des outils (Nessus et Burp Suite)** : interdiction des exports bruts non qualifiés, règles strictes de masquage des données sensibles ou personnelles dans les preuves et structuration des captures. | Lead technique audit | Renforce la fiabilité des preuves techniques, évite toute fuite d'information dans le rapport et améliore la lisibilité des livrables. |
| **Mettre en place une relecture qualité systématique par un pair** avant envoi au client (vérification de la clarté de la synthèse managériale, de la hiérarchisation et de la traçabilité). | Direction technique | Garantit un niveau de qualité homogène, en particulier pour les décideurs non techniques. |

### Priorité 3 — Industrialisation et amélioration continue (3 à 6 mois)

| Action recommandée | Responsable | Bénéfice attendu |
|--------------------|-------------|------------------|
| **Former l'ensemble des auditeurs au guide de rédaction** et à la restitution orale pédagogique auprès des PME et collectivités. | Direction / Management | Assure l'adoption durable des standards et améliore la valeur perçue lors des soutenances clients. |
| **Recueillir systématiquement le retour client** (compréhension du rapport, facilité de mise en œuvre du plan d'action) pour faire évoluer les modèles semestriellement. | Direction commerciale & technique | Inscrit la qualité des livrables dans une boucle d'amélioration continue et fidélise les clients. |

### Synthèse de conclusion

La maîtrise technique d'un audit ne produit sa pleine valeur que si ses **documents et livrables** sont à la hauteur de l'expertise déployée sur le terrain. En standardisant toute la chaîne documentaire — de la **fiche de préparation** et de la **check-list de pré-audit** jusqu'au **rapport final à double lecture** —, en assurant une **traçabilité rigoureuse** entre constats, risques et recommandations, et en articulant **Nessus, Burp Suite et les bonnes pratiques de l'ANSSI**, l'entreprise professionnalise durablement ses prestations et offre aux PME et collectivités un véritable outil de pilotage de leur cybersécurité.
