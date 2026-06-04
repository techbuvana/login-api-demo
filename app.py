def login(username, password):
    if username == "admin" and password == "admin123":
        return "Login Success"
    else:
        return "Login Failed"
