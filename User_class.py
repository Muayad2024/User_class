class User:
    def __init__(self, first_name, last_name, tall_cm, age):
        self.first_name = first_name
        self.last_name = last_name
        self.tall_cm = tall_cm
        self.age = age 
        self.login_attempts = 0
    def describe_user(self):
        print(f'The user name is {self.first_name} {self.last_name} and his/her tall is {self.tall_cm} and his age is {self.age}')
    def greet_user(self):
        print(f'Hello {self.first_name} {self.last_name} I hope you have a good day')
    def increment_login_attempts(self):
        self.login_attempts += 1
    def reset_login_attempts(self):
        self.login_attempts = 0

"""muayad = User('Muayad', 'Elamin', 1.88, 36)
muayad.describe_user()
muayad.greet_user()
mardhiah = User('Mardhiah','Ibrahim', 1.66, 36)
mardhiah.describe_user()
mardhiah.greet_user()"""
marwan = User('Marwan', 'Elamin', 60, 0.6)
marwan.increment_login_attempts()
marwan.increment_login_attempts()
marwan.increment_login_attempts()
marwan.increment_login_attempts()
print(f'login_attempts: {marwan.login_attempts}')
marwan.reset_login_attempts()
print(f'login_attempts: {marwan.login_attempts}')


    


        
        


    