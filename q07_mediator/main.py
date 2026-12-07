from chatroom import User
from chatroom import ChatRoom

room = ChatRoom()

daniel = User('Daniel', room)
niki = User('Niki', room)
alice = User('Alice', room)
jason = User('Jason', room)

room.add_user(daniel)
room.add_user(niki)
room.add_user(alice)
room.add_user(jason)

daniel.send_private('Niki', 'Hey how are you?')
daniel.send_public('Heyyy sup?')