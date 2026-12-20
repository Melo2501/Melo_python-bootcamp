from flask import Flask, render_template
from desktop import create_sample_party
app = Flask(__name__)
party = create_sample_party()
@app.get("/")
def home():
    return render_template("index.html")

@app.get("/characters")
def characters():
    return render_template("list.html")

@app.get("/characters/<character_id>")
def characters_id(character_id):
    return render_template("details.html")

if __name__ == "__main__":
    app.run(debug=True)