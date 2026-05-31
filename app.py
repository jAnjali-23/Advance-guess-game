from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Store game data
secret_number = random.randint(1, 100)
attempts = 0
high_score = 0


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/guess", methods=["POST"])
def guess():
    global secret_number, attempts, high_score

    data = request.get_json()
    user_guess = int(data["guess"])

    attempts += 1

    if user_guess < secret_number:
        return jsonify({
            "result": "Too Low!",
            "attempts": attempts
        })

    elif user_guess > secret_number:
        return jsonify({
            "result": "Too High!",
            "attempts": attempts
        })

    else:
        score = max(100 - attempts * 10, 10)

        if score > high_score:
            high_score = score

        response = {
            "result": "Correct Number!",
            "attempts": attempts,
            "score": score,
            "high_score": high_score
        }

        secret_number = random.randint(1, 100)
        attempts = 0

        return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True)