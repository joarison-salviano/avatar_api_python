import requests

url = "https://jsonplaceholder.typicode.com/todos"

resposta = requests.get(url)

dados = resposta.json()

for post in dados:
    print(post["id"])
    print(post["title"])
    print(post["completed"])
