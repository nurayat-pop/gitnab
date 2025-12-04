import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence

class AnimatedGIF(tk.Label):
    def __init__(self, master, path, size=(200, 200)):
        super().__init__(master, bg="#3d0099")

        self.frames = []
        self.animate_id = None
        
        try:
            gif = Image.open(path)
            for frame in ImageSequence.Iterator(gif):
                frame = frame.resize(size, Image.Resampling.LANCZOS)
                self.frames.append(ImageTk.PhotoImage(frame))
            gif.close()
        except Exception as e:
            print(f"Ошибка загрузки {path}: {e}")
            placeholder = Image.new('RGB', size, color='gray')
            self.frames.append(ImageTk.PhotoImage(placeholder))

        self.index = 0
        self.animate()

    def animate(self):
        if self.frames:
            self.config(image=self.frames[self.index])
            self.index = (self.index + 1) % len(self.frames)
            self.animate_id = self.after(80, self.animate)
    
    def stop_animation(self):
        if self.animate_id:
            self.after_cancel(self.animate_id)
            self.animate_id = None
root = tk.Tk()
root.title("")
root.geometry("800x600")

header = tk.Frame(root, bg="#08F3A1", height=80)
header.pack(fill="x", pady=(0, 10))

title = tk.Label(
    header, 
    text="СПИСОК ПЕРСОНАЖЕЙ", 
    font=("Arial", 24, "bold"),
    bg="#08F3A1", 
    fg="#fef9f9"
)
title.pack(pady=20)

canvas = tk.Canvas(root, bg="#08F3A1", highlightthickness=0)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
scroll_frame = tk.Frame(canvas, bg="#08F3A1")

scroll_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

def mouse_scroll(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", mouse_scroll)

characters = [
    {"image": "panda.gif", "name": "герой"},
    {"image": "gif.gif", "name": "Герой "},
    {"image": "panda.gif", "name": "ГЕРОЙ"},
    {"image": "panda.gif", "name": "Героин"},
    {"image": "gif.gif", "name": "Героинка"},
    {"image": "panda.gif", "name": "Hero"},
    {"image": "panda.gif", "name": "hero"},
    {"image": "gif.gif", "name": "superhero"},
    {"image": "panda.gif", "name": "SuperHero"},
    {"image": "panda.gif", "name": "Супергерой"},
    {"image": "gif.gif", "name": "супергерой"},
    {"image": "panda.gif", "name": "хз"},
    {"image": "panda.gif", "name": "Хз"},
    {"image": "gif.gif", "name": "что"},
    {"image": "panda.gif", "name": "бета"},
]
animated_gifs = []  
row = 0
col = 0
columns = 3

for i, char in enumerate(characters):
    card = tk.Frame(
        scroll_frame,
        bg="#3d0099",
        borderwidth=3,
        relief="raised",
        cursor="hand2"
    )
    card.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
    
    gif = AnimatedGIF(card, char["image"], size=(150, 150))
    gif.pack(pady=10)
    animated_gifs.append(gif)
    
    name_label = tk.Label(
        card,
        text=char["name"],
        font=("Arial", 14, "bold"),
        bg="#3d0099",
        fg="#fbf8f8"
    )
    name_label.pack(pady=(5, 15))
    
    def click(e, c=char):
        print(f"хз клик: {c['name']}")
    
    card.bind("<Button-1>", click)
    gif.bind("<Button-1>", click)
    name_label.bind("<Button-1>", click)
    
    def on_enter(e, card=card, name=name_label):
        card.config(bg="#89aa0f")
        name.config(bg="#89aa0f")
    
    def leave(e, card=card, name=name_label):
        card.config(bg="#3d0099")
        name.config(bg="#3d0099")
    
    card.bind("<Enter>", on_enter)
    card.bind("<Leave>", leave)
    gif.bind("<Enter>", on_enter)
    gif.bind("<Leave>", leave)
    name_label.bind("<Enter>", on_enter)
    name_label.bind("<Leave>", leave)
    
    col += 1
    if col == columns:
        col = 0
        row += 1

for i in range(columns):
    scroll_frame.grid_columnconfigure(i, weight=1)

def on_closing():
    for gif in animated_gifs:
        gif.stop_animation()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()