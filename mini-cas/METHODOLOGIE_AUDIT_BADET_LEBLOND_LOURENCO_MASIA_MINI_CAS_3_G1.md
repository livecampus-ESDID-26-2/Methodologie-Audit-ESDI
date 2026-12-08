# Méthodologie d'Audit

**Livrable :** MINI CAS 3  
**Chapitres couverts :** 3  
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

Une entreprise de services numériques (ESN) de taille intermédiaire exploite un système d'information supportant plusieurs applications métiers critiques, accessibles à la fois depuis le réseau interne et depuis Internet. Ces applications traitent des données sensibles, notamment des informations clients, contractuelles et financières.

À la suite de plusieurs alertes de sécurité dans son secteur d'activité et dans un contexte de renforcement des exigences réglementaires, la direction a mandaté un audit technique de sécurité externe. La phase d'exécution de l'audit a permis d'identifier un ensemble de constats hétérogènes : failles de configuration, services exposés inutilement, composants logiciels obsolètes, contrôles d'accès insuffisants et pratiques de sécurité inégales selon les équipes.

L'entreprise dispose de ressources techniques limitées et ne peut pas corriger l'ensemble des vulnérabilités simultanément.

Les conclusions de l'audit doivent être compréhensibles aussi bien par la direction que par les équipes techniques, et s'appuyer sur des référentiels reconnus, notamment les bonnes pratiques de l'ANSSI et les principes de la norme ISO 27001. Le rapport final devra servir de base au pilotage de la sécurité du système d'information pour les mois à venir.

### Tâches à réaliser

1. **Analyser les résultats issus de l'audit technique :** expliquer comment distinguer les vulnérabilités critiques des faiblesses mineures.
2. **Proposer une priorisation des risques identifiés :** justifier les critères retenus pour cette hiérarchisation.
3. **Mettre en relation les constats de l'audit avec les bonnes pratiques de l'ANSSI :** expliquer l'intérêt de cette corrélation.
4. **Formuler des recommandations adaptées au contexte de l'entreprise :** préciser les caractéristiques attendues de ces recommandations.
5. **Proposer des mesures correctives et décrire les éléments à intégrer dans le rapport final d'audit :** indiquer les points clés à formaliser pour la direction et les équipes techniques.

### Livrable attendu

- Une page de garde (école, cours, professeur, membres du groupe) et une page reprenant l'énoncé du mini-cas.
- Une page de synthèse présentant l'analyse des résultats et les risques majeurs.
- Le détail de la priorisation, des recommandations formulées et des mesures correctives exploitables.
- Des schémas illustrant les analyses et des pages numérotées.

<div class="question-break" aria-hidden="true"></div>

## Synthèse exécutive

À l'issue de la phase d'exécution, l'audit externe met en évidence **cinq familles de constats hétérogènes** touchant des applications métiers critiques exposées sur Internet et manipulant des **données clients, contractuelles et financières**. Compte tenu des **ressources techniques limitées**, l'enjeu n'est pas de tout corriger simultanément, mais de transformer ces constats bruts en une **feuille de route hiérarchisée**, alignée sur l'**ANSSI** et l'**ISO/IEC 27001**, et directement pilotable par la direction comme par les équipes techniques.

| Risque majeur identifié | Exposition & impact | Niveau de priorité | Réponse opérationnelle retenue |
|-------------------------|---------------------|--------------------|--------------------------------|
| **R1 · Composants logiciels obsolètes exposés** | Surface Internet · exécution de code / fuite de données | **Critique (P1)** | Correctifs d'urgence sur l'exposé (0–15 j), puis politique de maintien en condition de sécurité. |
| **R2 · Contrôles d'accès insuffisants** | Interne & Internet · accès non autorisé aux données clients/financières | **Critique (P1)** | Activation MFA admin, révocation des droits excessifs, revue des rôles (principe du moindre privilège). |
| **R4 · Failles de configuration critiques** | Surface Internet · compromission directe de serveurs ou sessions | **Critique (P1)** | Durcissement prioritaire (TLS, WAF, comptes par défaut) sur les applications métiers exposées. |
| **R3 · Services exposés inutilement** | Surface Internet · élargissement évitable de la surface d'attaque | **Élevé (P2)** | Fermeture immédiate des ports/services non requis et renforcement du filtrage en DMZ. |
| **R5 · Pratiques de sécurité inégales entre équipes** | Transverse · réapparition récurrente des failles | **Modéré / Structurant (P3)** | Socle commun de procédures, sensibilisation ciblée et gouvernance inspirée ISO 27001. |

