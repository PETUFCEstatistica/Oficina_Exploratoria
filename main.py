import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns


#limpar os dados 

df = pd.read_csv('train.csv')

# 12 colunas (variáveis)

print(df.info())

