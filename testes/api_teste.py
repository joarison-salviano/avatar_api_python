import requests

url = "https://jsonplaceholder.typicode.com/posts"

resposta = requests.get(url)

dados = resposta.json()

for post in dados:
    print(post["title"])


