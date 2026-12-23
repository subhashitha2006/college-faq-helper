

from flask import Flask, render_template, request
from rules_bot import get_answer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        question = request.form["question"]
        answer = get_answer(question)

    return render_template("index.html", answer=answer)


@app.route("/about")
def about():
    return "<h1>About College FAQ Helper</h1><p>Built by Subhashitha.</p>"


if __name__ == "__main__":
    app.run(debug=True)