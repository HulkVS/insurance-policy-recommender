from app.recommender import recommend_policy
from app.database import init_db, save_user

def get_bool(prompt):
    while True:
        value = input(f"{prompt} (yes/no): ").lower()
        if value in ["yes", "y"]:
            return True
        if value in ["no", "n"]:
            return False
        print("Enter yes or no.")

def main():
    init_db()
    print("\n--- Insurance Policy Recommendation ---\n")

    name = input("Your name: ").strip()
    age = int(input("Your age: ").strip())
    car = get_bool("Do you own a car?")
    family = int(input("Family size: ").strip())
    health = get_bool("Any health issues?")
    income = float(input("Your annual income: ").strip())

    profile = {
        "name": name,
        "age": age,
        "has_car": car,
        "family_size": family,
        "health_conditions": health,
        "income": income
    }

    policy, reason = recommend_policy(profile)

    # Save to DB
    save_user(profile, policy)

    print("\nRecommended Policy:", policy)
    print("Reason:", reason)
    print("Your data has been saved!")

if __name__ == "__main__":
    main()