> **Principe de pilotage retenu :** concentrer les efforts des **15 premiers jours** sur les actions à fort impact et faible effort (*quick wins* : fermeture des services exposés, MFA admin, correctifs critiques), puis résorber la dette technique et harmoniser les pratiques sur **3 à 6 mois** via un tableau de bord commun Direction / IT.

## Réponses aux tâches

### 1. Analyse des résultats issus de l'audit technique

L'analyse des résultats consiste à exploiter l'ensemble des constatations techniques collectées durant l'exécution afin d'en comprendre la **portée réelle**. Elle constitue le point de bascule entre des données brutes (résultats de scans, preuves d'exploitation, revues de configuration) et une vision intelligible des risques pesant sur l'ESN.

![Démarche d'analyse des résultats d'audit](images/schema-mini-cas-3-analyse.png)
*Schéma 1 — Traitement des constats hétérogènes : de la qualification technique et métier à la distinction entre vulnérabilités critiques et faiblesses mineures.*

#### Méthode d'exploitation des constats

Pour éviter des conclusions déconnectées de la réalité opérationnelle, l'analyse repose sur quatre opérations complémentaires :

1. **Dédoublonner et éliminer les faux positifs :** consolider les constats issus des différents tests afin d'isoler uniquement les vulnérabilités réellement exploitables dans l'environnement de l'ESN.
2. **Reconstituer les scénarios d'attaque et les chaînes d'exploitation :** mettre en évidence les liens entre plusieurs faiblesses. Par exemple, un *service exposé inutilement* combiné à un *composant obsolète* et à un *contrôle d'accès insuffisant* peut permettre à un attaquant externe d'accéder directement aux données financières des clients.
3. **Identifier les causes profondes :** au-delà du symptôme technique (une bibliothèque non mise à jour ou un serveur mal configuré), repérer la cause organisationnelle sous-jacente — ici, l'absence de processus industrialisé de gestion des correctifs et des *pratiques de sécurité inégales selon les équipes*.
4. **Contextualiser selon les enjeux métiers :** évaluer chaque constat au regard de la sensibilité des actifs concernés (données clients, contractuelles et financières, obligations réglementaires).

#### Distinguer les vulnérabilités critiques des faiblesses mineures

| Critère de distinction | Vulnérabilité critique | Faiblesse mineure |
|------------------------|------------------------|-------------------|
| **Exploitabilité réelle** | Exploitable directement (exploit public connu, peu ou pas de prérequis) ou par enchaînement simple. | Exploitation complexe, théorique ou soumise à des conditions rares (accès préalable déjà élevé). |
| **Exposition de l'actif** | Accessible directement depuis Internet ou sur un point d'entrée partagé. | Cantonnée au réseau interne segmenté ou derrière plusieurs barrières de filtrage. |
| **Sensibilité des données / actifs** | Touche une application métier critique ou des données clients, contractuelles ou financières. | Affecte un composant secondaire sans données sensibles ni chemin de rebond critique. |
| **Impact DIC & réglementaire** | Fuite massive de données (RGPD), altération financière ou arrêt prolongé d'un service client. | Impact marginal, sans conséquence significative sur la confidentialité, l'intégrité ou la disponibilité. |
| **Mesures compensatoires** | Absentes ou contournables (ex. WAF absent ou mal réglé, absence de MFA). | Présentes et efficaces, limitant fortement le risque résiduel. |

Cette grille évite de traiter sur un pied d'égalité une faille de durcissement isolée et une vulnérabilité directement exploitable depuis Internet sur une application manipulant des données financières.

---

### 2. Priorisation des risques identifiés

L'ESN disposant de **ressources techniques limitées**, il est impossible et contre-productif de lancer toutes les corrections simultanément. Une priorisation rigoureuse permet d'allouer en priorité le temps des équipes aux risques présentant la combinaison la plus défavorable entre **impact** et **vraisemblance**.

![Matrice de priorisation des risques identifiés](images/schema-mini-cas-3-matrice-risques.png)
*Schéma 2 — Positionnement des cinq familles de constats sur la matrice Impact métier / DIC × Exposition et facilité d'exploitation.*

#### Justification des cinq critères de hiérarchisation

1. **Criticité des actifs concernés :** les applications métiers qui traitent des informations clients, contractuelles et financières priment sur les composants annexes.
2. **Impact potentiel sur la triade DIC :** une atteinte à la **confidentialité** (fuite de données clients), à l'**intégrité** (modification de contrats ou de facturation) ou à la **disponibilité** (indisponibilité d'un service critique) pèse directement sur l'activité de l'ESN.
3. **Facilité d'exploitation de la vulnérabilité :** une faille exploitable sans authentification ou via un outil public connu est prioritaire sur une faille nécessitant une expertise avancée et un accès interne préalable.
4. **Niveau d'exposition du système :** tout défaut présent sur la **surface exposée à Internet** (composants obsolètes, services ouverts inutilement, erreurs de configuration frontales) expose l'entreprise à des attaques opportunistes automatisées en continu.
5. **Conséquences métiers, juridiques et financières :** le non-respect du RGPD (notification sous 72 h, sanctions), la violation de clauses de sécurité clients et l'atteinte à la réputation sectorielle amplifient la gravité des constats touchant les données sensibles.

