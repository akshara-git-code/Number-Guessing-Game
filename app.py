
from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Game settings
game = {
    "secret_number": None,
    "attempts_left": 0,
    "max_attempts": 0,
    "difficulty": ""
}

DIFFICULTIES = {
    "easy": 10,
    "medium": 7,
    "hard": 5
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start_game():
    data = request.get_json()
    difficulty = data.get("difficulty", "medium").lower()

    if difficulty not in DIFFICULTIES:
        return jsonify({"error": "Invalid difficulty"}), 400

    attempts = DIFFICULTIES[difficulty]

    game["secret_number"] = random.randint(1, 100)
    game["attempts_left"] = attempts
    game["max_attempts"] = attempts
    game["difficulty"] = difficulty

    return jsonify({
        "message": "Game started!",
        "attempts_left": attempts,
        "difficulty": difficulty
    })


@app.route("/guess", methods=["POST"])
def check_guess():
    data = request.get_json()

    if game["secret_number"] is None:
        return jsonify({"error": "Start a new game first."}), 400

    try:
        guess = int(data.get("guess"))
    except (TypeError, ValueError):
        return jsonify({"error": "Enter a valid number."}), 400

    if not 1 <= guess <= 100:
        return jsonify({"error": "Enter a number between 1 and 100."}), 400

    if game["attempts_left"] <= 0:
        return jsonify({"error": "No attempts left. Start a new game."}), 400

    game["attempts_left"] -= 1
    secret = game["secret_number"]

    if guess == secret:
        game["secret_number"] = None
        return jsonify({
            "result": "win",
            "message": "🎉 Incredible! You guessed the number!",
            "attempts_left": game["attempts_left"]
        })

    if game["attempts_left"] == 0:
        game["secret_number"] = None
        return jsonify({
            "result": "lose",
            "message": f"Game over! The correct number was {secret}.",
            "attempts_left": 0
        })

    if guess < secret:
        message = "Too low! Try a higher number. 📈"
    else:
        message = "Too high! Try a lower number. 📉"

    return jsonify({
        "result": "continue",
        "message": message,
        "attempts_left": game["attempts_left"]
    })


if __name__ == "__main__":
    app.run(debug=True)
