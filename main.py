import seaborn as sns 
import pandas as pd 

#ter uma noção previa dos dados 
 
df = sns.load_dataset("titanic")

#vamos deixar uma copia do dataframe para cosultas futuras
df_original = df.copy()



# agora tomando uma noção dobre como estão os dados 

print(f"\n{df.shape}\n")

print(f"\n{df.info()}")

print(f"\n{df.head()}")

print(f"\n{df["embarked"].value_counts()}")




