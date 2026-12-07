# Méthodologie d'Audit

**Livrable :** MINI CAS 1  
**Chapitres couverts :** 1  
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

Une entreprise de services numériques (ESN) de taille moyenne héberge plusieurs applications web métiers accessibles depuis Internet. Ces applications traitent des données sensibles liées à ses clients professionnels.

Par suite d'une croissance rapide et à l'augmentation des incidents de sécurité signalés dans son secteur, la direction souhaite lancer un audit technique de sécurité afin d'évaluer le niveau réel de protection de son système d'information.

L'audit sera réalisé par un prestataire externe. L'entreprise dispose d'une équipe informatique interne, mais ne possède pas de démarche d'audit formalisée. La direction attend des résultats exploitables, priorisés et alignés avec les bonnes pratiques reconnues.

### Tâches à réaliser

1. **Identifier les objectifs principaux de l'audit technique de sécurité dans ce contexte.**  
   Préciser les enjeux techniques et organisationnels.
2. **Déterminer le type d'audit le plus adapté à la situation.**  
   Justifier le choix (interne, externe, conformité).
3. **Proposer un périmètre d'audit cohérent et réaliste.**  
   Indiquer les éléments inclus et exclus du périmètre.
4. **Choisir la ou les méthodes d'audit à mettre en œuvre.**  
   Expliquer le raisonnement (boîte noire, grise, blanche).
5. **Décrire les grandes lignes de la planification et de la communication avec les parties prenantes.**  
   Préciser les points clés à sécuriser avant le lancement de l'audit.

### Livrable attendu

