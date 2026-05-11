from tkinter import Tk, Canvas, PhotoImage, Button
from requests import get


def get_quote() -> None:
    with get(url="https://api.kanye.rest") as response:
        data = response.json()
        canvas.itemconfig(quote_text, text=data["quote"])


window: Tk = Tk()
window.title("Kanye Says")
window.config(padx=50, pady=50)

canvas: Canvas = Canvas(width=300, height=414)
background_img: PhotoImage = PhotoImage(file="images/background.png")
canvas.create_image(150, 207, image=background_img)
quote_text: Canvas = canvas.create_text(
    150,
    207,
    text="",
    width=250,
    font=("Arial", 20, "bold"),
    fill="black",
)
canvas.grid(row=0, column=0)

kanye_img: PhotoImage = PhotoImage(file="images/kanye.png")
kanye_button: Button = Button(
    image=kanye_img, highlightthickness=0, command=get_quote, borderwidth=0
)
kanye_button.grid(row=1, column=0)

get_quote()
window.mainloop()
