# Méthodologie d'Audit

## Complément – Numbers Stations : renseignement et cryptographie à masque jetable

### 1. Qu'est-ce qu'une Numbers Station ?

Les stations de nombres sont des **émetteurs radio**, généralement en ondes courtes, qui diffusent des suites de chiffres, de lettres ou de mots, prononcés par une voix humaine ou synthétique.

> **Exemple fictif :** 58421 – 98234 – 67192 – 20485 – 79123

Historiquement associées aux **services de renseignement**, elles permettent notamment de transmettre des instructions à des agents à l'étranger. Tout auditeur peut intercepter le signal, mais seul le destinataire disposant de la **clé appropriée** est censé pouvoir lire le message. La réception passive ne produit pas elle-même d'émission radio permettant de localiser le destinataire.

### 2. Le One-Time Pad (OTP)

Le **masque jetable**, ou chiffre de Vernam dans sa variante à clé aléatoire et à usage unique, est historiquement associé à ces stations. Le principe remonte aux travaux de **Vernam en 1917** ; **Claude Shannon** a formalisé la confidentialité parfaite en **1949**. Contrairement à AES ou RSA, la sécurité idéale de l'OTP ne repose pas sur la difficulté d'un calcul.

#### Exemple de chiffrement décimal

| Étape | Chiffres |
|-------|----------|
| Message original | 4 2 7 1 5 |
| Clé secrète | 8 3 6 9 2 |
| Message chiffré | 2 5 3 0 7 |

Chaque chiffre est additionné indépendamment, **sans retenue**. Par exemple, 4 + 8 = 12, soit 2 modulo 10. Le message diffusé est **25307**.

- **Chiffrement :** Cᵢ = (Mᵢ + Kᵢ) mod 10
- **Déchiffrement :** Mᵢ = (Cᵢ − Kᵢ) mod 10

### 3. Exercice de chiffrement et déchiffrement

Pour retrouver le message, le destinataire **soustrait** chaque chiffre de la clé au chiffre reçu, modulo 10. Ainsi 2 − 8 = −6, soit 4 modulo 10. En appliquant cette opération à **25307** avec la clé **83692**, on retrouve **42715**.

### 4. Pourquoi la confidentialité peut être parfaite

À partir du seul message chiffré, **toutes les suites de chiffres de même longueur restent possibles** avec une clé uniforme, indépendante et secrète. Un attaquant peut tester toutes les clés, mais ne peut pas identifier le véritable message à partir du texte chiffré seul, même avec une puissance de calcul infinie.

| Chiffré | Clé possible | Message original |
|---------|--------------|------------------|
| 25307 | 83692 | 42715 |
| 25307 | 14296 | 11111 |
| 25307 | 36418 | 99999 |
| 25307 | 25307 | 00000 |
| 25307 | 13062 | 12345 |

C'est la **sécurité informationnelle**, par opposition à la **sécurité calculatoire**. Les informations externes, comme la longueur du message ou le contexte, peuvent néanmoins renseigner un adversaire.

### 5. Les quatre conditions indispensables

1. La clé doit être **véritablement aléatoire**, uniforme et indépendante du message.
2. La clé doit être **au moins aussi longue** que le message.
3. Chaque portion de clé ne doit servir **qu'une seule fois**.
4. La clé doit rester **absolument secrète**.

Si une condition n'est pas respectée, la garantie de confidentialité parfaite disparaît. Une clé choisie manuellement pour un exercice ne présente pas nécessairement les garanties d'un véritable masque jetable.

### 6. Comparaison avec les algorithmes modernes

| Caractéristique | OTP | AES-256 | RSA-4096 |
|-----------------|-----|---------|----------|
| Type | Symétrique | Symétrique | Asymétrique |
| Taille de clé | Taille du message | 256 bits | 4 096 bits |
| Confidentialité parfaite | Oui, sous conditions | Non | Non |
| Réutilisation | Interdite | Sous conditions | Possible |
| Calcul quantique | Aucun avantage contre un OTP idéal | Résistance élevée | Vulnérable à Shor |
| Distribution | Très contraignante | Clé secrète à partager | Clé publique |
| Déploiement massif | Difficile | Excellent | Courant |

> **Important :** l'OTP ne garantit pas à lui seul l'**intégrité** ni l'**authenticité** du message. Il faut un mécanisme distinct pour détecter les modifications et authentifier l'émetteur.

### 7. Quelques stations célèbres

- **The Lincolnshire Poacher :** station historiquement attribuée aux services secrets britanniques. Elle était reconnaissable à une mélodie traditionnelle anglaise précédant la lecture des chiffres.
- **UVB-76 – The Buzzer :** station russe émettant un bourdonnement répétitif, parfois interrompu par des messages vocaux. Sa fonction exacte demeure incertaine ; ce n'est pas une station de nombres classique.
- **Atención :** station cubaine dont l'utilisation à des fins d'espionnage a été documentée dans des procédures judiciaires américaines.

### 8. Pourquoi utiliser encore cette technologie ?

| Menace | Protection apportée |
|--------|---------------------|
| Coupure d'Internet | Transmission indépendante du réseau Internet. |
| Compromission d'un serveur | Aucun serveur nécessaire à la réception radio. |
| Interception | Confidentialité de l'OTP correctement utilisé. |
| Calcul quantique | Aucun avantage pour casser un OTP idéal. |
| Identification du destinataire | Réception radio passive. |
| Rupture technologique | Faible dépendance aux infrastructures numériques étrangères. |

**Limites :** brouillage radio, vol de clés, erreurs humaines, compromission des équipements ou des destinataires. La distribution et le stockage des clés sont particulièrement contraignants. Les algorithmes réellement utilisés par chaque station ne sont pas tous publiquement connus.

### 9. Écouter et documenter les stations

- **Priyom** — <https://priyom.org/>
- **The Conet Project** — <https://archive.org/details/ird059>
- **WebSDR** — <http://websdr.org/>
- **Numbers Stations Research and Information Center** — <https://www.numbers-stations.com/>

### 10. Le paradoxe technologique

Une radio, du papier, un crayon et une technique cryptographique vieille de plus d'un siècle peuvent offrir une **confidentialité mathématiquement parfaite**. La difficulté majeure réside dans la **gestion opérationnelle des clés** et non dans la complexité de l'algorithme.

> **À retenir :** la complexité technologique n'est pas nécessairement synonyme de sécurité. Un système simple, correctement conçu et rigoureusement utilisé, peut offrir des garanties supérieures à celles d'un système extrêmement sophistiqué.
