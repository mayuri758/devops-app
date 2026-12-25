from flask import Flask, render_template
import os
app = Flask(__name__)
@app.get("/")
def home():
    return render_template("index.html", title="Complete DevOps Project")
@app.get("/health")
def health():
    return {"status": "healthy"}, 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
