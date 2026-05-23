class User:
    def __init__(self, first_name, last_name, email, age):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.age = age
        self.login_attempts = 0
    def describe_user(self):
        print(f"Користувач: {self.first_name} {self.last_name}, Email: {self.email}, Вік: {self.age}")
    def greeting(self):
        print(f"Вітаємо на сайті, {self.first_name} {self.last_name}!")
    def increment_login_attempts(self):
        self.login_attempts += 1
    def reset_login_attempts(self):
        self.login_attempts = 0