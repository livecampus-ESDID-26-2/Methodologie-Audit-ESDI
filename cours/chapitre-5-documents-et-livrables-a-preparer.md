# Méthodologie d'Audit

## Chapitre 5 – Documents et livrables à préparer

### Objectifs

- Comprendre l'importance des documents et livrables dans un audit technique de sécurité.
- Identifier les principaux documents nécessaires à la préparation et à la conduite d'un audit.
- Structurer les livrables afin d'assurer leur lisibilité et leur exploitabilité.
- Comprendre le rôle des modèles et guides dans la professionnalisation des audits.
- Identifier et comprendre le fonctionnement des outils couramment utilisés pour la réalisation des audits techniques.

### En résumé

Les documents et livrables constituent la **colonne vertébrale** d'un audit technique de sécurité. Ils permettent d'encadrer la mission, d'assurer la traçabilité des actions réalisées, de structurer les constats et de transformer des analyses techniques en décisions exploitables.

Ce chapitre présente l'ensemble des documents indispensables à la préparation, à l'exécution et à la restitution d'un audit technique, ainsi que leur rôle dans la professionnalisation de la démarche d'audit.

### A – Fiches de préparation d'audit

Les fiches de préparation d'audit permettent de **cadrer formellement la mission** avant le lancement des travaux techniques. Elles servent de document de référence partagé entre l'auditeur et l'organisation auditée.

Elles contiennent notamment :

- Le contexte général de l'audit.
- Les objectifs poursuivis.
- Le périmètre technique et organisationnel.
- Les contraintes identifiées.
- Les méthodes d'audit retenues.
- Les interlocuteurs clés.

Ces fiches permettent de limiter les ambiguïtés, de sécuriser juridiquement la mission et de garantir un alignement clair entre attentes et travaux réalisés.

#### Exemple de fiche de préparation d'audit technique de sécurité

1. **Informations générales :** nom de l'organisation auditée, type d'organisation (entreprise, collectivité, établissement public, etc.), date de l'audit, auditeur / prestataire, contact principal côté organisation.
2. **Contexte de l'audit :** motif de l'audit (préventif, réglementaire, incident, certification, etc.), enjeux de sécurité identifiés, contraintes particulières (activité critique, disponibilité, délais).
3. **Objectifs de l'audit :** évaluer le niveau de sécurité technique du SI, identifier les vulnérabilités exploitables, mesurer l'exposition aux risques de cybersécurité, fournir des recommandations techniques priorisées.
4. **Périmètre de l'audit :**
   - *Inclus :* applications auditées, systèmes et serveurs concernés, équipements réseau concernés, environnements (production, préproduction, etc.).
   - *Exclus :* éléments explicitement hors audit.
