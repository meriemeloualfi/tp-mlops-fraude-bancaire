# Projet 18 — Prévision de l'attrition chez un opérateur télécom

**Du risque de résiliation à l'effet de l'action : une chaîne MLOps de bout en bout**

**EMSI — 5IADATA1 · Module MLOps · Soutenance du projet (décembre 2026)**

**Réalisé par :**
- EL OUALFI Meriem
- BOUTARFA Wafae

**Encadré par :** Dr El Mehdi El Graoui

📄 Présentation de la soutenance : [`Prévision_de_l_attrition_chez_un_opérateur_télécom.pptx`](Prévision_de_l_attrition_chez_un_opérateur_télécom.pptx)

---

## 1. Contexte et problématique

Selon l'ANRT, le Maroc compte 61,7 millions de lignes mobiles (pénétration de 166 %, dont 8,85 millions de postpayés). Le marché est saturé : conserver un abonné coûte beaucoup moins cher que d'en acquérir un nouveau. Mais le budget de rétention est limité.

**Question :** chaque mois, avec un budget fixe de **8 000 MAD**, quels abonnés faut-il contacter pour maximiser le gain net de la campagne de rétention ?

Le réflexe consiste à appeler les clients les plus à risque, mais beaucoup d'entre eux partiront quoi que l'on fasse. Il faut distinguer le **risque de résiliation** de l'**effet de l'action** sur chaque client.

**Hypothèse :** à budget égal, cibler l'effet de l'offre et le gain net rapporte plus que cibler le risque.

## 2. Objectifs

1. **Estimer le risque** : probabilité de résiliation de chaque abonné.
2. **Estimer l'effet** : de combien l'offre réduit le risque, client par client.
3. **Décider en dirhams** : choisir les clients au meilleur gain net, dans le budget mensuel.
4. **Industrialiser** : rendre la décision automatique, traçable et surveillée chaque mois.

Livrables demandés : un fichier de ciblage mensuel, une estimation du gain net et une réflexion sur le piège « risque contre effet de l'action ».

## 3. Données et protocole

| Source | Contenu | Usage |
|--------|---------|-------|
| IBM Telco Customer Churn (Kaggle) | 7 043 abonnés, 26,5 % de résiliations | Entraînement des modèles |
| ANRT (data.gov.ma, licence ODbL) | Parc mobile marocain par opérateur, 2006 à 2026 | Contexte du marché |

Les données client par client ne sont pas publiques au Maroc (loi 09-08) : le jeu IBM a été traduit et converti en dirhams (× 4, soit 72 à 476 MAD par mois).

**Protocole en trois blocs :**

