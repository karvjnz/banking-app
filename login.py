def login(username, password):
    if username == "admin" and password == "password123":
        print(f"Welcome {username}")
        print("Login Successful")
    else:
        print("Invalid Username or Password")


if __name__ == "__main__":
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    login(username, password)