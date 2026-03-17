import polars as pl  # Polars = concurrent moderne de pandas, écrit en Rust 
# Mêmes données brutes 
donnees_brutes = [ 
{"client_id": 1, "nom": "Alice", "achat": 150.0, "ville": "Paris"}, 
{"client_id": 2, "nom": "Bob", "achat": 0.0, "ville": "Lyon"}, 
{"client_id": 3, "nom": "Charlie", "achat": 230.5, "ville": None}, 
{"client_id": 4, "nom": "Diana", "achat": -50.0, "ville": "Paris"}, 
{"client_id": 5, "nom": "Eve", "achat": 89.0, "ville": "Marseille"}, 
] 
# CRÉATION DU DATAFRAME POLARS 
# pl.DataFrame = même concept, implémentation différente 
df = pl.DataFrame(donnees_brutes) 
# SYNTAXE POLARS - Méthodes enchaînées (fluent API) 
  
# L'avantage : Polars optimise l'exécution automatiquement 
df_clean = ( 
    df 
    # Filtrage (même logique que pandas) 
    .filter(pl.col("achat") >= 0)  # pl.col() sélectionne une colonne 
     
    # Remplacement des nulls 
    .with_columns( 
        pl.col("ville").fill_null("Inconnue")   
 # with_columns = ajoute/modifie colonnes 
    ) 
     
     # Création de la colonne TTC 
    .with_columns( 
        (pl.col("achat") * 1.20).alias("achat_ttc")   
 # .alias() nomme la nouvelle colonne 
    ) 
) 
 
# AFFICHAGE 
print("Résultat avec Polars :") 
print(df_clean) 
 
# Export identique 
df_clean.write_parquet("clients_nettoyes_polars.parquet") 
print("\n Export Polars réussi") 

