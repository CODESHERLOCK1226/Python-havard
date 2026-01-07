fruits = [
    {"name": "Apple", "calories": "130"},
    {"name": "Banana", "calories": "110"},
    {"name": "Cantaloupe", "calories": "50"},
    {"name": "Grapefruit", "calories": "60"},
    {"name": "Grapes", "calories": "90"},
    {"name": "Honeydew Melon", "calories": "50"},
    {"name": "Kiwifruit", "calories": "90"},
    {"name": "Lemon", "calories": "15"},
    {"name": "Lime", "calories": "20"},
    {"name": "Nectarine", "calories": "60"},
    {"name": "Orange", "calories": "80"},
    {"name": "Peach", "calories": "60"},
    {"name": "Pear", "calories": "100"},
    {"name": "Pineapple", "calories": "50"},
    {"name": "Plums", "calories": "70"},
    {"name": "Strawberries", "calories": "50"},
    {"name": "Sweet Cherries", "calories": "100"},
    {"name": "Tangerine", "calories": "50"},
    {"name": "Watermelon", "calories": "80"},
]

x=input("Item: ").lower()
for item in fruits:
    if item["name"].lower()==x:
        print(f"Calories: {item["calories"]}")
        break

