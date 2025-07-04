# demo.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "✅ 项目部署成功！"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)