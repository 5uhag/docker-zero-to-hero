from flask import Flask
from redis import Redis
import os

app = Flask(__name__)
# Connect to Redis. Hostname is 'redis' because that's the service name in docker-compose.yml
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    try:
        redis.incr('hits')
        count = redis.get('hits').decode('utf-8')
        return f"Hello World! I have been seen {count} times.\n"
    except Exception as e:
        return f"Error connecting to Redis: {str(e)}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
