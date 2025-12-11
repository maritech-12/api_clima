# importar as bibliotecas para o sistema
# biblioteca de inteligencia artificial
from sklearn.linear_model import LinearRegression
# a inteligencia artificial em geral nao trabalha sozinha
# ela depende de ferramentas para tratar dados
import pandas as pd
# pandas para ler os dados
import matplotlib.pyplot as plt
#para mostrar dados

#entrada de dados - ler os dados
# processamento de dados - interpretar eles
# saida de dados - exibição das informações

# 1 - LER
df_dados = pd.read_csv("dados.csv")
print(df_dados) #exibi tudo
print(df_dados.head()) # exibi 5 linhas

# 2- PROCESSAR OS DADOS
# var dependente
x_independente = df_dados[["horas_estudo"]]
# var dependente
y_dependente = df_dados[["nota"]]

# 2 - criar um modelo de regressao linear
modelo = LinearRegression()

# 2 - treinar o modelo
modelo.fit(x_independente, y_dependente)

# 2 - exibir os dados
print("coeficiente", modelo.coef_[0])
print("interceptação", modelo.intercept_)
# onde os pontos se encontram

# 3 - saida de dados
# 3 - o que eu quero prever?
nova_hora = [[9]] # anota o que quer prever

# vou prever
prever = modelo.predict(nova_hora)
# mostrar a previsão
print('se voce estudar', nova_hora, 'sua nota vai ser de', prever)

# sempre a regressao linear ou seja a previsao deve ter dois graficos em um 
# sendo eles o grafico de dispersão com o grafico de linha
plt.plot(df_dados["horas_estudo"],modelo.predict(x_independente))
plt.scatter(df_dados["horas_estudo"], df_dados["nota"])

plt.show()