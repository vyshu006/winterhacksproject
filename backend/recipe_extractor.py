import re
import json
ingredients = {
    "tel": "Oil",
    "ghee": "Ghee",
    "pyaaz": "Onion",
    "tamatar": "Tomato",
    "namak": "Salt",
    "haldi": "Turmeric",
    "jeera": "Cumin",
    "rai": "Mustard seeds",
    "adrak": "Ginger",
    "lahsun": "Garlic",
    "dhaniya": "Coriander",
    "hari mirch": "Green chilli",
    "paneer": "Paneer",
    "प्याज": "Onion",
    "टमाटर": "Tomato",
    "नमक": "Salt",
    "लेटस": "Lettuce",
    "लेट्यूस": "Lettuce",
    "लहसुन": "Garlic",
    "अदरक": "Ginger",
    "हरे प्याज": "Green onion",
    "चावल का आटा": "Rice flour",
    "पानी": "Water",
    "चिली फ्लेक्स": "Chilli flakes",
    "लाल मिर्च": "Red chilli",
    "धनिया": "Coriander",
    "हल्दी": "Turmeric"
}
quantity_patterns = {
    "थोड़ा सा": "Approximate",
    "थोड़ी सी": "Approximate",
    "थोड़ा": "Approximate",
    "एक चम्मच": "Approximate",
    "दो चम्मच": "Approximate",
    "एक": "Exact",
    "दो": "Exact",
    "तीन": "Exact",
    "thoda sa": "Approximate",
    "thodi si": "Approximate",
    "do chammach": "Approximate",
    "ek chammach": "Approximate",
    "ek": "Exact",
    "do": "Exact"
}
action_patterns = {
    "डालेंगे": "Add",
    "डालकर": "Add",
    "डाल": "Add",
    "मिलाएं": "Mix",
    "मिलाकर": "Mix",
    "मिलाने": "Mix",
    "काट": "Chop",
    "धोकर": "Wash",
    "धो": "Wash",
    "पका": "Cook",
    "पीस": "Grind",
    "छोड़ देना": "Rest",
    "छोड़ दें": "Rest",
    "लगाकर": "Apply",
    "garam karenge": "Heat",
    "daalenge": "Add",
    "milayenge": "Mix",
    "bhunenge": "Roast",
    "pakayenge": "Cook"
}
def extract_recipe(transcript):

    sentences = re.split(r'[.!?\n]+', transcript.lower())

    found_ingredients = []
    recipe_steps = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        step_ingredients = []
        step_actions = []
        matched_aliases = []

        # Match longer ingredient names first
        for hindi_name, english_name in sorted(
            ingredients.items(),
            key=lambda item: len(item[0]),
            reverse=True
        ):

            if hindi_name in sentence and not any(
                existing in hindi_name or hindi_name in existing
                for existing in matched_aliases
            ):

                matched_aliases.append(hindi_name)

                quantity = "Not specified"
                quantity_type = "Unspecified"

                for phrase, q_type in quantity_patterns.items():

                    position = sentence.find(hindi_name)
                    before_ingredient = sentence[:position].strip()

                    if before_ingredient.endswith(phrase):
                        quantity = phrase
                        quantity_type = q_type
                        break

                ingredient_data = {
                    "name": english_name,
                    "quantity": quantity,
                    "quantity_type": quantity_type
                }

                if not any(x["name"] == english_name for x in step_ingredients):
                    step_ingredients.append(ingredient_data)

                if not any(x["name"] == english_name for x in found_ingredients):
                    found_ingredients.append(ingredient_data)

        # Detect cooking actions
        for phrase, action in action_patterns.items():

            if phrase in sentence and action not in step_actions:
                step_actions.append(action)

        # Create recipe step
        if step_ingredients or step_actions:

            recipe_steps.append({
                "instruction": sentence,
                "timestamp": None,
                "ingredients": step_ingredients,
                "actions": step_actions
            })

    return {
        "recipe_name": "Hindi Recipe",
        "language": "Hindi",
        "ingredients": found_ingredients,
        "steps": recipe_steps
    }

if __name__ == "__main__":

    with open("sample_data/transcript.txt", "r", encoding="utf-8") as file:
        transcript = file.read()

    result = extract_recipe(transcript)

    print(json.dumps(result, indent=4, ensure_ascii=False))

    with open("sample_data/extracted_recipe.json", "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    print("\nActual video recipe extracted successfully!")



