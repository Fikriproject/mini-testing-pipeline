# app/functions.py

def login_user(username, password):
    """
    Simulasi fungsi login.
    Login sukses jika username dan password adalah 'user' dan '123'.
    """
    if username == "user" and password == "123":
        return {"status": "success", "message": "Login successful"}
    return {"status": "failure", "message": "Invalid credentials"}

def perform_addition(a, b):
    """
    Fungsi sederhana untuk penjumlahan.
    """
    return a + b

import requests

def get_api_data(url):
    """
    Simulasi pengambilan data API (menggunakan API publik sederhana).
    """
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status() # Akan memicu error untuk status 4xx/5xx
        return {"status": "success", "data": response.json()}
    except requests.exceptions.RequestException as e:
        return {"status": "failure", "error": str(e)}

# Contoh URL API publik untuk diuji
# PUBLIC_API_URL = "https://jsonplaceholder.typicode.com/posts/1"