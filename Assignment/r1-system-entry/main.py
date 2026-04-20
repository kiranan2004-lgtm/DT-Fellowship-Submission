def get_yes_no(question):
    while True:
        answer = input(question).strip().lower()
        if answer in ["yes", "no"]:
            return answer
        else:
            print("Please enter 'yes' or 'no'.")

# -------------------------------
# Decision Tree Function
# -------------------------------
def decision_tree():
    print("\n🧠 Running Decision Tree...\n")

    math = get_yes_no("Do you enjoy Mathematics? (yes/no): ")

    if math == "yes":
        coding = get_yes_no("Do you enjoy Coding? (yes/no): ")

        if coding == "yes":
            print("\n✅ Career: Data Science")
        else:
            print("\n✅ Career: Data Analysis")

    else:
        design = get_yes_no("Do you enjoy Creativity/Design? (yes/no): ")

        if design == "yes":
            print("\n✅ Career: UI/UX Design")
        else:
            business = get_yes_no("Do you enjoy Business/Communication? (yes/no): ")

            if business == "yes":
                print("\n✅ Career: Marketing / Product Management")
            else:
                print("\n✅ Career: General IT Roles")


# -------------------------------
# AI Agent Function
# -------------------------------
def ai_agent():
    print("\n🤖 Running AI Career Assistant...\n")

    user_input = input("Tell me about your interests: ").lower()

    if len(user_input) < 5:
        print("\n⚠️ Please provide more details.")
        return

    if "math" in user_input and "coding" in user_input:
        career = "Data Science"
        reason = "you like math and coding."

    elif "math" in user_input:
        career = "Data Analysis"
        reason = "you like math but not heavy coding."

    elif "design" in user_input or "creative" in user_input:
        career = "UI/UX Design"
        reason = "you enjoy creativity."

    elif "business" in user_input or "marketing" in user_input:
        career = "Marketing / Product Roles"
        reason = "you like business and communication."

    elif "problem solving" in user_input and "not coding" in user_input:
        career = "Business Analytics / Product Roles"
        reason = "you like solving problems but prefer less coding."

    else:
        career = "Explore different fields"
        reason = "your interests are not clear."

    print(f"\n🤖 Suggested Career: {career}")
    print(f"💡 Reason: Based on your input, {reason}")


# -------------------------------
# MAIN SYSTEM
# -------------------------------
def main():
    print("🚀 Career Recommendation System")
    print("Choose mode:")
    print("1. Decision Tree (Structured Logic)")
    print("2. AI Agent (Smart Assistant)")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        decision_tree()
    elif choice == "2":
        ai_agent()
    else:
        print("Invalid choice. Please restart.")


# Run the system
main()