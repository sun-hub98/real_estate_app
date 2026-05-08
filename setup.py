import os

files = [
    "main.py",
    "models/__init__.py",
    "models/user.py",
    "models/property.py",
    "models/favorite.py",
    "services/__init__.py",
    "services/user_service.py",
    "services/property_service.py",
    "services/favourite_service.py",
    "data/__init__.py",
    "data/storage.py",
]

for path in files:
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w") as f:
        f.write("")
    print(f"Created: {path}")

print("\nAll files created successfully!")