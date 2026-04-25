from flask import Flask, send_file

app = Flask(__name__)

@app.route("/")
def about():
    return send_file("a1.html")

@app.route("/skills")
def skills():
    return send_file("a3.html")

@app.route("/contact")
def contact():
    return send_file("a2.html")

@app.route("/style.css")
def style():
    return send_file("style.css")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)