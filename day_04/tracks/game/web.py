from flask import Flask, render_template
from desktop import create_sample_party
app = Flask(__name__)
party = create_sample_party()
@app.get("/")
def home():
    return render_template("index.html")

@app.get("/characters")
def characters():
    return render_template("list.html", characters=party.items)

@app.get("/characters/<character_id>")
def characters_id(character_id):

    if character_id is None:
        return "Character not found", 404

    return render_template("details.html", character=party.find(character_id))


if __name__ == "__main__":
    app.run(debug=True)