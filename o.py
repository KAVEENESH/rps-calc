from tkinter import *
from PIL import Image, ImageTk
import random
a = Tk()
a.title('RPS')
a.configure(bg='light blue')
a.geometry('650x400')
b = Image.open('download.jpeg')
b = b.resize((300, 300))
image = ImageTk.PhotoImage(b)
c = Label(a, image=image, bg='light blue')
c.image = image
c.pack()
d = Entry(a)
d.pack(pady=10)
g = Label(a, text="", bg='light blue')
g.pack(pady=10)
def check():
    user = d.get().lower()
    computer = random.choice(['rock', 'paper', 'scissors'])
    if user not in ['rock', 'paper', 'scissors']:
        g.config(text="Type rock, paper, or scissors")
        return
    if user == computer:
        result = "DRAW "
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        result = "YOU WON "
    else:
        result = "YOU LOST "
    g.config(text=f"Computer chose: {computer}\n{result}")
btn = Button(a, text="Play", font=("Arial", 14), command=check)
btn.pack()
a.mainloop()