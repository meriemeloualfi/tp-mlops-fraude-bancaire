# TP 11 - Bilan
Parcours mobile : React Native      Appareil : navigateur

## Contrat (etape 3)
| Champ envoye | Type | Bornes | | Champ renvoye | Type |
|--------------|------|--------|---|---------------|------|
| montant | float | >0 et <=1000000 | | fraude | bool |
| anciennete | int | 0 a 600 | | probabilite | float |
| freq_24h | int | 0 a 500 | | version_modele | str |
| nuit | int | 0 ou 1 | | id_requete | str |
Codes : 200 OK, 401 cle invalide, 422 donnees invalides, 429 trop de requetes

## Flask et Django (etapes 4 a 9)
| Test | Flask v1 | Flask v2 | Django |
|---------------------------|----------|----------|--------|
| Mme Benali | Fraude probable 0.8899 | Fraude probable 0.8899 | Fraude probable 0,8899 |
| montant = -5 | Transaction normale 0.0011 | Valeur hors bornes : montant | Refuse par le formulaire |
| API arretee | (sans objet) | (sans objet) | Service de prediction indisponible |

## Plan de tests (etape 17)
| # | Test | Message attendu | Obtenu | Capture |
|---|-----------------------|-----------------------------------------|--------|---------|
| 1 | Mme Benali | verdict, 0.8899, version, reference | OK | |
| 2 | montant = -5 | Donnees saisies invalides. | | |
| 3 | mauvaise cle | Application non autorisee. | | |
| 4 | conteneur arrete | Pas de connexion / Service indisponible | | |
| 5 | API muette | Le service ne repond pas, reessayez. | | |
| 6 | sans CORS (web) | Pas de connexion au service. | | |
| 7 | Django, montant -5 | refuse, aucune ligne dans le journal | | |
| 8 | mode avion (tel.) | Pas de connexion au service. | non teste (pas de telephone) | |

## Trace (etape 16)
Reference application : 2ea08731   Reference Django : e7c750fc   Lignes du journal : 2 (prediction id=...)
