from flask import Flask
import psycopg2

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host="db",  # 👈 nombre del servicio en docker-compose
        database="mi_db",
        user="user",
        password="password"
    )
    return conn

@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        result = cur.fetchone()
        cur.close()
        conn.close()
        return f"DB conectada correctamente: {result}"
    except Exception as e:
        return f"Error conectando a DB: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)