from data.storage import Storage
from models.user import User


def create_user(name, email, role):
    user = User(len(Storage.users) + 1, name, email, role)
    Storage.users.append(user)
    return user