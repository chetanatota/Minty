from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import bcrypt

app = Flask(__name__)
CORS(app)

# ---------------------------- DATABASE ---------------------------- #

def get_db():
    conn = sqlite3.connect("minty.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()

    # Users
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    # Categories
    c.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    # Budgets
    c.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            category TEXT,
            limit_amount REAL,
            month TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    # Transactions
    c.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            type TEXT,
            amount REAL,
            category TEXT,
            date TEXT,
            description TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------------------------- AUTH ---------------------------- #

@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    username = data["username"]
    password = data["password"]

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        conn = get_db()
        cur = conn.cursor()
        
        # Insert new user
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed))
        user_id = cur.lastrowid
        
        # Create default categories for new user
        default_categories = ['Groceries', 'Transport', 'Entertainment', 'Utilities', 'Salary', 'Other']
        for category in default_categories:
            cur.execute("INSERT INTO categories (user_id, name) VALUES (?, ?)", (user_id, category))
        
        conn.commit()
        conn.close()
        return jsonify({"message": "Signup successful"}), 200
    except:
        return jsonify({"error": "Username already exists"}), 400


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data["username"]
    password = data["password"]

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, password FROM users WHERE username=?", (username,))
    user = cur.fetchone()
    conn.close()

    if not user:
        return jsonify({"error": "Invalid username"}), 400

    if bcrypt.checkpw(password.encode(), user["password"]):
        return jsonify({"user_id": user["id"], "username": username})
    else:
        return jsonify({"error": "Incorrect password"}), 400

# ---------------------------- TRANSACTIONS ---------------------------- #

@app.route("/transactions/<int:user_id>", methods=["GET"])
def get_transactions(user_id):
    conn = get_db()
    rows = conn.execute("SELECT * FROM transactions WHERE user_id=? ORDER BY date DESC", (user_id,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/add_transaction", methods=["POST"])
def add_transaction():
    data = request.json
    conn = get_db()
    conn.execute("""
        INSERT INTO transactions (user_id, type, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (data["user_id"], data["type"], data["amount"], data["category"], data["date"], data.get("description", "")))
    conn.commit()
    conn.close()
    return jsonify({"message": "Transaction added"})


@app.route("/update_transaction/<int:tid>", methods=["PUT"])
def update_transaction(tid):
    data = request.json

    conn = get_db()
    conn.execute("""
        UPDATE transactions SET type=?, amount=?, category=?, date=?, description=?
        WHERE id=?
    """, (data["type"], data["amount"], data["category"], data["date"], data.get("description",""), tid))
    conn.commit()
    conn.close()
    return jsonify({"message": "Updated"})


@app.route("/delete_transaction/<int:tid>", methods=["DELETE"])
def delete_transaction(tid):
    conn = get_db()
    conn.execute("DELETE FROM transactions WHERE id=?", (tid,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"})

# ---------------------------- CATEGORIES ---------------------------- #

@app.route("/categories/<int:user_id>", methods=["GET"])
def get_categories(user_id):
    conn = get_db()
    rows = conn.execute("SELECT * FROM categories WHERE user_id=?", (user_id,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/add_category", methods=["POST"])
def add_category():
    data = request.json
    conn = get_db()
    conn.execute("INSERT INTO categories (user_id, name) VALUES (?, ?)",
                 (data["user_id"], data["name"]))
    conn.commit()
    conn.close()
    return jsonify({"message": "Category added"})


@app.route("/edit_category/<int:cid>", methods=["PUT"])
def edit_category(cid):
    name = request.json["name"]
    conn = get_db()
    conn.execute("UPDATE categories SET name=? WHERE id=?", (name, cid))
    conn.commit()
    conn.close()
    return jsonify({"message": "Updated"})


@app.route("/delete_category/<int:cid>", methods=["DELETE"])
def delete_category(cid):
    conn = get_db()
    conn.execute("DELETE FROM categories WHERE id=?", (cid,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"})

# ---------------------------- BUDGETS ---------------------------- #

@app.route("/budgets/<int:user_id>", methods=["GET"])
def get_budgets(user_id):
    conn = get_db()
    rows = conn.execute("SELECT * FROM budgets WHERE user_id=?", (user_id,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/add_budget", methods=["POST"])
def add_budget():
    data = request.json
    conn = get_db()
    conn.execute("""
        INSERT INTO budgets (user_id, category, limit_amount, month)
        VALUES (?, ?, ?, ?)
    """, (data["user_id"], data["category"], data["limit"], data["month"]))
    conn.commit()
    conn.close()
    return jsonify({"message": "Budget added"})


@app.route("/update_budget/<int:bid>", methods=["PUT"])
def update_budget(bid):
    data = request.json
    conn = get_db()
    conn.execute("""
        UPDATE budgets SET category=?, limit_amount=?, month=? WHERE id=?
    """, (data["category"], data["limit"], data["month"], bid))
    conn.commit()
    conn.close()
    return jsonify({"message": "Updated"})


@app.route("/delete_budget/<int:bid>", methods=["DELETE"])
def delete_budget(bid):
    conn = get_db()
    conn.execute("DELETE FROM budgets WHERE id=?", (bid,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"})

# ---------------------------- DASHBOARD ANALYTICS ---------------------------- #

@app.route("/analytics/<int:user_id>", methods=["GET"])
def analytics(user_id):
    conn = get_db()

    # Income
    income = conn.execute("""
        SELECT SUM(amount) as total FROM transactions
        WHERE user_id=? AND type='income'
    """, (user_id,)).fetchone()["total"] or 0

    # Expenses
    expenses = conn.execute("""
        SELECT SUM(amount) as total FROM transactions
        WHERE user_id=? AND type='expense'
    """, (user_id,)).fetchone()["total"] or 0

    # Spending by category
    rows = conn.execute("""
        SELECT category, SUM(amount) AS total 
        FROM transactions WHERE user_id=? AND type='expense'
        GROUP BY category
    """, (user_id,)).fetchall()

    conn.close()

    return jsonify({
        "income": income,
        "expenses": expenses,
        "savings": income - expenses,
        "spending_by_category": {r["category"]: r["total"] for r in rows}
    })


# Run server
if __name__ == "__main__":
    app.run(debug=True)
