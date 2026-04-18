from tkinter import *
from Randomizer import *

window = Tk()
window.title("Champion and Rune Randomizer")
window.geometry("800x600")
window.config(bg="#000000")

label = Label(window, text="")
label.config(text="Click the button to generate a random champion and runes!", font=("Roboto", 20), bg="#000000", fg="#FFFFFF")
label.pack(pady=20)

def generate_random():
    champion = randomize_champion(champions)
    runes = randomize_runes(rune_trees)
    shards = randomize_shards()
    result = f"Champion: {champion}\n\nRunes:\n" + "\n".join(runes) + f"\n\nShards:\n{shards}"
    label.config(text=result, font=("Roboto", 14))

generate = Button(window, text="Generate", font=("Roboto", 14), command=generate_random)
generate.config(bg="#FFFFFF", fg="#000000", activebackground="#000000", activeforeground="#FFFFFF", borderwidth=3)
generate.pack(pady=20)

window.mainloop()