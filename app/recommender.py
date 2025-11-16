from typing import Tuple, Dict

def recommend_policy(profile: Dict) -> Tuple[str, str]:
    age = profile["age"]
    has_car = profile["has_car"]
    family_size = profile["family_size"]
    health = profile["health_conditions"]
    income = profile["income"]

    if age > 40 or health:
        return ("Health Insurance",
                "Because of age or health conditions.")

    if has_car:
        return ("Auto Insurance",
                "You own a car.")

    if family_size > 2:
        return ("Family Life Insurance",
                "You have a big family.")

    if income > 100000:
        return ("Premium Life Insurance",
                "High income bracket.")

    return ("Basic Life Insurance",
            "General starter policy.")
