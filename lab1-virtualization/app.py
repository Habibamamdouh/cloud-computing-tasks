from flask import Flask
import time, random

app = Flask(__name__)

@app.route('/')
def hello():
    delay = random.expovariate(10)
    time.sleep(delay)
    return f"Response after {delay*1000:.0f}ms"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
