from idlelib.multicall import MC_ENTER

from guizero import App, Text

app = App(title="Haiku", bg="blue", width=400, height=300,)
message = Text(app,
    text="Hello",
    size=24,
    font="Arial",
    color="black",
    bg="red",
    width=400,
    height=30)
app.display()
