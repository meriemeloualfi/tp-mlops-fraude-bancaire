import sys, pandas as pd
fichier = sys.argv[1] if len(sys.argv) > 1 else 'data/transactions.csv'
df = pd.read_csv(fichier)
erreurs = []

# 1. colonnes attendues presentes
attendues = ['montant', 'anciennete', 'nuit', 'freq_24h', 'fraude']
manquantes = [c for c in attendues if c not in df.columns]
if manquantes:
    print('VALIDATION ECHOUEE')
    print(' - colonnes manquantes :', manquantes)
    sys.exit(1)

# 2. aucune valeur manquante
nb_nan = int(df.isna().sum().sum())
if nb_nan > 0:
    erreurs.append(f"valeurs manquantes : {nb_nan}")

# 3. montants strictement positifs
if (df['montant'] <= 0).any():
    erreurs.append(f"montants <= 0 : {int((df['montant'] <= 0).sum())} lignes")

# 4. nuit dans {0, 1}
if not df['nuit'].isin([0, 1]).all():
    erreurs.append("nuit doit valoir 0 ou 1")

# 5. freq_24h >= 1
if (df['freq_24h'] < 1).any():
    erreurs.append(f"freq_24h < 1 : {int((df['freq_24h'] < 1).sum())} lignes")

# 6. taux de fraude entre 1 % et 50 %
taux = df['fraude'].mean()
if not (0.01 <= taux <= 0.50):
    erreurs.append(f"taux de fraude hors de [1 %, 50 %] : {taux:.1%}")

if erreurs:
    print('VALIDATION ECHOUEE'); [print(' -', e) for e in erreurs]; sys.exit(1)
print(f'validation OK : {len(df)} lignes, taux de fraude {df.fraude.mean():.1%}')
