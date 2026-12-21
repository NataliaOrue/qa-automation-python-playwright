import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_obtener_un_post():
    # 1. Hacemos una petición GET para consultar el post con ID 1
    response = requests.get(f"{BASE_URL}/posts/1")

    # 2. Validamos que la API responda con código 200 (OK)
    assert response.status_code == 200

    # 3. Convertimos la respuesta a diccionario de Python y validamos sus datos
    datos = response.json()
    assert datos["id"] == 1
    assert datos["userId"] == 1
    assert "title" in datos

def test_crear_nuevo_post():
    # 1. Preparamos los datos que vamos a enviar en formato JSON
    nuevo_post = {
        "title": "Automatizando APIs con Python",
        "body": "Prueba de endpoint POST usando Pytest y Requests",
        "userId": 10
    }

    # 2. Hacemos una petición POST enviando esos datos
    response = requests.post(f"{BASE_URL}/posts", json=nuevo_post)

    # 3. Validamos que el código sea 201 (Created) y que nos devuelva lo que enviamos
    assert response.status_code == 201
    datos = response.json()
    assert datos["title"] == nuevo_post["title"]
    assert datos["body"] == nuevo_post["body"]
    assert "id" in datos