#### Classement priorisé des risques de l'ESN

| Rang | Famille de constats | Niveau de risque | Justification de la priorité |
|------|---------------------|------------------|------------------------------|
| **1** | **R1 · Composants logiciels obsolètes exposés sur Internet** | **Critique** | Exploits publics fréquents, exposition permanente et accès potentiel aux serveurs hébergeant les données sensibles. |
| **2** | **R2 · Contrôles d'accès insuffisants** | **Critique** | Risque direct de compromission de compte, d'élévation de privilèges ou d'accès croisé aux données clients et financières. |
| **3** | **R4 · Failles de configuration critiques** | **Critique** | Peuvent annuler l'efficacité des protections en place (chiffrement faible, interfaces d'administration exposées, paramètres par défaut). |
| **4** | **R3 · Services exposés inutilement** | **Élevé** | Élargissent la surface d'attaque sans valeur métier ; souvent corrigibles rapidement par filtrage ou désactivation (*quick win*). |
| **5** | **R5 · Pratiques de sécurité inégales selon les équipes** | **Modéré (cause racine)** | Risque moins immédiat à court terme, mais facteur systémique qui fera réapparaître les failles R1 à R4 s'il n'est pas traité dans la durée. |

---

### 3. Corrélation des constats avec les bonnes pratiques de l'ANSSI et ISO 27001

Mettre en regard les constats techniques avec les publications de l'**ANSSI** (guide d'hygiène informatique, recommandations d'administration sécurisée, architecture réseau) et les mesures de la norme **ISO/IEC 27001 / 27002** transforme une liste de défauts techniques en un référentiel de gouvernance structuré.

![Corrélation des constats avec l'ANSSI et l'ISO 27001](images/schema-mini-cas-3-correlation-anssi-iso.png)
*Schéma 3 — Correspondance directe entre les cinq familles de constats de l'audit, les guides ANSSI et les mesures ISO/IEC 27001 / 27002.*

#### Intérêt stratégique et opérationnel de cette corrélation

1. **Justifier les constats de manière objective :** rattacher un écart (absence de MFA, composant non supporté, port inutilement ouvert) à une recommandation officielle de l'ANSSI ou à une mesure ISO 27002 supprime tout débat subjectif entre équipes sur la légitimité d'une correction.
2. **Évaluer le niveau de maturité global de l'ESN :** la corrélation montre immédiatement sur quels domaines l'organisation est en retard (maintien en condition de sécurité, gestion des accès, homogénéité des pratiques) et permet de suivre les progrès d'un audit à l'autre.
3. **Identifier précisément les écarts réglementaires et normatifs :** dans un contexte de renforcement réglementaire (RGPD, exigences clients liées à NIS2), l'alignement sur l'ANSSI et ISO 27001 facilite la démonstration de diligence et prépare une éventuelle démarche de certification SMSI.
4. **Créer un langage commun entre direction, auditeurs et équipes techniques :** les guides ANSSI traduisent les exigences en règles techniques concrètes pour les administrateurs et développeurs, tandis que l'ISO 27001 relie ces mêmes mesures au pilotage managérial et à la gestion des risques.
5. **Assurer la cohérence entre sécurité technique et organisationnelle :** corriger une configuration (technique) tout en harmonisant les procédures entre équipes (organisationnel) évite que les mêmes écarts ne se reproduisent quelques mois plus tard.

---

### 4. Formulation de recommandations adaptées au contexte de l'entreprise

Une recommandation d'audit ne doit pas être un copier-coller théorique de bonnes pratiques génériques : elle doit tenir compte de la **taille intermédiaire de l'ESN**, de l'**hétérogénéité actuelle des équipes** et de ses **ressources techniques limitées**.

![Feuille de route de remédiation adaptée aux ressources limitées](images/schema-mini-cas-3-plan-remediation.png)
*Schéma 4 — Échelonnement des recommandations en quatre vagues progressives pour maximiser la réduction du risque à ressources contraintes.*

#### Caractéristiques attendues d'une recommandation efficace