- Une page de garde (nom de l'école, nom du cours, nom du professeur, noms des membres du groupe).
- Une page reprenant l'énoncé du mini-cas.
- Une page de synthèse présentant le contexte, les objectifs et les choix retenus.
- Le détail des analyses et raisonnements (type d'audit, périmètre, méthodes, planification et communication).
- Des recommandations priorisées pour la préparation de l'audit.
- Des schémas illustrant les analyses et des pages numérotées.

<div class="question-break" aria-hidden="true"></div>

## Synthèse exécutive

L'ESN cumule quatre facteurs de risque : une **surface web exposée sur Internet**, le traitement de **données clients sensibles** (enjeu contractuel et RGPD), une **croissance rapide** (dette de sécurité) et l'**absence de démarche d'audit formalisée**. La préparation vise à cadrer un premier audit externe maîtrisé, juridiquement sécurisé et directement actionnable.

| Axe | Choix retenu | Justification |
|-----|--------------|---------------|
| **Objectif** | Mesurer le niveau réel de protection des applications exposées et prioriser les actions | Passer d'une sécurité subie à une gouvernance factuelle, alignée ANSSI / ISO 27001. |
| **Type d'audit** | **Audit technique externe** avec **volet conformité ciblé** (ANSSI, RGPD, ISO 27002) et support IT interne | Indépendance, objectivité et expertise spécialisée ; l'équipe interne aide sans être juge et partie. |
| **Périmètre** | **Inclus :** apps web métiers, API, authentification, serveurs/BDD, WAF/pare-feu, logs. **Exclus :** SI clients, infra mutualisée, phishing, DoS, bureautique, physique. | Concentre le budget sur les actifs critiques exposés sans impact tiers ; exclusions tracées pour une phase 2. |
| **Méthodes** | **Boîte grise** (principale), complétée par **boîte noire** (reconnaissance) et **boîte blanche ciblée** (configs, code sensible, logs) | Meilleur compromis couverture / coût / délai : détecte les actifs oubliés, teste l'isolation clients et les fondations. |
| **Planification** | **7 semaines** en 5 phases ; tests intrusifs en préproduction ou hors heures ouvrées | Maîtrise du risque d'indisponibilité de la production et jalons de validation clairs. |
| **Communication** | Kick-off, point hebdomadaire, canal d'urgence pour faille critique, double restitution (technique puis direction) | Discours adapté à chaque public et réaction immédiate en cas d'alerte critique. |

> **Conditions bloquantes avant lancement :** (1) signature de la convention d'audit (périmètre, méthodes, plages horaires, NDA, responsabilité), (2) autorisation écrite de l'hébergeur, (3) sauvegardes récentes testées et procédure d'arrêt d'urgence des tests.

## Réponses aux tâches

### 1. Objectifs principaux de l'audit et enjeux associés

Dans le contexte d'une ESN en forte croissance exposant des applications métiers critiques sur Internet, l'audit technique de sécurité ne doit pas se limiter à un scan automatisé produisant une liste brute de failles. Il doit fournir une **évaluation approfondie, factuelle et contextualisée** du niveau réel de protection du système d'information, afin de permettre à la direction d'arbitrer ses investissements sécurité sur la base de risques qualifiés.

![Objectifs de l'audit et enjeux associés](images/schema-mini-cas-1-objectifs.png)
*Schéma 1 — Articulation entre objectifs techniques, enjeux organisationnels et livrables attendus.*

#### Objectifs opérationnels de l'audit

1. **Cartographier et évaluer la surface d'attaque exposée sur Internet :** recenser les applications, API, ports et services réellement accessibles depuis l'extérieur, y compris les actifs déployés rapidement durant la croissance.
2. **Identifier les vulnérabilités réellement exploitables :** dépasser les faux positifs des outils automatisés pour vérifier l'exploitabilité concrète (injections, contournement d'authentification, défauts de contrôle d'accès, mauvaise configuration TLS ou serveur).
3. **Vérifier l'efficacité réelle des mesures de protection en place :** contrôler le cloisonnement entre clients professionnels, le chiffrement des données sensibles, la gestion des comptes et des privilèges, ainsi que la capacité à détecter une attaque via la journalisation.
4. **Mesurer le niveau de maturité technique par rapport aux bonnes pratiques reconnues :** confronter les pratiques actuelles aux recommandations de l'ANSSI (guide d'hygiène informatique, administration sécurisée), à l'OWASP pour le volet applicatif et aux mesures de la norme ISO/IEC 27002.
5. **Produire un plan d'action réaliste et priorisé :** livrer des recommandations classées selon le risque (impact métier × vraisemblance) et l'effort de mise en œuvre, directement exploitables par l'équipe informatique.

#### Enjeux techniques et organisationnels

| Dimension | Enjeux identifiés dans le contexte de l'ESN | Risque en l'absence d'audit cadré |
|-----------|----------------------------------------------|-----------------------------------|
| **Enjeux techniques** | Maîtrise de la dette de sécurité liée à la croissance rapide ; protection de la confidentialité et de l'intégrité des données clients ; garantie du cloisonnement logique (multi-tenant) entre clients ; robustesse de l'authentification et de la gestion des sessions ; maintien en condition de sécurité (correctifs, durcissement, logs). | Compromission d'une application web entraînant une fuite massive de données de plusieurs clients professionnels, ou rebond vers l'infrastructure interne de l'ESN. |
| **Enjeux organisationnels** | Préservation de la confiance des clients et de la réputation dans un secteur exposé ; mise en conformité réglementaire (RGPD : sécurité des traitements et notification de violation sous 72 h ; exigences clients liées à NIS2 / chaîne d'approvisionnement) ; structuration d'une première démarche d'audit reproductible ; montée en compétence de l'équipe IT interne au contact des auditeurs. | Perte de contrats majeurs, sanctions réglementaires, difficultés à répondre aux questionnaires sécurité des grands comptes et absence de pilotage durable de la cybersécurité. |

---

### 2. Détermination et justification du type d'audit le plus adapté

On distingue trois grandes catégories d'audits techniques : l'**audit interne**, l'**audit externe** et l'**audit de conformité**. Ces approches ne sont pas exclusives : elles peuvent se compléter selon le contexte et la maturité de l'organisation.

#### Analyse comparative des types d'audits

| Type d'audit | Pertinence dans ce contexte | Limites si utilisé seul | Décision |
|--------------|-----------------------------|-------------------------|----------|
| **Audit interne** | L'équipe informatique connaît finement l'architecture, les applications et les contraintes de production. | Absence de démarche formalisée, risque de manque d'indépendance (« juge et partie »), expertise pentest potentiellement insuffisante, faible valeur probante vis-à-vis des clients. | **Non retenu comme mode principal**, mais l'équipe IT est associée en support et en transfert de compétences. |
| **Audit externe** | Apporte un regard indépendant, objectif et factuel ; mobilise des spécialistes rompus aux tests d'intrusion et aux référentiels reconnus ; rassure la direction et les clients professionnels. | Coût supérieur et temps d'appropriation du contexte SI nécessaire lors du cadrage. | **Retenu comme axe principal** (conforme à la décision de la direction). |
| **Audit de conformité** | Permet de situer l'entreprise face aux obligations du **RGPD**, aux recommandations de l'**ANSSI** et aux exigences **ISO/IEC 27001 / 27002** (et indirectement NIS2 via les clients). | Un pur audit documentaire de conformité ne démontre pas la résistance technique réelle face à un attaquant déterminé. | **Retenu en volet complémentaire ciblé** (alignement des constats et recommandations sur les référentiels). |

#### Choix recommandé : un audit technique externe enrichi d'un cadrage référentiel

Le choix le plus pertinent est un **audit technique externe** (centré sur l'évaluation réelle de la sécurité des applications et de leur socle d'hébergement), **aligné sur des référentiels reconnus** (guide d'hygiène informatique de l'ANSSI, OWASP ASVS/Top 10, mesures techniques de l'ISO/IEC 27002 et exigences de sécurité du RGPD).

Ce positionnement répond directement aux quatre attentes de l'énoncé :

- **Indépendance et crédibilité :** un prestataire externe qualifié (idéalement qualifié PASSI par l'ANSSI si le budget le permet) fournit un constat impartial opposable en comité de direction et valorisable auprès des clients professionnels.
- **Évaluation du niveau réel de protection :** contrairement à un audit purement normatif, l'approche technique vérifie concrètement si les défenses résistent à des scénarios d'attaque réalistes.
- **Structuration progressive :** en associant l'équipe IT interne à la préparation, au suivi et à la restitution technique, cet audit sert de **socle méthodologique** pour instaurer une démarche pérenne (audits internes de contrôle périodiques par la suite).

---

### 3. Définition d'un périmètre d'audit cohérent et réaliste

Le périmètre définit précisément **ce qui est audité et ce qui ne l'est pas**. Il s'agit d'un élément critique sur le plan **technique** (concentrer l'effort sur les risques majeurs), **budgétaire** (éviter la dispersion) et **juridique** (tout test hors périmètre expose à des poursuites au titre des atteintes aux STAD, articles 323-1 et suivants du Code pénal).

![Périmètre proposé](images/schema-mini-cas-1-perimetre.png)
*Schéma 2 — Délimitation du périmètre : actifs inclus, inclusions sous conditions et exclusions tracées.*

#### Éléments inclus, sous conditions et exclus

| Catégorie | Éléments concernés | Justification |
|-----------|-------------------|---------------|
| **Inclus** | Applications web métiers exposées sur Internet (liste nominative des URL et versions) ; API et services web associés ; mécanismes d'authentification, gestion des comptes, rôles et sessions ; plages d'adresses IP et noms de domaine publics détenus par l'ESN ; serveurs web/applicatifs et bases de données hébergeant les données sensibles ; équipements de filtrage frontal (pare-feu, WAF, reverse proxy) ; mécanismes de journalisation et de traçabilité. | Cœur de la surface d'attaque exposée et des actifs manipulant les données sensibles des clients professionnels. |
| **Sous conditions** | Environnement de préproduction (à condition qu'il soit un miroir fidèle de la production) ; annuaire / Active Directory (limité aux comptes techniques et d'administration utilisés par les applications auditées) ; ressources cloud/hébergées (sous réserve de l'accord écrit préalable de l'hébergeur). | Permet d'exécuter les tests les plus intrusifs sans risque sur la production, tout en respectant les contrats tiers. |
| **Exclus** | Systèmes d'information des clients et partenaires ; infrastructure mutualisée de l'hébergeur (hyperviseurs, réseau opérateur hors locataire ESN) ; tests d'ingénierie sociale (phishing, vishing) ; tests de déni de service (DoS/DDoS) ; postes de travail, Wi-Fi interne et SI bureautique ; sécurité physique des locaux. | Risque juridique (systèmes tiers), risque opérationnel inacceptable (indisponibilité en DoS) ou éloignement par rapport à la priorité immédiate (surface web exposée). |

#### Formalisation et approche phasée

Le périmètre doit faire l'objet d'une **annexe technique signée** listant sans ambiguïté les noms de domaine, adresses IP, environnements et comptes concernés. Les éléments exclus ne sont pas abandonnés : ils sont **formellement documentés** pour alimenter une **phase 2 ultérieure** (audit du SI interne / Active Directory, campagne de sensibilisation et phishing, revue de sécurité physique) une fois les vulnérabilités critiques de la surface exposée corrigées.

---

### 4. Choix des méthodes d'audit et raisonnement

Le choix méthodologique conditionne directement la profondeur des constats, le réalisme des scénarios et l'efficience du budget. Dans le contexte d'une ESN qui réalise son premier audit formalisé et souhaite des résultats exploitables et priorisés, une **méthode unique serait sous-optimale** : une approche purement boîte noire risquerait de manquer des failles critiques derrière l'authentification, tandis qu'une approche purement boîte blanche consommerait un budget important sans mesurer l'exposition réelle depuis Internet.

![Méthodes d'audit retenues](images/schema-mini-cas-1-methodes.png)
*Schéma 3 — Combinaison des approches boîte noire, boîte grise (principale) et boîte blanche ciblée.*

#### Comparaison et articulation des trois approches

| Approche | Connaissance fournie | Rôle dans cet audit | Apport spécifique | Limites maîtrisées par la combinaison |
|----------|----------------------|---------------------|-------------------|---------------------------------------|
| **Boîte noire** | Aucune information préalable (uniquement le périmètre IP/domaines). | **Complément amont** (reconnaissance externe). | Simule un attaquant externe opportuniste ; révèle la surface réellement visible, les sous-domaines ou services « oubliés » lors de la croissance rapide et les fuites d'informations publiques. | Ne permet pas d'explorer les fonctionnalités métiers authentifiées ni d'analyser les configurations internes. |
| **Boîte grise** | Connaissance partielle : documentation d'architecture synthétique, comptes de test par rôle (utilisateur client, administrateur client, support). | **Méthode principale** (cœur des tests applicatifs). | Reproduit le scénario le plus critique pour une ESN : un client malveillant ou un compte compromis tentant d'accéder aux données d'un autre client (défaut d'isolation multi-tenant, élévation de privilèges, failles OWASP). Meilleur compromis profondeur / délai / budget. | Dépend de la qualité des comptes de test fournis ; ne détecte pas toujours une mauvaise pratique enfouie dans la configuration serveur. |
| **Boîte blanche** | Connaissance complète sur des composants précis : fichiers de configuration, règles WAF/pare-feu, journaux, extraits de code critiques. | **Complément ciblé** (revue de fondations). | Permet de vérifier ce qu'un test intrusif ne voit pas toujours : durcissement système, politique de mots de passe, gestion des secrets, chiffrement en base, complétude des logs et alignement avec les guides ANSSI. | Limitée aux composants les plus sensibles pour contenir la charge et le coût. |

#### Méthodes complémentaires intégrées

En appui de ce socle, quatre techniques complémentaires sont mobilisées de manière cohérente :

1. **Tests d'intrusion applicatifs ciblés** (référentiel OWASP) en boîte grise sur les applications métiers et leurs API.
2. **Revue de configuration** des serveurs web, bases de données, pare-feu et WAF en boîte blanche ciblée.
3. **Analyse de code ciblée** uniquement sur les modules critiques (authentification, contrôle d'accès, gestion des fichiers et des paiements/données sensibles).
4. **Analyse des journaux et de la traçabilité** pour vérifier si les tentatives d'intrusion menées durant l'audit sont effectivement détectées et enregistrées.

---

### 5. Planification, communication et points clés à sécuriser avant lancement

#### Grandes lignes de la planification

L'audit suit la démarche séquentielle en **5 étapes** présentée dans le schéma ci-dessous, étalée à titre indicatif sur **7 semaines** (durée à ajuster selon le nombre exact d'applications retenues lors du cadrage) :

![Planification indicative de l'audit](images/schema-mini-cas-1-planning.png)
*Schéma 4 — Calendrier indicatif en 7 semaines, jalons de validation et articulation des phases techniques.*

- **Semaines 1–2 — Préparation et cadrage :** validation des objectifs, signature de la convention d'audit, obtention des autorisations (direction, hébergeur), définition des plages horaires autorisées et **réunion de lancement (kick-off)**.
- **Semaines 2–3 — Collecte d'informations :** remise des schémas d'architecture, inventaire des flux, création des comptes de test dédiés et vérification de l'environnement de préproduction.
- **Semaines 3–5 — Analyse et tests techniques :** reconnaissance externe en boîte noire (S3), tests d'intrusion applicatifs en boîte grise (S3–S5), puis revue de configuration, de code sensible et de logs en boîte blanche ciblée (S4–S5). Les tests potentiellement perturbateurs sont conduits en préproduction ou sur des plages horaires validées hors pics métiers (ex. 20 h – 6 h).
- **Semaines 6–7 — Analyse des résultats et rédaction :** qualification des vulnérabilités, suppression des faux positifs, cotation des risques (impact × vraisemblance), alignement ANSSI / ISO 27002 / RGPD et rédaction du rapport détaillé + synthèse exécutive.
- **Semaine 7 — Restitution :** double restitution (technique avec l'équipe IT, puis managériale avec la direction) suivie de la validation du plan de remédiation.

#### Dispositif de communication avec les parties prenantes

Une communication structurée évite les incompréhensions, rassure les équipes opérationnelles (qui ne doivent pas percevoir l'audit comme un contrôle sanction) et garantit une réactivité immédiate en cas de découverte critique.

![Parties prenantes et dispositif de communication](images/schema-mini-cas-1-parties-prenantes.png)
*Schéma 5 — Cartographie des parties prenantes, rôles et rituels de communication avant, pendant et après l'audit.*

| Parties prenantes | Attentes principales | Supports et fréquence de communication |
|-------------------|----------------------|----------------------------------------|
| **Direction générale** (commanditaire) | Vision claire du niveau de risque, impacts métiers/clients, arbitrages budgétaires. | Réunion de lancement (validation du cadrage) ; synthèse exécutive et restitution finale orientée risques et priorités. |
| **DSI / référent sécurité** (point focal client) | Pilotage opérationnel, respect du planning et du périmètre, gestion des imprévus. | Point d'avancement hebdomadaire (15–30 min) ; canal chiffré direct et numéro d'astreinte pour alerte immédiate. |
| **Équipes IT et développement** | Compréhension des constats techniques, absence d'effet de bord sur la production, montée en compétence. | Participation au kick-off ; notification des plages de tests ; restitution technique détaillée avec preuves de concept et pistes de correction. |
| **Prestataire d'audit externe** | Accès fiables, réactivité sur les questions d'architecture, sécurité juridique. | Convention d'audit ; échanges sécurisés (chiffrement des rapports et identifiants) ; remontée sans délai de toute faille critique. |
| **Hébergeur / fournisseurs tiers** | Respect des conditions d'utilisation et prévention des fausses alertes SOC. | Notification préalable et autorisation écrite avant le démarrage des tests (IP sources des auditeurs, dates et heures). |

#### Points clés à sécuriser avant le lancement de l'audit

Avant qu'un seul paquet de test ne soit émis, quatre catégories de verrous doivent être formellement sécurisées :

1. **Cadre juridique et contractuel :** signature de la **convention d'audit** (autorisation expresse de test couvrant les articles 323-1 et suivants du Code pénal, périmètre nominatif, méthodes autorisées et interdites, plages horaires, clauses de confidentialité / NDA, modalités de destruction des données collectées en fin de mission, assurance responsabilité civile professionnelle du prestataire).
2. **Autorisations des tiers :** obtention de l'**accord écrit de l'hébergeur** (ou validation de la politique de pentest du fournisseur cloud) et vérification qu'aucune donnée réelle de client tiers ne sera altérée ni exfiltrée hors du cadre strictement nécessaire à la preuve de concept.
3. **Continuité d'activité et sécurité opérationnelle :** vérification de **sauvegardes récentes et testées** (plan de retour arrière) avant les tests, définition d'une **procédure d'arrêt d'urgence** (qui peut stopper les tests, sous quel délai, par quel numéro), fourniture de **comptes de test dédiés** et mise en liste blanche ou coordination avec la supervision (SOC/SIEM) si l'objectif n'est pas de tester la détection en aveugle.
4. **Sécurité des échanges documentaires :** mise en place d'un **canal chiffré** pour transférer les schémas d'architecture, identifiants de test et rapports d'audit (ces documents constituent une feuille de route critique en cas de fuite).

<div class="question-break" aria-hidden="true"></div>

## Recommandations priorisées

Afin que l'ESN puisse lancer cet audit dans des conditions maîtrisées et en tirer un bénéfice durable, les actions préparatoires sont classées en trois niveaux de priorité.

### Priorité 1 — Actions critiques (bloquantes avant lancement)

| Action recommandée | Responsable | Échéance | Bénéfice attendu |
|--------------------|-------------|----------|------------------|
| **Formaliser et signer la convention d'audit** (périmètre IP/URL exact, méthodes autorisées/exclues, plages horaires, NDA, responsabilité, procédure d'arrêt d'urgence). | Direction + DSI + Prestataire | S1–S2 | Sécurisation juridique complète et suppression de toute ambiguïté sur la portée des tests. |
| **Obtenir l'autorisation écrite de l'hébergeur** et communiquer les IP sources des auditeurs ainsi que le calendrier des tests. | DSI / Équipe infra | S1–S2 | Évite tout blocage de compte hébergeur, fausse alerte SOC ou litige contractuel. |
| **Vérifier les sauvegardes et le plan de retour arrière** ; privilégier une préproduction miroir pour les tests intrusifs. | Équipe IT / Ops | S2 (veille des tests) | Protège la disponibilité de la production et l'intégrité des données clients. |

### Priorité 2 — Actions structurantes (qualité de l'audit)

| Action recommandée | Responsable | Échéance | Bénéfice attendu |
|--------------------|-------------|----------|------------------|
| **Préparer le dossier d'entrée et les comptes de test dédiés** (cartographie des apps/API, flux, comptes par rôle) sur un canal chiffré. | DSI + Équipe dev/IT | S2 | Maximise le temps utile des auditeurs sur les failles métiers critiques (boîte grise). |
| **Nommer un point focal unique et organiser le kick-off** en fixant la règle d'alerte immédiate en cas de faille critique. | Direction + DSI | S2 | Assure un pilotage fluide, l'adhésion des équipes et une réaction rapide aux vulnérabilités critiques. |
| **Définir la grille de priorisation des constats** dès le cadrage (CVSS + impact métier/données clients + alignement ANSSI / ISO 27002 / RGPD). | DSI + Prestataire | S1–S2 | Garantit un rapport final directement exploitable par la direction et l'équipe IT. |

### Priorité 3 — Capitalisation post-audit

| Action recommandée | Responsable | Échéance | Bénéfice attendu |
|--------------------|-------------|----------|------------------|
| **Formaliser une démarche d'audit pérenne** (fiche de préparation, check-list pré-audit, suivi de remédiation) et planifier un **contre-audit** des correctifs critiques. | DSI / Référent sécurité | M+3 à M+6 | Comble l'absence initiale de démarche formalisée et ancre l'amélioration continue. |
| **Programmer une phase 2** sur les éléments exclus (SI interne / Active Directory, postes de travail, sensibilisation phishing ANSSI). | Direction + DSI | Année N+1 | Étend progressivement la couverture de sécurité à l'ensemble du SI de l'ESN. |

### Synthèse de conclusion

La réussite de ce premier audit technique repose avant tout sur la rigueur de sa préparation. En combinant un **audit technique externe indépendant** aligné sur les référentiels reconnus (ANSSI, OWASP, ISO/IEC 27002, RGPD), un **périmètre réaliste centré sur les applications web exposées**, une **approche méthodologique hybride dominée par la boîte grise** et un **cadrage juridique et opérationnel verrouillé**, l'ESN se donne les moyens d'obtenir un diagnostic fiable et de poser les fondations d'une gouvernance durable de la cybersécurité.
