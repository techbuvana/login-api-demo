from app import login

def test_login_success():
    assert login("admin", "admin123") == "Login Success"

def test_login_fail():
    assert login("user", "wrong") == "Login Failed"
