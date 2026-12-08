
from flask import Flask, render_template, request
from test_generator import generate_test_cases

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    test_cases = []
    error = ""

    if request.method == "POST":

        user_input = request.form.get("numbers", "")

        try:
            numbers = [
                int(value.strip())
                for value in user_input.split(",")
            ]

            test_cases = generate_test_cases(numbers)

        except ValueError:
            error = "Please enter valid numbers separated by commas."

    return render_template(
        "index.html",
        test_cases=test_cases,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
