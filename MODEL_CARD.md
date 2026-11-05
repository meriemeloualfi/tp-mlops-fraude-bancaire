# Fiche modele - detection-fraude (foret du TP 3)
## Usage prevu
Signaler une transaction pour verification humaine. Le client recoit une raison et un contrefactuel.
## Usages exclus
Blocage definitif sans revue humaine (loi 09-08, art. 11). Octroi de credit.
## Donnees
transactions.csv, 5 000 lignes, 11,4 % de fraudes, version DVC du TP 4.
## Performances (test, 1 250 transactions)
F1 0.8636 - precision 0.8769 - rappel 0.8507.
## Explicabilite
SHAP (TreeExplainer) par decision ; graphiques globaux journalises dans MLflow.
Variables les plus influentes : montant, puis anciennete, nuit, freq_24h.
## Equite (groupe A/B fictif du TP)
Fausses alertes : A 1,08 % ; B 2,13 %. Variable proxy identifiee : anciennete.
## Alternatives interpretables mesurees
Logistique + log(montant) : F1 0.8593. EBM : F1 0.8538.
## Limites connues
- Groupe A/B fictif : l'equite n'est pas verifiee sur de vrais groupes de clients.
- Explications LIME instables sur anciennete et freq_24h (le signe change selon la graine) : on ne communique que montant et nuit.
- Risque de fuite de donnees si une colonne connue apres la decision entre dans les donnees (cas statut_enquete).
- Modele entraine sur 5 000 lignes seulement, 11,4 % de fraudes : a reevaluer sur de nouvelles donnees.
- Arbre court et substitut peu fiables pour expliquer les fraudes (57 % d'accord sur les fraudes).
## Revue
Auteurs : EL OUALFI Meriem - revue prevue dans 6 mois.
