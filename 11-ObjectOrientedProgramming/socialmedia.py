class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []

    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} added a new post: {content}")

    def display_timeline(self):
        print(f'Nazwa użytkownika: {self.username}, posty:')
        for i in range(len(self.posts)):
            print(f'{i + 1}. {self.posts[i]}')

profil = SocialMediaProfile("johndoe")
profil.add_post("Hello, world!")
profil.add_post("Had a great day at the park!")
profil.add_post("What's up, Natalie? How are you?")
profil.display_timeline()