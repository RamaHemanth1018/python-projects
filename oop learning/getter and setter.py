class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.password = password

    def say_hi_to_user(self,user):
        print(f"Hi {user.username}: How are you! its me {self.username}")

    def clean_email(self, user):
        return user.email.lower().strip()

    # this method is traditional method used in jave and c shop to protect a attribute. You could use get and set methods when the variable is protected or kept private
    # def get_user(self):
    #     return self._email
    #
    # def set_user(self, new_email):
    #     if "@" in new_email:
    #         self._email = new_email

#     this is python way of setting and getting attributes
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, new_email):
        if "@" in new_email:
            self._email = new_email


user1 = User("hemanth", "hemanth@gmail.com", "1234")
user2 = User("ameer", "ameer@gmail.com", "abcd")

user1.say_hi_to_user(user2)
user2.say_hi_to_user(user1)
print(user1.email)
user1.email = "rama@gmail.com"
print(user1.email)