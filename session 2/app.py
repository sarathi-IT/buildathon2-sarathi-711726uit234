from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return "<h1>Hello from Flask! 👋</h1>"
@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"
@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"
if __name__ == "__main__":
    app.run(debug=True, port=8000)