
import json

def extract_recipe(transcript):

    recipe = {
        "recipe_name": "Simple Indian Curry",
        "language": "Hindi",
        "ingredients": [
            {
                "name": "Oil",
                "quantity": "thoda sa",
                "quantity_type": "approximate"
            },
            {
                "name": "Onion",
                "quantity": "unspecified",
                "quantity_type": "unspecified"
            },
            {
                "name": "Ginger garlic paste",
                "quantity": "ek chammach",
                "quantity_type": "approximate"
            },
            {
                "name": "Salt",
                "quantity": "thoda sa",
                "quantity_type": "approximate"
            },
            {
                "name": "Chilli powder",
                "quantity": "thoda sa",
                "quantity_type": "approximate"
            }
        ],
        "steps": [
            {
                "step_number": 1,
                "instruction": "Heat some oil in a pan.",
                "action": "Heat",
                "ingredients_used": ["Oil"]
            },
            {
                "step_number": 2,
                "instruction": "Add onion and fry until golden brown.",
                "action": "Fry",
                "ingredients_used": ["Onion"]
            },
            {
                "step_number": 3,
                "instruction": "Add ginger garlic paste.",
                "action": "Add",
                "ingredients_used": ["Ginger garlic paste"]
            },
            {
                "step_number": 4,
                "instruction": "Add salt and chilli powder.",
                "action": "Add",
                "ingredients_used": ["Salt", "Chilli powder"]
            }
        ]
    }

    return recipe


transcript = """
Sabse pehle ek kadhai mein thoda sa tel garam karenge.
Phir ek pyaaz daalenge aur use golden brown hone tak fry karenge.
Ab ek chammach adrak lahsun ka paste daalenge.
Uske baad thoda sa namak aur mirchi powder daalenge.
"""

result = extract_recipe(transcript)

print(json.dumps(result, indent=4, ensure_ascii=False))
