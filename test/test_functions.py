# tests/test_functions.py

import pytest
from app.functions import login_user, perform_addition, get_api_data

# Test untuk Fungsi 1: Login
def test_successful_login():
    result = login_user("user", "123")
    assert result["status"] == "success"
    assert "Login successful" in result["message"]

def test_failed_login():
    result = login_user("admin", "wrong_pass")
    assert result["status"] == "failure"
    assert "Invalid credentials" in result["message"]

# Test untuk Fungsi 2: Penjumlahan
def test_addition_positive_numbers():
    assert perform_addition(5, 3) == 8

def test_addition_negative_numbers():
    assert perform_addition(-5, 2) == -3

# Test untuk Fungsi 3: Pengambilan Data API (Mocking diperlukan untuk pengujian nyata,
# tapi kita gunakan URL nyata sederhana untuk simulasi CI)
@pytest.mark.skip(reason="Skipping live API test for speed/reliability in CI simulation.")
def test_get_api_data_success():
    # Gunakan API publik sederhana
    url = "https://jsonplaceholder.typicode.com/todos/1" 
    result = get_api_data(url)
    assert result["status"] == "success"
    assert "data" in result
    assert result["data"]["id"] == 1
    
def test_get_api_data_failure_404():
    # URL yang pasti gagal (404)
    url = "https://jsonplaceholder.typicode.com/404-not-found"
    result = get_api_data(url)
    assert result["status"] == "failure"
    assert "Client Error" in result["error"] or "404" in result["error"]