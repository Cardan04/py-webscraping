import requests
from bs4 import BeautifulSoup

# Faz a requisição para o site
response = requests.get('https://quotes.toscrape.com')

# O nome correto do parser é "html.parser" (com ponto)
soup = BeautifulSoup(response.text, "html.parser")

# Encontra todos os elementos <span> com a classe 'text'
frases = soup.find_all('span', class_='text')

# Como 'frases' é uma lista, precisamos percorrê-la para acessar o texto de cada uma
for frase in frases:
    print(frase.text)
