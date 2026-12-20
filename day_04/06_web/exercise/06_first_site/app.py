# TODO: Import Flask and escape (from markupsafe)
from flask import Flask
from markupsafe import escape

# TODO: Create the app
app = Flask(__name__)

# TODO: "/" returns "Welcome to my site"
@app.get("/")
def home():
    return "Welcome to my site"

# TODO: "/about" returns one sentence about you
@app.get("/about")
def about():
    return "I am a multi-passionate person"
# TODO: "/hello/<name>" returns "Hello, <name>!" with the name escaped
@app.get("/hello/<name>")
def my_name(name):
    return f"Hello, {escape(name)}!"

# TODO: Run the app only when this file runs directly
if __name__ == "__main__":
    app.run(debug=True)
