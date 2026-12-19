
from guizero import App, Text

app = App(title="Haiku", bg= "black", width=360, height=160)
message = Text(app,
    text = "Loops within loops again",
    color = "white",
    font = "Arial"
    )
second_message = Text(app,
    text = "A silent function returns",
    color = "white",
    font = "Arial"
    )
third_message = Text(app,
    text ="The logic is clear",
    color="white",
    font="Arial"
    )

# TODO: Show the message with a Text widget

# TODO: Style it with bg, color, font, and italic

app.display()
