# TP MLOps — Détection de fraude bancaire (TP 1 à 11)

**EMSI — 5IADATA1 · Déploiement d'applications intelligentes (MLOps)**
**Réalisé par : EL OUALFI Meriem**

Ce dépôt regroupe les 11 TP du module MLOps. Ils forment un seul projet, `tp-mlops`, construit TP après TP autour de la détection de fraude bancaire : du premier suivi d'expériences MLflow jusqu'aux applications web et mobile branchées sur l'API du modèle.

- **Données :** 5 000 transactions synthétiques, dont 11,4 % de fraudes (568).
- **Variables :** `montant`, `anciennete` (mois), `freq_24h` (opérations en 24 h), `nuit` (0/1).
- **Dossier de référence « Mme Benali » :** 1 800 MAD, compte de 30 mois, 4 opérations en 24 h, de nuit → **probabilité de fraude 0,8899** avec le modèle retenu.

## Outils utilisés

Git · DVC · MLflow · scikit-learn · FLAML · H2O AutoML · Orange · KNIME · Prefect · Node-RED · SHAP · LIME · EBM (InterpretML) · FastAPI · Flask · Django · Docker · Kubernetes (kind) · React Native (Expo) · Flutter

## Sommaire des TP

Le détail de chaque TP (objectif, travail réalisé, résultats, questions et réponses) se trouve dans le dossier [`docs/`](docs/).

| TP | Sujet | Questions | Fichiers principaux |
|----|-------|:---------:|---------------------|
| [TP 1](docs/TP01.md) | Découvrir la boîte à outils MLOps | 5 | `donnees.py`, `src/train.py`, `register.py`, `load.py`, `run_tp1.sh`, `data/transactions.csv.dvc` |
| [TP 2](docs/TP02.md) | Mettre en œuvre un pipeline MLOps simple | 6 | `params.yaml`, `src/preparer.py`, `src/entrainer.py`, `src/evaluer.py`, `pipeline.py`, `MLproject` |
| [TP 3](docs/TP03.md) | Enregistrer modèles et artefacts dans MLflow | 5 | `src/train_complet.py`, `reports/importances.json` |
| [TP 4](docs/TP04.md) | Versionner les données avec DVC | 5 | `dvc.yaml`, `dvc.lock`, `reports/metrics.json` |
| [TP 5](docs/TP05.md) | Explorer les plateformes AutoML et low-code | 7 | `src/reference.py`, `src/automl.py`, `reports/flaml.log`, `workflows/fraude-tp5.ows` |
| [TP 6](docs/TP06.md) | Créer et déployer un modèle via une plateforme AutoML | 6 | `src/h2o_automl.py`, `src/flaml_automl.py`, `src/client.py`, `reports/tp6_comparaison.md` |
| [TP 7](docs/TP07.md) | Automatiser les workflows MLOps | 7 | `flow_mlops.py`, `reports/alertes.log` |
| [TP 8](docs/TP08.md) | Appliquer des techniques XAI | 9 | `src/xai_*.py`, `src/flow_xai.py`, `MODEL_CARD.md`, `reports/*.png` |
| [TP 9](docs/TP09.md) | Conteneuriser avec Docker et déployer sur Kubernetes | 8 | `fraude-api/` (`api/`, `Dockerfile`, `k8s/`) |
| [TP 10](docs/TP10.md) | Construire, déployer et sécuriser l'API REST | 9 | `tp10-api/` (`api/`, `attaques/`, `tests/`, `bilan-tp10.md`) |
| [TP 11](docs/TP11.md) | Applications web Flask, Django et mobile | 10 | `tp11-projet/` (`web_flask/`, `web_django/`, `app_mobile/`, `app_fraude/`) |

77 questions au total. Les chiffres viennent de la base MLflow (`mlflow.db`), des rapports du dossier `reports/` et des bilans des TP 10 et 11.

## Structure du dépôt

```text
tp-mlops/
├── README.md                 ← ce fichier
├── docs/                     ← un README par TP (TP01.md … TP11.md)
├── data/                     ← transactions (suivies par DVC)
├── src/                      ← scripts d'entraînement, AutoML, XAI
├── models/                   ← modèles entraînés (model.pkl)
├── reports/                  ← métriques, graphiques, journaux, comparaisons
├── workflows/                ← workflows Orange / low-code
├── mlartifacts/              ← artefacts MLflow (non versionné)
├── fraude-api/               ← TP 9 : API conteneurisée (Docker, Kubernetes)
├── tp10-api/                 ← TP 10 : API REST sécurisée
├── tp11-projet/              ← TP 11 : sites Flask / Django et application mobile
├── donnees.py                ← génération des données (TP 1)
├── register.py               ← enregistrement du modèle dans le registre MLflow (TP 1)
├── run_tp1.bat               ← rejoue le TP 1 en une commande
├── params.yaml, pipeline.py, MLproject   ← pipeline MLOps (TP 2)
├── dvc.yaml, dvc.lock        ← pipeline DVC (TP 4)
├── tp5-fraude.knwf           ← workflow KNIME (TP 5)
├── flow_mlops.py             ← workflow automatisé (TP 7)
├── MODEL_CARD.md             ← fiche du modèle (TP 8)
├── benali.csv                ← dossier de référence « Mme Benali »
├── predict.py, requete_invalide.json   ← prédiction et requête de test
└── mlflow.db                 ← base MLflow (expériences et registre)
```

Fichiers volontairement absents du dépôt (trop lourds, secrets ou régénérables) : `.venv/`, `.dvc/cache/`, `mlartifacts/`, `fraude-api-1.0.tar`, `.env`, `certs/`, `node_modules/`, `db.sqlite3`.

## Relancer le projet

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS : source .venv/bin/activate)
pip install mlflow dvc scikit-learn pandas
mlflow server --backend-store-uri sqlite:///mlflow.db
dvc repro                         # rejoue le pipeline préparer → entraîner → évaluer
```
