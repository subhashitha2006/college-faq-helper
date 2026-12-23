from flask import Flask, render_template, request
from rules_bot import get_answer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "")
        answer = get_answer(question)

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )

if __name__ == "__main__":
    app.run(debug=True)