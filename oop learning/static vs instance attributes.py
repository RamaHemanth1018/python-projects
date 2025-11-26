class User:
    user_count =0

    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.user_count +=1

    def display_user_details(self):
        print(f"Your username: {self.username}, your email: {self.email} and your user id: {User.user_count}")

user1 = User("hemanth", "hemanth@gmail.com")
user2 = User("ameer", "ameer@gmail.com")
print(User.user_count)
user1.display_user_details()
user2.display_user_details()