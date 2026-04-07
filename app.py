from llm_service import generate_meal_plan

print("🍽️ AI Meal Planner")

while True:
    goal = input("\nEnter goal (weight loss / muscle gain) or 'exit': ")

    if goal.lower() == "exit":
        print("👋 Exiting...")
        break

    preference = input("Enter preference (veg / non-veg): ")

    plan = generate_meal_plan(goal, preference)

    print("\n📋 Your Meal Plan:\n")
    print(plan)