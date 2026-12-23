
from flask import Flask, jsonify, request
from flask_cors import CORS
from flashcard import Flashcard
import json
import os

app = Flask(__name__)
CORS(app)

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
DATA_FILE = os.path.join(DATA_DIR, "flashcards.json")

os.makedirs(DATA_DIR, exist_ok=True)


def load_flashcards():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_flashcards(flashcards):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(flashcards, file, indent=4, ensure_ascii=False)


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "message": "Smart Flashcard API is running!"
    })


@app.route("/api/flashcards", methods=["GET"])
def get_flashcards():
    return jsonify(load_flashcards())


@app.route("/api/flashcards", methods=["POST"])
def create_flashcard():
    data = request.get_json(silent=True) or {}

    question = str(data.get("question", "")).strip()
    answer = str(data.get("answer", "")).strip()
    category = str(data.get("category", "General")).strip() or "General"

    if not question or not answer:
        return jsonify({
            "success": False,
            "message": "Question and answer are required."
        }), 400

    flashcards = load_flashcards()

    card = Flashcard(
        question=question,
        answer=answer,
        category=category
    )

    flashcards.append(card.to_dict())
    save_flashcards(flashcards)

    return jsonify({
        "success": True,
        "message": "Flashcard created successfully!",
        "flashcard": card.to_dict()
    }), 201


@app.route("/api/flashcards/<card_id>/review", methods=["PATCH"])
def review_flashcard(card_id):
    flashcards = load_flashcards()

    for card in flashcards:
        if str(card.get("id")) == card_id:
            card["reviewed"] = True
            save_flashcards(flashcards)

            return jsonify({
                "success": True,
                "message": "Flashcard marked as reviewed.",
                "flashcard": card
            })

    return jsonify({
        "success": False,
        "message": "Flashcard not found."
    }), 404


@app.route("/api/flashcards/<card_id>", methods=["DELETE"])
def delete_flashcard(card_id):
    flashcards = load_flashcards()

    updated_cards = [
        card for card in flashcards
        if str(card.get("id")) != card_id
    ]

    if len(updated_cards) == len(flashcards):
        return jsonify({
            "success": False,
            "message": "Flashcard not found."
        }), 404

    save_flashcards(updated_cards)

    return jsonify({
        "success": True,
        "message": "Flashcard deleted successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
