class User:
    def __init__(self, first_name, last_name, tall_cm, age):
        self.first_name = first_name
        self.last_name = last_name
        self.tall_cm = tall_cm
        self.age = age 
    def describe_user(self):
        print(f'The user name is {self.first_name} {self.last_name} and his/her tall is {self.tall_cm} and his age is {self.age}')
    def greet_user(self):
        print(f'Hello {self.first_name} {self.last_name} I hope you have a good day')
muayad = User('Muayad', 'Elamin', 1.88, 36)
muayad.describe_user()
muayad.greet_user()
mardhiah = User('Mardhiah','Ibrahim', 1.66, 36)
mardhiah.describe_user()
mardhiah.greet_user()

    


        
        


    