from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------- Decision Tree ----------------
def decision_tree_logic(math, coding, design, business):
    if math == "yes":
        if coding == "yes":
            return "Data Science"
        else:
            return "Data Analysis"
    else:
        if design == "yes":
            return "UI/UX Design"
        else:
            if business == "yes":
                return "Marketing / Product Management"
            else:
                return "General IT Roles"

# ---------------- AI Agent ----------------
def ai_agent_logic(user_input):
    user_input = user_input.lower()

    if "math" in user_input and "coding" in user_input:
        return "Data Science (You like math + coding)"
    elif "math" in user_input:
        return "Data Analysis (You like math)"
    elif "design" in user_input or "creative" in user_input:
        return "UI/UX Design (Creative interest)"
    elif "business" in user_input:
        return "Marketing / Product Roles"
    elif "problem solving" in user_input and "not coding" in user_input:
        return "Business Analytics / Product Roles"
    else:
        return "Explore different domains"

# ---------------- Routes ----------------
@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        mode = request.form.get("mode")

        if mode == "tree":
            result = decision_tree_logic(
                request.form.get("math"),
                request.form.get("coding"),
                request.form.get("design"),
                request.form.get("business"),
            )

        elif mode == "ai":
            user_input = request.form.get("input_text")
            result = ai_agent_logic(user_input)

    return render_template("index.html", result=result or "")


if __name__ == "__main__":
    app.run(debug=True)