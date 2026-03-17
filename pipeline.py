import pandas as pd  
import time 
import polars as pl

donnees_brutes = [ 
{"client_id": 1, "nom": "Alice", "achat": 150.0, "ville": "Paris"}, 
{"client_id": 2, "nom": "Bob", "achat": 0.0, "ville": "Lyon"},       
# 0 = problème 
{"client_id": 3, "nom": "Charlie", "achat": 230.5, "ville": None},   
# None = donnée manquante 
{"client_id": 4, "nom": "Diana", "achat": -50.0, "ville": "Paris"},  
# Négatif = erreur 
{"client_id": 5, "nom": "Eve", "achat": 89.0, "ville": "Marseille"}, 
] 

df = pd.DataFrame(donnees_brutes) 
# EXPLORATION RAPIDE (indispensable en data) 
print("=" * 50) 
print("DONNÉES BRUTES") 
print("=" * 50) 
print(df)  # Affiche le tableau complet 
print(f"\nDimensions : {df.shape}")  # shape = (nb_lignes, nb_colonnes) 
# Résultat : (5, 4) = 5 clients, 4 colonnes 
# DÉTECTION DES PROBLÈMES 
print("\n" + "=" * 50) 
print("ANALYSE DE QUALITÉ") 
print("=" * 50) 
# df.isnull() = tableau booléen (True si valeur manquante) 
# .sum() compte les True par colonne 
print(f"Valeurs manquantes :\n{df.isnull().sum()}") 
# df.describe() = statistiques descriptives automatiques 
print(f"\nStatistiques :\n{df.describe()}") 

# df['achat'] sélectionne la colonne 
# >= 0 crée un masque booléen (lignes à garder) 
df_clean = df[df['achat'] >= 0].copy()  # .copy() évite les warnings 
# Explication : On garde uniquement les lignes où achat >= 0 
# Étape 2 - Remplacer les valeurs manquantes 
# .fillna() = "fill NA (Not Available)" 
df_clean['ville'] = df_clean['ville'].fillna("Inconnue") 
# Charlie avait ville=None, maintenant ville="Inconnue" 
# Étape 3 - Créer une nouvelle colonne (feature engineering) 
# Calcul du montant TTC (TVA 20%) 
df_clean['achat_ttc'] = df_clean['achat'] * 1.20 
# '*' multiplie chaque valeur de la colonne par 1.20 

# RÉSULTAT FINAL 
print("\n" + "=" * 50) 
print("DONNÉES NETTOYÉES") 
print("=" * 50) 
print(df_clean) 
# EXPORT (pour le module suivant) 
# Parquet = format moderne, compressé, rapide (remplace CSV) 
df_clean.to_parquet("clients_nettoyes.parquet", index=False) 
# index=False = ne pas sauvegarder la colonne d'index (0,1,2,3) 
print("\n Fichier sauvegardé : clients_nettoyes.parquet") 

def mesurer_temps(fichier):

    start = time.perf_counter()
    df_pandas = pd.read_csv(fichier)
    df_pandas.describe()
    pandas_time = time.perf_counter() - start

    start = time.perf_counter()
    df_polars = pl.read_csv(fichier)
    df_polars.describe()
    polars_time = time.perf_counter() - start

    print("\n" + "=" * 50)
    print("COMPARAISON PERFORMANCE")
    print("=" * 50)

    print(f"Temps Pandas : {pandas_time:.6f} secondes")
    print(f"Temps Polars : {polars_time:.6f} secondes")

    if pandas_time < polars_time:
        print("Pandas est plus rapide")
    else:
        print("Polars est plus rapide")

    return pandas_time, polars_time


mesurer_temps("clients_nettoyes.csv")