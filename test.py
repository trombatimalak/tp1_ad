import pandas as pd 
import polars as pl
import sys

print("="+50)
print("verification")
print("="+50)

print(f"python version : {sys.version}")
print(f"pandas version : {pd.__version__}")
print(f"polars version : {pl.__version__}")
print("pret")

age=29
nom="trb"
notes=[15,18,12,14]
etudiant={nom:"mlk",age:22,notes:[15,18,12,14]}

print(f"type age : {type(age)}")
print(f"type nom : {type(nom)}")
print(f"type notes : {type(notes)}")
print(f"type etudiant : {type(etudiant)}")

print(f"1 note : {notes[0]}")
print(f"nom etudiant : {etudiant["nom"]}")
