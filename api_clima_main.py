# link da api= endpoint  onde vai trazer os dados da api (get)
# endpoint é o link para os métodos get end
# exemplo: https://api.open-meteo.com/v1/forecast

# sempre que uso api em python, devo chamar a biblioteca de requisições
# pip install requests


# sempre que queremos mostrar gráficos 
#matplotlib
# pip install matplotlib

import requests
import matplotlib.pyplot as plt

# criar uma função chamada de buscar_clima
def buscar_clima(latitude, longitude):
    # deve informar o endpoint
    endpoint = 'https://api.open-meteo.com/v1/forecast'
    # informar os paramentros para o sistema em formato de dicionario
    # o dicionario trabalha com chave:valor
    parametros = {
        #'chave' ; valor'
        "latitude" : latitude,
        "longitude": longitude,
        "hourly" : "temperature_2m",
        "timezone" : "America/Sao_Paulo"
    }
    resposta = requests.get(endpoint, params=parametros)
    # sempre para obter resposta usando o comando
    # requests.get para pegar os valores e colocamos os atributos
    # request.get(variavel_do_endpoint, parms=dicionario_com_parametros)

    # para o sistema usar o metodo post para mostrar as informações
    dados = resposta.json()
    # o sistema transformar os dados em json para poder manipulat eles
    return dados 

latitude = float(input("informe a latitude"))
longitude = float(input("informe a longitude"))

# vamos começar a exibir informações para os usuarios
dados = buscar_clima(latitude, longitude)

horas = dados['hourly']['time']
# chamo a base de dados. informo o parametro e qual a variavel que o 
# parametro vai ter
temperatura = dados['hourly']['temperature_2m']
plt.plot(horas, temperatura)
#plt.plot vai criar um grafico, onde informo como parametro o eixo x e depois
# o eixo y
#plt.plot(eixo_x, eixo_y)
plt.title('TEMPERATURA POR HORA')
# para ver o grafico
plt.show()