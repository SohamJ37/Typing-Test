from tkinter import Tk, Button, Canvas, Text
from PIL import Image, ImageTk
from text_manager import TextManager

window = Tk()
window.geometry("1200x600")
window.title("Typing Speed Test")

background_image = Image.open("./Background.jpeg")
resized_background_image = background_image.resize((1200, 600), Image.LANCZOS)
background_image_final = ImageTk.PhotoImage(resized_background_image)

canvas = Canvas(window)
canvas.create_image(0, 0, image=background_image_final, anchor="nw")

canvas.place(x=0, y=0, width=1200, height=600)


input_text = Text(font=("courier", 20, "normal"), width=1000, bg="#fffdd0", wrap="word")
input_text.place(x=100, y=200, width=1000, height=200)

input_text.focus_set()


text_manager = TextManager(canvas, window, input_text)
input_text.bind("<Return>", text_manager.display_text)


start_button = Button(input_text,
                text="START",
                bd=0.5,
                highlightthickness=0,
                bg="#fffdd0",
                command=text_manager.display_text)
start_button.place(x=950, y=170)

stop_button = Button(input_text,
                text="STOP",
                bd=0.5,
                highlightthickness=0,
                bg="#fffdd0",
                command=text_manager.end_run)
stop_button.place(x=914, y=170)

# input_text.insert("1.0", "Press Enter to start and to stop")


window.mainloop()
