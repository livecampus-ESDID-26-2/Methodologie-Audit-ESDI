# Méthodologie d'Audit

## Chapitre 2 – Exécution de l'audit technique

### Objectifs

- Comprendre les enjeux et les objectifs de la phase d'exécution d'un audit technique de sécurité.
- Maîtriser les méthodes de collecte d'informations nécessaires à l'audit.
- Distinguer les techniques de reconnaissance passives et actives.
- Savoir cartographier un réseau et des systèmes d'information.
- Comprendre les principes d'analyse des vulnérabilités.
- Appréhender les tests d'exploitation des vulnérabilités et leurs limites.
- Structurer et formaliser la documentation des constatations techniques.

### En résumé

La phase d'exécution constitue le **cœur opérationnel** de l'audit technique de sécurité. Elle regroupe l'ensemble des actions permettant de collecter des informations, d'analyser les systèmes, d'identifier les vulnérabilités et d'en évaluer l'exploitabilité.

Les résultats produits lors de l'exécution conditionnent directement la qualité de l'analyse des risques et la pertinence des recommandations formulées à l'issue de l'audit.

### A – Collecte des informations

La collecte des informations constitue le **point de départ opérationnel** de l'exécution de l'audit technique.

Les sources d'information peuvent être multiples :

- Documentation technique existante (architectures, schémas, procédures).
- Entretiens avec les équipes techniques et responsables des systèmes.
- Analyse des configurations des systèmes, applications et équipements réseau.
- Observation directe des services exposés et des comportements des systèmes.

La collecte doit être **rigoureuse, structurée et strictement conforme au périmètre défini**.

### B – Techniques de reconnaissance : passives et actives

#### Reconnaissance passive

La reconnaissance passive consiste à collecter des informations **sans interaction directe** avec les systèmes ciblés. Elle repose sur l'analyse de données accessibles publiquement ou indirectement.

Ses caractéristiques principales sont :

- Absence d'impact sur les systèmes audités.
- Faible risque de détection.
- Vision globale mais parfois partielle de l'environnement.

#### Reconnaissance active

La reconnaissance active implique des **interactions directes** avec les systèmes, telles que des requêtes réseau ou des interrogations de services.

Elle permet :

- D'identifier précisément les services exposés.
- De détecter des versions logicielles et configurations.
- D'affiner la compréhension technique de l'environnement.

Ces deux approches sont **complémentaires** et doivent être utilisées de manière **maîtrisée, documentée et autorisée**.

### C – Cartographie du réseau et des systèmes

La cartographie vise à représenter de manière **structurée et intelligible** l'architecture du système d'information audité. Elle constitue un support fondamental pour l'analyse des vulnérabilités.

Elle permet d'identifier clairement :

- Les équipements réseau (routeurs, pare-feu, commutateurs).
- Les serveurs et services hébergés.
- Les relations entre les composants.
- Les flux de données internes et externes.
- Les points d'exposition vers l'extérieur.

Elle sert également de **support de communication et de justification** des constats dans le rapport final.

### D – Analyse des vulnérabilités

Les vulnérabilités peuvent concerner :

- Des erreurs ou insuffisances de configuration.
- Des logiciels obsolètes ou non corrigés.
- Des mécanismes d'authentification faibles.
- Des contrôles d'accès mal implémentés.
- Des failles applicatives connues ou spécifiques.

L'objectif est de **distinguer les vulnérabilités théoriques des risques réels**.

### E – Tests d'exploitation des vulnérabilités

Ces tests ont pour objectifs :

- Confirmer l'exploitabilité d'une vulnérabilité.
- Mesurer l'impact potentiel sur la confidentialité, l'intégrité et la disponibilité.
- Hiérarchiser les vulnérabilités selon leur gravité réelle.

Les tests d'exploitation doivent être **strictement encadrés** :

- Respect du périmètre autorisé.
- Absence de dégradation des systèmes.
- Interdiction de toute compromission durable.

Ils ne visent pas à démontrer une intrusion complète, mais à **évaluer le niveau de risque associé**.

### F – Documentation des constatations

Chaque constatation doit être :

- Claire, précise et factuelle.
- Appuyée par des preuves techniques.
- Localisée dans le périmètre audité.
- Associée à un niveau de gravité.

Une documentation de qualité permet :

- Une compréhension claire des problèmes identifiés.
- Une traçabilité des analyses réalisées.
- Une exploitation efficace par les équipes techniques.

Elle garantit également la **crédibilité de l'audit** et la **valeur opérationnelle des recommandations** qui en découleront.

### En conclusion

La phase d'exécution de l'audit technique transforme les orientations définies lors de la préparation en analyses concrètes et mesurables.

Elle requiert une approche méthodique, un strict respect du périmètre et une expertise technique solide.

La qualité des résultats produits dépend directement de la rigueur appliquée à chaque étape, depuis la collecte des informations jusqu'à la documentation des constatations, conditionnant ainsi la valeur globale de l'audit.
