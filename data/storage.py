from data.database import load_data
from models.user import User
from models.property import Property
from models.favorite import Favorite


class Storage:
    users = []
    properties = []
    favorites = []

    @classmethod
    def load(cls):
        users, properties, favorites = load_data()

        cls.users = [
            User(u["id"], u["name"], u["email"], u["role"])
            for u in users
        ]

        cls.properties = [
            Property(p["id"], p["title"], p["price"], p["location"], p["owner_id"], p["status"])
            for p in properties
        ]

        cls.favorites = [
            Favorite(f["user_id"], f["property_id"])
            for f in favorites
        ]