| Part | Rôle |
|:----:|------|
| 30 % | Entraînement du modèle de risque |
| 55 % | Campagne pilote A/B simulée (apprentissage de l'effet) |
| 15 % | 3 lots mensuels à cibler (octobre à décembre 2026) |

La moitié des clients du pilote reçoit l'offre, tirée au hasard. Les hypothèses de la simulation sont écrites dans `params.yaml`. Le modèle ne voit jamais le profil simulé des clients : il ne sert qu'à l'évaluation finale.

## 4. Méthodologie : risque, effet, gain net

### Quatre profils de clients

| Profil | Comportement | Faut-il appeler ? |
|--------|--------------|-------------------|
| Persuadables | Partent sans offre, restent grâce à elle | Oui, c'est la cible |
| Causes perdues | Partent malgré l'offre | Non, budget gaspillé |
| Fidèles | Restent de toute façon | Non, remise donnée pour rien |
| Chiens dormants | Partent parce qu'on les a sollicités | Surtout pas |

### Deux modèles, deux questions

- **Modèle de risque (LightGBM)** : ce client va-t-il partir si l'on ne fait rien ? Résultat : une probabilité de résiliation.
- **Modèle d'effet (X-learner)** : si on l'appelle, de combien son risque baisse-t-il ? Résultat : `p0` sans offre, `p1` avec offre, effet = `p0 − p1`. Un T-learner avait d'abord été testé, mais il était trop instable.

### Décision par le gain net

```text
Gain net = valeur − coût
Valeur   = effet × mensualité × 35 % × 12 mois
Coût     = 15 MAD (appel) + 40 MAD (data) + remise 20 % × 3 mois si le client reste
```

**Exemple :** client en fibre à 380 MAD, 70 % de risque sans offre, 45 % avec offre, donc effet de 25 points. Valeur préservée 397 MAD, coût 181 MAD, **gain net +216 MAD → on l'appelle.**

On retient les clients au gain net positif, classés du plus rentable au moins rentable, jusqu'à épuisement du budget de 8 000 MAD (environ 45 clients sur 350).

## 5. Architecture MLOps

La chaîne reprend l'ensemble des travaux pratiques du module :

```text
Données (DVC) → Pipeline (dvc repro) → Suivi (MLflow) → Lot mensuel (Prefect) → API (FastAPI) → Applications (Flask · React Native)
```

Autour de cette chaîne : Orange (low-code), FLAML (AutoML), SHAP (explicabilité), Docker, Kubernetes et GitHub Actions (déploiement).

### Pipeline DVC en 10 étapes

1. valider · 2. préparer · 3. marché · 4. entraîner le risque · 5. AutoML (FLAML) · 6. Orange · 7. entraîner l'effet · 8. évaluer (garde-fou) · 9. expliquer (SHAP) · 10. enregistrer (MLflow)

- La première étape vérifie **neuf règles de qualité** : si l'une échoue, tout s'arrête.
- L'étape *évaluer* est un **garde-fou** : un modèle n'est accepté que si l'AUC atteint 0,80 et si le Qini est positif.
- `dvc repro` rejoue tout le pipeline et ne relance que les étapes modifiées. Sur une copie neuve du projet, les résultats sont identiques.

### Suivi MLflow

Expérience `churn-telecom` (entraînements) et `churn-lots-mensuels` (un run par mois). Dans le registre, les deux modèles validés portent l'alias `production` : pour revenir en arrière, il suffit de déplacer l'alias, sans modifier le code.

### AutoML et low-code

FLAML retient un LightGBM (environ 0,84 d'AUC en 60 secondes). Orange, avec trois algorithmes en validation croisée, atteint 0,85 d'AUC. Le low-code suffit pour prédire le risque, mais pas pour estimer l'effet, optimiser un budget ni industrialiser.

## 6. Résultats

| Indicateur | Valeur |
|------------|--------|
| AUC du modèle de risque | **0,849** |
| Qini du modèle d'effet | **0,0165** (0,0126 pour le classement par risque) |
| Effet moyen estimé | 6,9 points (7,1 observés) |

### À budget égal : 4,3 fois plus de gain net

Gain net sur le pilote de test, avec exactement le même budget pour chaque stratégie :

| Stratégie | Gain net (MAD) |
|-----------|---------------:|
| Au hasard | −16 058 |
| Les plus à risque | 5 605 |
| Le plus fort effet | 16 178 |
| **Notre ciblage (gain net)** | **23 967** |

Parmi les 201 clients « les plus à risque », 110 sont des causes perdues.

### Le piège : un meilleur modèle de risque peut aggraver la décision

En passant l'AUC de 0,828 à 0,849, la stratégie « plus à risque » est tombée de 11 045 à 5 605 MAD : un modèle plus précis trouve mieux les clients qui partent, y compris ceux qui partiront quoi que l'on fasse. La corrélation entre risque et effet n'est que de 0,54. **Leçon : il faut évaluer la décision, et pas seulement la précision du modèle.**

### Explicabilité et équité

- Valeurs SHAP : le type de contrat est le premier facteur, à la fois du risque et de l'effet. Chaque réponse de l'API indique la principale raison du risque et de l'effet.
- Équité : femmes (12,2 %) et hommes (11,4 %) sont ciblés dans des proportions équivalentes. Les seniors sont davantage ciblés (34,1 %), point à valider par le métier.

## 7. Mise en production

### Lot mensuel (Prefect)

Le 1er de chaque mois à 6 h, Prefect charge le nouveau lot, en vérifie la qualité, calcule les scores, sélectionne les clients sous le budget et produit `ciblage_AAAA-MM.csv` (rang, risque, effet, coût, gain net, offre à proposer). Chaque lot est enregistré dans MLflow.

| Lot | Appels | Coût | Gain net |
|-----|-------:|-----:|---------:|
| 2026-10 | 45 | 7 941 MAD | 6 316 MAD |
| 2026-11 | 45 | 7 930 MAD | 6 813 MAD |
| 2026-12 | 41 | 7 959 MAD | 7 413 MAD |

Soit environ **6 850 MAD de gain net par mois** pour 8 000 MAD de budget.

### Surveillance de la dérive (PSI)

À chaque lot, l'indice de stabilité de population (PSI) est calculé pour chaque variable : `PSI = Σ (actuel − référence) × ln(actuel / référence)`.

| PSI | Interprétation |
|-----|----------------|
| < 0,1 | Stable |
| 0,1 à 0,2 | À surveiller |
| > 0,2 | Dérive → alerte |

En décembre, une hausse tarifaire simulée de 15 % donne un PSI de **0,91** sur la mensualité : l'alerte a bien été déclenchée. En cas de dérive, le pipeline est rejoué et le garde-fou décide si le nouveau modèle remplace l'ancien.

### API FastAPI

Seule porte d'accès aux modèles (route `/v1/clients/score`). Clé d'accès obligatoire, données strictement validées, nombre de requêtes limité, journal sans donnée personnelle (loi 09-08). **Neuf tests automatiques** vérifient ces protections. Pour le client en fibre à 380 MAD de l'exemple, elle renvoie un effet de 25 points et un gain net de 216 MAD.

### Applications

- **Site Flask** : campagne du mois (budget modifiable en direct, gain net attendu, clients prioritaires), comparaison avec la stratégie « plus à risque », téléchargement du fichier de ciblage. Il ne contient aucun modèle et interroge toujours l'API.
- **Application mobile React Native** : trois écrans (campagne, client, marché), même API que le site, testée sur un vrai téléphone avec Expo Go.

## 8. Limites et perspectives

**Limites**
- La campagne pilote est simulée : les gains sont des estimations.
- Les données clients proviennent d'un opérateur américain, adaptées au Maroc.
- Les hypothèses financières (marge, coût de l'offre) doivent être validées par l'entreprise.
- Le déploiement Kubernetes est préparé mais pas encore réalisé.

**Perspectives**
- Conduire un véritable test A/B sur au moins 2 000 clients pendant 2 mois.
- Garder chaque mois un groupe témoin de 5 % pour mesurer l'effet réel.
- Comparer plusieurs offres pour proposer la meilleure à chaque client.
- Charger le modèle directement depuis le registre MLflow et déployer sur Kubernetes.

## 9. Conclusion

1. **Cibler l'effet** de l'offre plutôt que le risque multiplie le gain net par 4,3 à budget égal.
2. **Un livrable mensuel** produit automatiquement : la liste des clients à contacter, pour environ 6 850 MAD de gain net.
3. **Une chaîne MLOps** des données versionnées jusqu'à l'application mobile : décision fiable, traçable et surveillée.

> Un modèle précis ne suffit pas : c'est la décision qu'il faut optimiser.

## Références

- ANRT, données ouvertes sur data.gov.ma (licence ODbL)
- IBM Telco Customer Churn (Kaggle)
- Künzel et al. (2019), X-learner
- Radcliffe (2007), courbe Qini
