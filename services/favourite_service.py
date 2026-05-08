from data.storage import Storage
from models.favorite import Favorite


def save_favorite(user_id, property_id):
    fav = Favorite(user_id, property_id)
    Storage.favorites.append(fav)
    return fav