from flask import Flask, jsonify, request
import psycopg2

import os

from dotenv import load_dotenv



load_dotenv()



app = Flask(__name__)



# Database connection

def get_db_connection():

    conn = psycopg2.connect(os.getenv("DATABASE_URL"))

    return conn





@app.route("/")

def home():

    return {"message": "Flask API with Supabase is running!"}





# ✅ GET all users

@app.route("/details", methods=["GET","POST"])

def get_details():

    if request.method == "POST":
        # --- This is new: handle POST and add entry to DB ---
        data = request.get_json()
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO details (first_name, last_name, email, phone_number, about_us) VALUES (%s, %s, %s, %s, %s)",
            (
                data.get("first_name"),
                data.get("last_name"),
                data.get("email"),
                data.get("phone_number"),
                data.get("about_us")
            )
        )
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"status": "success"}), 201

    print("✅ /details route hit")

    conn = get_db_connection()

    cur = conn.cursor()

    cur.execute("SELECT id, first_name, last_name, email, phone_number, about_us FROM details;")

    rows = cur.fetchall()

    cur.close()

    conn.close()



    details= []

    for row in rows:

        details.append({

            "first_name": row[1],       

            "last_name": row[2],

            "email": row[3],

            "phone_number": row[4],

            "about_us": row[5]

        })



    return jsonify(details)





if __name__ == "__main__":

    app.run(debug=True,port=5000)
