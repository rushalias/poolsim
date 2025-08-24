from datetime import datetime
from flask import Flask

app = Flask(__name__)

@app.get("/")
def index():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Hello world - {now}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)