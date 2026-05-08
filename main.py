from services.user_service import create_user
from services.property_service import add_property, approve_property, get_all_approved
from services.favourite_service import save_favorite
from data.storage import Storage
from data.database import save_data


def main():
    Storage.load()

    while True:
        print("\n1. Create User")
        print("2. Add Property")
        print("3. Approve Property")
        print("4. View Properties")
        print("5. Save Favorite")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            role = input("Role: ")
            create_user(name, email, role)
            save_data(Storage.users, Storage.properties, Storage.favorites)

        elif choice == "2":
            title = input("Title: ")
            price = int(input("Price: "))
            location = input("Location: ")
            owner_id = int(input("Owner ID: "))
            add_property(title, price, location, owner_id)
            save_data(Storage.users, Storage.properties, Storage.favorites)

        elif choice == "3":
            prop_id = int(input("Property ID: "))
            approve_property(prop_id)
            save_data(Storage.users, Storage.properties, Storage.favorites)

        elif choice == "4":
            props = get_all_approved()
            if props:
                for p in props:
                    print(p)
            else:
                print("No approved properties yet!")

        elif choice == "5":
            user_id = int(input("User ID: "))
            property_id = int(input("Property ID: "))
            save_favorite(user_id, property_id)
            save_data(Storage.users, Storage.properties, Storage.favorites)

        elif choice == "6":
            break


if __name__ == "__main__":
    main()