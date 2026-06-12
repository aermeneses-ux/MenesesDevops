from flask import Flask, jsonify
import os
import psycopg2


APP_NAME = os.getenv("APP_NAME", "FlaskAppMeneses")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
DB_NAME = os.getenv("POSTGRES_DB", "empresa")
DB_USER = os.getenv("POSTGRES_USER", "admin")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "admin123")
DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")

app = Flask(__name__)

def get_connection():
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        return conn
    except Exception as e:
        return None

@app.route("/")
def index():
    conn = get_connection()
    status = "Conectado " if conn else "Error "
    return jsonify({
        "app_name": APP_NAME,
        "version": APP_VERSION,
        "db_status": status
    })

@app.route("/productos")
def productos():
    conn = get_connection()
    if not conn:
        return jsonify({"error": "No se pudo conectar a la base de datos"}), 500
    cur = conn.cursor()
    cur.execute("SELECT * FROM productos;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
