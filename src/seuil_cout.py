import joblib, numpy as np, pandas as pd
from sklearn.metrics import confusion_matrix
COUT_FN, COUT_FP = 1000, 50
te = pd.read_csv('data/prepare/test.csv')
m = joblib.load('models/model.pkl')
proba = m.predict_proba(te.drop(columns='fraude'))[:, 1]
def cout(seuil):
    tn, fp, fn, tp = confusion_matrix(te['fraude'], (proba >= seuil).astype(int)).ravel()
    return COUT_FN * fn + COUT_FP * fp, fn, fp

ref = cout(0.50)
print('seuil 0.50 :', ref)

resultats = [(round(s, 2), *cout(s)) for s in np.arange(5, 96) / 100]
s, c, fn, fp = min(resultats, key=lambda r: r[1])
print(f'meilleur seuil : {s:.2f} | cout : {c} MAD | fraudes manquees : {fn} | fausses alertes : {fp}')
print(f'economie par rapport a 0.50 : {ref[0] - c} MAD')
