from user import User
class Privileges:
    def __init__(self):
        self.privileges = ["Allowed to add message", "Allowed to delete users", "Allowed to ban users"]
    def show_privileges(self):
        print(f"Привілеї адміністратора: {self.privileges}")
class Admin(User):
    def __init__(self, first_name, last_name, email, age):
        super().__init__(first_name, last_name, email, age)
        self.priv = Privileges()