Chaque recommandation formulée dans le rapport doit respecter quatre exigences fondamentales :

- **Claire et compréhensible :** rédigée sans jargon superflu, avec un objectif sans ambiguïté pour l'équipe chargée de l'exécuter et un bénéfice lisible pour la direction.
- **Directement liée à un constat identifié :** chaque action répond à une vulnérabilité ou une cause profonde précisément documentée, afin d'éviter toute dispersion.
- **Priorisée selon le niveau de risque et le rapport coût/efficacité :** les actions combinant **fort impact sécurité** et **faible effort** (*quick wins*) sont lancées immédiatement avant les chantiers lourds de refonte.
- **Réaliste au regard des contraintes existantes :** découpée en lots compatibles avec la capacité de charge des équipes IT, en indiquant un responsable, une échéance réaliste et d'éventuelles mesures palliatives temporaires (ex. filtrage WAF ou restriction d'IP en attendant la migration d'un composant obsolète).

#### Adaptation concrète aux contraintes de l'ESN

Pour éviter l'essoufflement des équipes, les recommandations sont structurées en **quatre vagues progressives** :

- **Vague 1 (0–15 jours) — *Quick wins* critiques :** fermer les services exposés inutilement, appliquer les correctifs critiques sur la surface Internet, généraliser le MFA sur les comptes privilégiés et révoquer les accès inutiles.
- **Vague 2 (15–45 jours) — Sécurisation ciblée :** durcir les configurations critiques (TLS, serveurs web, WAF), resserrer les droits d'accès sur les bases clients et financières, et activer une journalisation exploitable.
- **Vague 3 (1–3 mois) — Remise à niveau technique :** planifier la mise à jour ou le remplacement des composants obsolètes, industrialiser le maintien en condition de sécurité (inventaire + veille + fenêtre mensuelle de correctifs) et publier un socle commun de durcissement.
- **Vague 4 (3–6 mois) — Gouvernance durable :** harmoniser les pratiques de développement et d'exploitation entre toutes les équipes, instaurer un comité de suivi sécurité mensuel avec indicateurs, et réaliser un contre-audit de vérification.

---

### 5. Mesures correctives et structure du rapport final d'audit

#### Mesures correctives concrètes par domaine

Les mesures correctives doivent être **proportionnées au niveau de risque** et **planifiées dans le temps** :

1. **Correction des configurations non sécurisées :** application de profils de durcissement (guides ANSSI), désactivation des protocoles et suites cryptographiques obsolètes, suppression des comptes par défaut, restriction des interfaces d'administration au réseau interne/VPN sécurisé et réglage fin du pare-feu et du WAF.
2. **Mise à jour ou remplacement des composants vulnérables :** déploiement immédiat des correctifs critiques sur les applications exposées, établissement d'un plan de décommissionnement ou de migration pour les briques en fin de vie, et mise en place de mesures compensatoires (isolation réseau, filtrage applicatif) pendant la période de transition.
3. **Renforcement de l'authentification et du contrôle d'accès :** déploiement de l'authentification multifacteur (MFA) sur tous les accès distants et privilégiés, application stricte du principe du moindre privilège, séparation des comptes d'administration et des comptes bureautiques, et revue trimestrielle des habilitations sur les données clients et financières.
4. **Amélioration des procédures internes :** création d'un référentiel interne commun de mise en production sécurisée (check-list pré-déploiement, revue de configuration), formalisation d'une procédure de gestion des vulnérabilités et sensibilisation ciblée des équipes techniques pour résorber les écarts de pratiques.

#### Éléments à intégrer dans le rapport final d'audit

Le rapport final constitue le **livrable principal** de la mission et l'outil de pilotage de la sécurité pour les mois à venir. Pour répondre aux attentes de publics aux niveaux techniques très différents, il doit être structuré en **double lecture** :

