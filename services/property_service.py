from data.storage import Storage
from models.property import Property


def add_property(title, price, location, owner_id):
    prop = Property(len(Storage.properties) + 1, title, price, location, owner_id)
    Storage.properties.append(prop)
    return prop


def approve_property(prop_id):
    for prop in Storage.properties:
        if prop.id == prop_id:
            prop.status = "approved"
            return prop


def get_all_approved():
    return [p for p in Storage.properties if p.status == "approved"]