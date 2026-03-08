import os
import time
from flask import Flask
from redis import Redis
import psycopg2

app = Flask(__name__)

# Service names 'cache' and 'database' must match your docker-compose.yml
cache = Redis(host='cache', port=6379)

@app.route('/')
def test_connection():
    try:
        # 1. Test Redis (Increments a counter)
        visits = cache.incr('hits')
        
        # 2. Test Postgres
        # We connect inside the route to handle "Postgres not ready yet" errors gracefully
        conn = psycopg2.connect(
            host="database",
            database="postgres",
            user="admin",
            password="library_pass"
        )
        cur = conn.cursor()
        cur.execute('SELECT version();')
        db_version = cur.fetchone()
        cur.close()
        conn.close()

        return f"""
        <h1>Success!</h1>
        <p><b>Redis Stat:</b> This page has been viewed {visits} times.</p>
        <p><b>Postgres Stat:</b> Connected to {db_version[0]}</p>
        """

    except Exception as e:
        # If the DB is still booting up, this message will show instead of a Code 1 crash
        return f"<h1>Waiting for Services...</h1><p>Error: {e}</p><p>Try refreshing in 5 seconds!</p>", 500

# THIS IS THE CRITICAL PART: 
# It keeps the container alive and listens to the outside world
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)