5. **Méthodes d'audit retenues :** type d'audit (boîte noire, grise, blanche), techniques autorisées (scan, tests manuels, exploitation contrôlée), outils prévus (ex. Nessus, Burp Suite).
6. **Contraintes et règles à respecter :** plages horaires autorisées pour les tests, limitations techniques ou opérationnelles, interdictions spécifiques (déni de service, exploitation destructive, etc.).
7. **Planification prévisionnelle :** date de démarrage, durée estimée, jalons principaux (phase de collecte, phase d'analyse, phase de restitution).
8. **Communication et validation :** modalités de communication pendant l'audit, fréquence des points de suivi, modalités de restitution finale.
9. **Validation :** nom et signature du responsable côté organisation, nom et signature de l'auditeur, date de validation.

### B – Check-list de pré-audit

La check-list de pré-audit vise à vérifier que **toutes les conditions nécessaires au bon déroulement de l'audit** sont réunies avant le démarrage effectif.

Elle permet notamment de contrôler :

- La validation du périmètre d'audit.
- La disponibilité des accès nécessaires.
- La présence de la documentation technique.
- La disponibilité des équipes concernées.
- La validation des plages horaires de tests.

L'utilisation d'une check-list réduit les risques de blocage, d'imprévus et de retards lors de la phase d'exécution.

### C – Modèles de planification et d'organisation

Les modèles de planification et d'organisation structurent le déroulement de l'audit dans le temps. Ils constituent des **outils de pilotage essentiels**.

Ils permettent de :

- Définir les différentes phases de l'audit.
- Planifier les interventions techniques.
- Identifier les jalons intermédiaires.
- Répartir les responsabilités.
- Anticiper les contraintes opérationnelles.

Une planification formalisée contribue à la maîtrise des délais et à la coordination efficace des acteurs impliqués.

### D – Modèles de rapports de vulnérabilités

Les modèles de rapports de vulnérabilités permettent de formaliser les constats techniques de manière **homogène et exploitable**.

Chaque rapport de vulnérabilité doit inclure :

- Une description claire de la vulnérabilité.
- Les systèmes ou composants concernés.
- Les preuves techniques associées.
- L'impact potentiel.
- Le niveau de gravité ou de risque.

Ces modèles facilitent la compréhension des constats par les équipes techniques et servent de base à la priorisation des actions correctives.

### E – Guide de rédaction du rapport final

Le guide de rédaction du rapport final permet de garantir :

- Une structure claire et cohérente.
- Une distinction entre constats, risques et recommandations.
- Une lisibilité adaptée à des publics variés.
- Une hiérarchisation explicite des enjeux.

Un rapport final bien rédigé est un **outil de décision et de pilotage**, et non un simple document technique.

### F – Exemples de documentation ANSSI

La documentation publiée par l'ANSSI constitue une référence précieuse pour structurer les livrables d'audit technique.

Elle permet notamment de :

- S'appuyer sur des cadres reconnus.
- Harmoniser la présentation des constats.
- Justifier les recommandations formulées.
- Renforcer la crédibilité des livrables.

L'utilisation de ces documents facilite également l'adhésion des parties prenantes aux conclusions de l'audit.

### G – Étude de cas

L'étude de cas ancre les notions théoriques dans une réalité opérationnelle. Elle vise à montrer :

- Comment les documents sont préparés.
- Comment ils sont utilisés tout au long de l'audit.
- Comment ils facilitent l'analyse et la restitution.
- Comment ils soutiennent la prise de décision.

### H – Outils d'audit : Nessus et Burp Suite

Les outils d'audit techniques jouent un rôle central en permettant d'automatiser certaines analyses et d'identifier rapidement des faiblesses potentielles. Ils ne remplacent pas l'expertise de l'auditeur, mais constituent des supports indispensables pour gagner en efficacité, en couverture et en fiabilité.

#### Nessus

**Nessus** est un outil de détection de vulnérabilités orienté **systèmes, réseaux et infrastructures**. Il analyse automatiquement un large périmètre technique afin d'identifier des failles connues ou des configurations non sécurisées.

Il est principalement utilisé pour :

- Identifier des vulnérabilités connues sur les systèmes et services.
- Détecter des versions logicielles obsolètes ou non corrigées.
- Analyser les configurations des systèmes et équipements réseau.
- Évaluer l'exposition globale d'un environnement technique.
- Générer des rapports techniques détaillés facilitant l'analyse.

#### Burp Suite

**Burp Suite** est un outil dédié à l'audit de la **sécurité des applications web**. Il permet d'analyser finement les échanges entre le navigateur et l'application, et d'identifier des failles applicatives souvent invisibles aux outils de scan génériques.

Il est utilisé pour :

- Intercepter et analyser les requêtes et réponses HTTP et HTTPS.
- Identifier des failles applicatives telles que les injections, faiblesses d'authentification ou de gestion de session.
- Tester la logique applicative et les contrôles de sécurité.
- Manipuler manuellement les paramètres pour évaluer leur robustesse.
- Reproduire et démontrer des scénarios d'exploitation réalistes.

#### Complémentarité et encadrement

Dans un audit technique complet, ces outils sont **complémentaires** :

- **Nessus** offre une vision globale et automatisée de l'infrastructure.
- **Burp Suite** permet une analyse approfondie et ciblée des applications web.

Leur utilisation doit toujours respecter le périmètre autorisé, les contraintes opérationnelles et les règles définies lors de la préparation. Les résultats obtenus doivent être contextualisés, validés et intégrés dans une démarche méthodique afin de produire des constats exploitables et des recommandations pertinentes.

### En conclusion

Les documents et livrables produits tout au long d'un audit technique de sécurité constituent bien plus que de simples supports administratifs. Ils structurent la démarche d'audit, garantissent la traçabilité des analyses réalisées et assurent la compréhension et l'exploitation des résultats par l'ensemble des parties prenantes.

Les outils techniques tels que Nessus et Burp Suite viennent compléter cette démarche documentaire en apportant des capacités d'analyse puissantes, à condition d'être utilisés de manière maîtrisée et contextualisée. La qualité des livrables produits conditionne directement la valeur ajoutée de l'audit et sa capacité à servir de véritable outil de pilotage de la sécurité du système d'information.
