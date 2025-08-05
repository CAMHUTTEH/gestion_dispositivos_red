import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"

def agregar_dispositivo(nombre, correo):
    response = requests.post(BASE_URL, json={"name": nombre, "email": correo})
    print("POST:", response.status_code, response.json())
    return response

def listar_dispositivos():
    response = requests.get(BASE_URL)
    print("GET:", response.status_code)
    for user in response.json():
        print(f"ID: {user['id']} - Nombre: {user['name']} - Email: {user['email']}")
    return response

def actualizar_dispositivo(id, nombre, correo):
    response = requests.put(f"{BASE_URL}/{id}", json={"name": nombre, "email": correo})
    try:
        print("PUT:", response.status_code, response.json())
    except ValueError:
        print("PUT:", response.status_code, "Sin contenido JSON en la respuesta")
    return response

def eliminar_dispositivo(id):
    response = requests.delete(f"{BASE_URL}/{id}")
    print("DELETE:", response.status_code)
    return response

if __name__ == "__main__":
    agregar_dispositivo("Router1", "router1@example.com")
    listar_dispositivos()
    actualizar_dispositivo(1, "Router1 Updated", "router1_updated@example.com")
    eliminar_dispositivo(1)

