
class ChatRoom:
    def __init__(self):
        self.users = {}

    def add_user(self, user):

        if user.name not in self.users:
            self.users[user.name] = user
        else:
            print("Username already exists")

    def private_message(self, sender, recipient, message):
        if recipient in self.users:
            recipient_user = self.users[recipient]
            recipient_user.receive_message(sender, message)
        else:
            print("User does not exist")

    def public_message(self, sender,message):
        for user in self.users.values():
            if user.name != sender:
                user.receive_message(sender, message)


class User:
    def __init__(self, name, mediator):
        self.name = name
        self.mediator = mediator

    def receive_message(self,sender, message):
        print(f"{self.name} received message from:{sender}:{message}")

    def send_private(self, recipient, message):
        self.mediator.private_message(self.name,recipient, message)

    def send_public(self, message):
        self.mediator.public_message(self.name,message)
