import time
import redis
from flask import Flask
import os

app = Flask(__name__)
# Connects to Redis using the container name defined in Docker/Compose
cache = redis.Redis(host='db-service', port=6379)

def get_hit_count():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)

@app.route('/')
def hello():
    count = get_hit_count()
    container_id = os.uname()[1]
    return f"Bonjour ! Cette page a été vue {count} fois. Je suis le conteneur [{container_id}].\n"

if __name__ == "__main__":
    # This line starts the Flask server and keeps the process alive
    app.run(host="0.0.0.0", port=80)