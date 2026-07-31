from flask import Flask, jsonify, request
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__)

DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "expenses.json"
)


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []




def save_expenses(expenses):
    """Save expenses to JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)



@app.route("/")
def home():
    return jsonify({
        "message": "Smart Expense Tracker API"
    })





@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    required_fields = ["title", "amount", "category", "date"]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    title = str(data["title"]).strip()
    category = str(data["category"]).strip()

    if not title:
        return jsonify({"error": "Title cannot be empty"}), 400

    if not category:
        return jsonify({"error": "Category cannot be empty"}), 400

    try:
        amount = float(data["amount"])
        if amount <= 0:
            raise ValueError
    except:
        return jsonify({"error": "Amount must be greater than 0"}), 400

    try:
        datetime.strptime(data["date"], "%Y-%m-%d")
    except:
        return jsonify({"error": "Date must be YYYY-MM-DD"}), 400

    expense = {
        "id": str(uuid.uuid4()),
        "title": title,
        "amount": amount,
        "category": category,
        "date": data["date"]
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)

    return jsonify({
        "message": "Expense added successfully",
        "expense": expense
    }), 201


@app.route("/expenses", methods=["GET"])
def get_expenses():
    expenses = load_expenses()

    category = request.args.get("category")

    if category:
        expenses = [
            expense
            for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return jsonify(expenses), 200


@app.route("/expenses/total", methods=["GET"])
def total_expenses():
    expenses = load_expenses()

    overall = sum(expense["amount"] for expense in expenses)

    by_category = {}

    for expense in expenses:
        category = expense["category"]

        by_category[category] = (
            by_category.get(category, 0)
            + expense["amount"]
        )

    return jsonify({
        "overall": overall,
        "by_category": by_category
    }), 200


@app.route("/expenses/<expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)

            return jsonify({
                "message": "Expense deleted successfully"
            }), 200

    return jsonify({
        "error": "Expense not found"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)