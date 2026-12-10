import os
import sys
import requests
from flask import Flask, jsonify

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")

@app.get("/")
def home():
    return jsonify(message="P1 Flask OK", requests=requests.__version__)

if __name__ == "__main__":
       app.run(host="0.0.0.0", port=5000)
