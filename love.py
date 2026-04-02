import tkinter as tk
import random

# Window setup
root = tk.Tk()
root.title("Love Animation 💙")
root.geometry("800x600")
root.configure(bg="black")

canvas = tk.Canvas(root, width=800, height=600, bg="black", highlightthickness=0)
canvas.pack()

messages = ["I love you 💙", "Love you bbe 💙", "I love you ❤️"]

texts = []

# Create floating texts
for _ in range(40):
    x = random.randint(0, 800)
    y = random.randint(0, 600)
    text = canvas.create_text(
        x, y,
        text=random.choice(messages),
        fill="#aeefff",
        font=("Arial", random.randint(10, 20))
    )
    speed = random.uniform(0.5, 2)
    texts.append((text, speed))


def animate():
    for text, speed in texts:
        canvas.move(text, 0, -speed)
        x, y = canvas.coords(text)

        # Reset when going off screen
        if y < 0:
            canvas.coords(text, random.randint(0, 800), 600)

    root.after(30, animate)


animate()
root.mainloop()