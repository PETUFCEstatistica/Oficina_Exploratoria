# atividades para realizar no data set

## limpeza e tratamento
- excluir linhas com valores null ou NaN (na coluna idade)
- excluir as colunas inuteis (embarked, class, deck, alone, alive)
- mudar o nome das colunas para nomes em português (todas as colunas)
- mudar o nome das variaveis em sexo para português
- adcionar uma coluna com o país onde o passajeiro embarcou baseado na cidade de embarque (embark_town)
## Descritiva

- criar tabela para a variável da cidade de embarque e por eles pra fazerem com a variavel who 
- ver a distribuição dos sobreviventes (survived)
- ver a distribuição da idade (age), criar tabela de dados agrupados e eles fazerem o mesmo com a idade.
- ver a distribuição dos valores pagos nas (fare) - média, moda, mediana, distribuição, simetria e curtose e eles fazerem com a idade. 

## ensinar como guardar as tabelas em algum formato para exportação
# gráficos 
- criar gráfico de barras com a variavel sexo e por eles  pra fazer variavel who (sex) 
- criar o boxplot para a variavel idade e por eles pra fazer da variavel fare. 
- por a curva de densidade no gráfico???

# correlação 
    '    Tipo de variável	Tipo de variável	Exemplos de análise	Técnicas comuns
        Categórica	Categórica	Sexo × Sobrevivência	Tabelas de contingência, heatmaps
        Categórica	Numérica	Classe × Idade	Boxplot, violin plot, média por grupo
        Numérica	Numérica	Idade × Tarifa	Dispersão (scatter plot), correlação

## quantitativa/quantitativa 
    - idade x valor pago na passagem 
## qualitativa/qualitativa
    - who x class 
## qualitativa/quantitativa
    - sexo x sobrevivência


# TODO
- escolher duas colunas para estudar a correlação.
- 
  
# colunas do data set 
|--- | ------       |   -------------- | ----     |
| 0  | survived     | 891 non-null     |  int64   | ** Sobreviveu ou não **
| 1  | pclass       | 891 non-null     |  int64   | ** classe dos passajeiros**
| 2  | sex          | 891 non-null     |  object  | ** masculino ou feminino**
| 3  | age          | 714 non-null     |  float64 | ** idade **
| 4  | sibsp        | 891 non-null     |  int64   | ** numero de irmãos ou conjuge abordo 
| 5  | parch        | 891 non-null     |  int64   | ** nº de pais ou filhos** 
| 6  | fare         | 891 non-null     |  float64 | ** valor pago na tarifa 
## | 7  | embarked  | 889 non-null     |  object  | * (é só a inicial da cidade da coluna embark_town), excluir
| 8  | class     | 891 non-null     |  category| ** é igual a variavel class ** 
| 9  | who          | 891 non-null     |  object  | ** homem, mulher ou criança **
| 10 | adult_male   | 891 non-null     |  bool    | ** se o homem  é adulto ou não **
## | 11 | deck      | 203 non-null     |  category| ** informação irrelevante excluir coluna **
| 12 | embark_town  | 889 non-null     |  object  | ** cidade de embarque **
## | 13 | alive     | 891 non-null     |  object  | ** vivo ainda hoje ** (mais informações)
## | 14 | alone     | 891 non-null     |  bool    | ** coluna inutil, excluir ** (mais informações)