![Structure du rapport final d'audit à double lecture](images/schema-mini-cas-3-rapport-final.png)
*Schéma 5 — Organisation du rapport final : un tronc commun suivi d'un volet stratégique pour la direction et d'un dossier technique détaillé pour les équipes IT.*

| Destinataire | Points clés à formaliser dans le rapport final | Objectif opérationnel |
|--------------|------------------------------------------------|-----------------------|
| **Tronc commun** *(tous publics)* | Contexte de la mission, objectifs, périmètre exact (inclus/exclus), méthodologie suivie, limites éventuelles et référentiels utilisés (ANSSI, ISO 27001). | Garantir la transparence, la traçabilité et la portée exacte des conclusions. |
| **Direction générale** *(synthèse exécutive)* | Appréciation globale du niveau de maturité ; top des risques majeurs traduits en **impacts métiers, juridiques et financiers** ; matrice de priorisation ; feuille de route macro par vagues avec estimation d'effort/budget ; indicateurs de suivi (KPI) pour piloter l'avancement. | Permettre la prise de décision, l'arbitrage budgétaire et le pilotage stratégique dans la durée. |
| **Équipes techniques** *(dossier détaillé)* | Fiches de constats factuelles et structurées (identifiant, localisation exacte, gravité, cause profonde) ; **preuves techniques reproductibles** (captures, requêtes, extraits de configuration) ; scénarios d'attaque ; **mesures correctives détaillées** avec références ANSSI / ISO 27002 ; critères de validation pour le contre-audit. | Permettre aux administrateurs et développeurs de reproduire, corriger efficacement et valider la fermeture de chaque faille. |

<div class="question-break" aria-hidden="true"></div>

## Recommandations priorisées

Pour sécuriser rapidement les applications critiques tout en respectant la capacité de charge limitée de l'ESN, le plan d'action est organisé en trois niveaux de priorité.

### Priorité 1 — Actions critiques (0 à 30 jours)

| Mesure corrective | Référentiel | Responsable | Bénéfice attendu |
|-------------------|-------------|-------------|------------------|
| **Fermer les services exposés inutilement** et restreindre les interfaces d'administration au réseau interne sécurisé. | ANSSI Architecture · ISO A.8.20 / A.8.22 | Équipe infra / réseau | Réduction immédiate et à faible coût de la surface d'attaque exposée sur Internet. |
| **Appliquer les correctifs critiques** sur les composants exposés (ou poser un filtrage WAF temporaire si migration requise). | ANSSI Hygiène · ISO A.8.8 | Équipe IT / dev | Suppression des vecteurs d'intrusion directe exploitables sans prérequis. |
| **Généraliser le MFA sur les accès privilégiés et distants**, révoquer les droits excessifs et auditer les accès aux données clients/financières. | ANSSI Admin. sécurisée · ISO A.5.15 / A.8.2 | DSI / Admins | Protection immédiate des comptes sensibles et limitation du risque de fuite de données (RGPD). |

### Priorité 2 — Actions structurantes (1 à 3 mois)

| Mesure corrective | Référentiel | Responsable | Bénéfice attendu |
|-------------------|-------------|-------------|------------------|
| **Corriger les failles de configuration** (durcissement serveurs/bases, TLS moderne, suppression des comptes par défaut) et renforcer la journalisation. | ANSSI Hygiène · ISO A.8.9 / A.8.15 | Équipe IT / Ops | Élévation homogène du niveau de protection et capacité de détection des incidents. |
| **Planifier la sortie d'obsolescence** des composants en fin de vie et instaurer une fenêtre mensuelle de gestion des correctifs (MCS). | ANSSI Hygiène · ISO A.8.8 | DSI + Équipes dev/infra | Résorption durable de la dette technique sans blocage des projets métiers. |
| **Déployer un socle commun de mise en production sécurisée** (check-list de durcissement et revue de droits avant toute exposition Internet). | ANSSI · ISO A.8.25 | Responsable IT / Tech leads | Réduction des écarts de pratiques entre équipes dès les nouveaux déploiements. |

### Priorité 3 — Gouvernance et pérennisation (3 à 6 mois)

| Mesure corrective | Référentiel | Responsable | Bénéfice attendu |
|-------------------|-------------|-------------|------------------|
| **Mettre en place un comité de pilotage sécurité mensuel** basé sur le rapport final (taux de remédiation P1/P2, âge des vulnérabilités, couverture MFA). | ISO 27001 Clause 9 | Direction + DSI | Transformation du rapport d'audit en véritable outil de gouvernance continue. |
| **Réaliser un contre-audit ciblé** des constats critiques et élevés, accompagné d'actions de sensibilisation pour toutes les équipes techniques. | ANSSI · ISO A.6.3 | Prestataire externe + DSI | Validation objective des correctifs déployés et ancrage durable de la culture sécurité. |

### Synthèse de conclusion

Face à des constats techniques hétérogènes et à des ressources limitées, la valeur de cette phase d'analyse réside dans sa **capacité à hiérarchiser et à rendre l'action gouvernable**. En distinguant les vulnérabilités critiques des faiblesses mineures, en ancrant chaque recommandation dans les référentiels **ANSSI** et **ISO/IEC 27001**, et en livrant un **rapport final à double lecture** structuré par vagues de remédiation, l'ESN dispose d'une feuille de route réaliste pour réduire rapidement son exposition et piloter durablement la sécurité de son système d'information.
