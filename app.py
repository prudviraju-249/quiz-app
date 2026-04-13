from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secretkey123"

# Quiz Data
questions = [
    {
        "question": "What is the unit of force?",
        "options": ["Joule", "Pascal", "Newton", "Watt"],
        "answer": "Newton"
    },
    {
        "question": "Which vitamin is produced when sunlight hits the skin?",
        "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
        "answer": "Vitamin D"
    },
    {
        "question": "What is the main gas found in the air we breathe?",
        "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"],
        "answer": "Nitrogen"
    },
    {
        "question": "Which part of the cell contains genetic material?",
        "options": ["Cytoplasm", "Nucleus", "Cell membrane", "Ribosome"],
        "answer": "Nucleus"
    },
    {
        "question": "What is the speed of light?",
        "options": ["3 × 10^8 m/s", "3 × 10^6 m/s", "3 × 10^5 m/s", "3 × 10^7 m/s"],
        "answer": "3 × 10^8 m/s"
    },
    {
        "question": "Which planet has the most moons?",
        "options": ["Earth", "Mars", "Jupiter", "Venus"],
        "answer": "Jupiter"
    },
    {
        "question": "What is the pH value of pure water?",
        "options": ["5", "6", "7", "8"],
        "answer": "7"
    },
    {
        "question": "Which blood cells fight infections?",
        "options": ["Red blood cells", "White blood cells", "Platelets", "Plasma"],
        "answer": "White blood cells"
    },
    {
        "question": "What type of energy is stored in food?",
        "options": ["Kinetic Energy", "Thermal Energy", "Chemical Energy", "Electrical Energy"],
        "answer": "Chemical Energy"
    },
    {
        "question": "Which organ filters blood in the human body?",
        "options": ["Heart", "Kidney", "Lungs", "Brain"],
        "answer": "Kidney"
    }
]
@app.route("/")
def index():
    session.clear()
    session["score"] = 0
    session["q_index"] = 0
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "q_index" not in session:
        return redirect(url_for("index"))

    q_index = session["q_index"]

    if request.method == "POST":
        selected = request.form.get("option")

        if selected and selected == questions[q_index]["answer"]:
            session["score"] += 1

        session["q_index"] += 1
        return redirect(url_for("quiz"))

    if q_index >= len(questions):
        return redirect(url_for("result"))

    return render_template(
        "quiz.html",
        question=questions[q_index],
        q_num=q_index + 1,
        total=len(questions)
    )

@app.route("/result")
def result():
    if "score" not in session:
        return redirect(url_for("index"))

    return render_template(
        "result.html",
        score=session["score"],
        total=len(questions)
    )

if __name__ == "__main__":
    app.run(debug=True)