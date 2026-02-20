from flask import Flask, request, jsonify, render_template
import sqlite3, os

app = Flask(__name__)
DB = os.environ.get("DB_PATH", "contacts.db")

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                name    TEXT NOT NULL,
                address TEXT,
                phone   TEXT
            )
        """)
        conn.commit()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/contacts", methods=["GET"])
def list_contacts():
    q = request.args.get("q", "")
    like = f"%{q}%"
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM contacts WHERE name LIKE ? OR address LIKE ? OR phone LIKE ? ORDER BY name",
            (like, like, like)
        ).fetchall()
    return jsonify([dict(r) for r in rows])

@app.route("/api/contacts", methods=["POST"])
def create_contact():
    data = request.json
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error": "Name is required"}), 400
    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO contacts (name, address, phone) VALUES (?,?,?)",
            (name, data.get("address",""), data.get("phone",""))
        )
        conn.commit()
        row = conn.execute("SELECT * FROM contacts WHERE id=?", (cur.lastrowid,)).fetchone()
    return jsonify(dict(row)), 201

@app.route("/api/contacts/<int:cid>", methods=["PUT"])
def update_contact(cid):
    data = request.json
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error": "Name is required"}), 400
    with get_db() as conn:
        conn.execute(
            "UPDATE contacts SET name=?, address=?, phone=? WHERE id=?",
            (name, data.get("address",""), data.get("phone",""), cid)
        )
        conn.commit()
        row = conn.execute("SELECT * FROM contacts WHERE id=?", (cid,)).fetchone()
    if not row:
        return jsonify({"error": "Not found"}), 404
    return jsonify(dict(row))

@app.route("/api/contacts/<int:cid>", methods=["DELETE"])
def delete_contact(cid):
    with get_db() as conn:
        conn.execute("DELETE FROM contacts WHERE id=?", (cid,))
        conn.commit()
    return jsonify({"ok": True})

if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
