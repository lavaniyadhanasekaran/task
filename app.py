from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

# 🔑 Supabase Postgres connection string
DATABASE_URL = "postgresql://postgres.qahiqascgewwpychgzxv:kalarani1802@aws-1-ap-southeast-1.pooler.supabase.com:6543/postgres"

# Global connection
conn = None

def get_connection():
    global conn
    if conn is None or conn.closed != 0:
        conn = psycopg2.connect(DATABASE_URL)
        conn.autocommit = True
    return conn


@app.route('/')
def home():
    return jsonify({"message": "Flask API with Supabase is running!"})


# 📌 Fetch all details
@app.route('/details', methods=['GET'])
def get_details():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM details;")
        rows = cur.fetchall()
        cur.close()
        return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)})


# 📌 Insert new record
@app.route('/add', methods=['POST'])
def add_detail():
    try:
        conn = get_connection()
        data = request.get_json()
        name = data.get("name")
        email = data.get("email")

        if not name or not email:
            return jsonify({"error": "Name and Email are required"}), 400

        cur = conn.cursor()
        cur.execute("INSERT INTO details (name, email) VALUES (%s, %s) RETURNING id;", (name, email))
        new_id = cur.fetchone()[0]
        cur.close()

        return jsonify({"message": "Record added successfully", "id": new_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
