import os
from flask import Flask
import time
import redis
import psycopg2

app = Flask(__name__)

time.sleep(10)

redis_host = os.getenv("REDIS_HOST", "localhost")

Host = os.getenv("POSTGRES_HOST", "localhost")
User = os.getenv("POSTGRES_USER", "localhost")
Password = os.getenv("POSTGRES_PASSWORD", "localhost")
Db = os.getenv("POSTGRES_DB", "localhost")

cache = redis.Redis(host=redis_host, port=6379)

postgres = psycopg2.connect(host=Host, user=User, password=Password, dbname=Db)
cursor = postgres.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS historico (id SERIAL PRIMARY KEY, data TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
postgres.commit()

@app.route("/")
def index():
    valor = cache.incr("visitas")
    cursor.execute("INSERT INTO historico DEFAULT VALUES")
    postgres.commit()
    return f"Visitante número: {valor}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)