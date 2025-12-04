import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence

# ---------- Данные персонажей ----------
characters = [
    {"name": "Дракон", "image": "panda.gif", "power": 95, "intelligence": 70, "speed": 60, "defense": 85, "skill": "Огненное дыхание", "description": "Могучий дракон с огненной силой"},
    {"name": "Маг", "image": "panda.gif", "power": 70, "intelligence": 98, "speed": 50, "defense": 40, "skill": "Магия стихий", "description": "Мудрый маг, владеющий стихиями"},
    {"name": "Воин", "image": "panda.gif", "power": 90, "intelligence": 60, "speed": 70, "defense": 95, "skill": "Мастер меча", "description": "Непобедимый мастер ближнего боя"},
    {"name": "Ассасин", "image": "panda.gif", "power": 75, "intelligence": 80, "speed": 99, "defense": 50, "skill": "Скрытность", "description": "Быстрый и незаметный убийца"},
    {"name": "Паладин", "image": "panda.gif", "power": 85, "intelligence": 75, "speed": 55, "defense": 90, "skill": "Святой щит", "description": "Защитник света и справедливости"},
    {"name": "Лучник", "image": "panda.gif", "power": 70, "intelligence": 70, "speed": 80, "defense": 55, "skill": "Меткая стрела", "description": "Непревзойденный стрелок"},
    {"name": "Некромант", "image": "panda.gif", "power": 80, "intelligence": 92, "speed": 45, "defense": 60, "skill": "Призыв мертвых", "description": "Повелитель темных сил"},
    {"name": "Берсерк", "image": "panda.gif", "power": 98, "intelligence": 40, "speed": 75, "defense": 70, "skill": "Ярость", "description": "Безумный воин в боевом раже"},
    {"name": "Друид", "image": "panda.gif", "power": 65, "intelligence": 85, "speed": 60, "defense": 75, "skill": "Превращение", "description": "Защитник природы и зверей"},
    {"name": "Монах", "image": "panda.gif", "power": 80, "intelligence": 88, "speed": 85, "defense": 80, "skill": "Боевые искусства", "description": "Мастер восточных единоборств"},
    {"name": "Самурай", "image": "panda.gif", "power": 88, "intelligence": 75, "speed": 82, "defense": 85, "skill": "Путь катаны", "description": "Честный воин с кодексом чести"},
    {"name": "Шаман", "image": "panda.gif", "power": 60, "intelligence": 90, "speed": 55, "defense": 65, "skill": "Духи предков", "description": "Связь с миром духов"},
    {"name": "Рыцарь", "image": "panda.gif", "power": 85, "intelligence": 65, "speed": 60, "defense": 92, "skill": "Тяжелая броня", "description": "Закованный в сталь защитник"},
    {"name": "Варвар", "image": "panda.gif", "power": 95, "intelligence": 45, "speed": 70, "defense": 80, "skill": "Сокрушение", "description": "Дикий воин северных земель"},
    {"name": "Чародей", "image": "panda.gif", "power": 75, "intelligence": 95, "speed": 50, "defense": 45, "skill": "Иллюзии", "description": "Мастер обмана и иллюзий"},
]

# ---------- Класс анимированного GIF ----------
class AnimatedGIF(tk.Label):
    def __init__(self, master, path, size=(200, 200)):
        super().__init__(master, bg="#2a0066")
        
        self.frames = []
        self.animation_id = None
        
        try:
            gif = Image.open(path)
            self.delay = gif.info.get('duration', 80)
            
            for frame in ImageSequence.Iterator(gif):
                frame_resized = frame.copy().resize(size, Image.Resampling.LANCZOS)
                self.frames.append(ImageTk.PhotoImage(frame_resized))
            
            gif.close()
        except Exception as e:
            placeholder = Image.new('RGB', size, color='#5900ff')
            self.frames.append(ImageTk.PhotoImage(placeholder))
            self.delay = 1000
        
        self.index = 0
        self.animate()
    
    def animate(self):
        if self.frames:
            self.config(image=self.frames[self.index])
            self.index = (self.index + 1) % len(self.frames)
            self.animation_id = self.after(self.delay, self.animate)
    
    def stop_animation(self):
        if self.animation_id:
            self.after_cancel(self.animation_id)
            self.animation_id = None

# ---------- Главное приложение ----------
class CharacterGallery:
    def __init__(self, root):
        self.root = root
        self.root.title("Галерея персонажей")
        self.root.geometry("900x700")
        self.root.configure(bg="#1a0040")
        
        self.animated_gifs = []
        self.show_main_menu()
    
    def clear_window(self):
        """Очищает окно от всех виджетов"""
        for gif in self.animated_gifs:
            gif.stop_animation()
        self.animated_gifs.clear()
        
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_main_menu(self):
        """Показывает главное меню с галереей"""
        self.clear_window()
        
        # Заголовок
        header = tk.Frame(self.root, bg="#2a0066", height=80)
        header.pack(fill="x", pady=(0, 10))
        
        title = tk.Label(
            header, 
            text="⚔️ ГАЛЕРЕЯ ПЕРСОНАЖЕЙ ⚔️", 
            font=("Arial", 24, "bold"),
            bg="#2a0066", 
            fg="#ffffff"
        )
        title.pack(pady=20)
        
        # Скроллируемая область
        canvas = tk.Canvas(self.root, bg="#1a0040", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="#1a0040")
        
        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Прокрутка мышью
        def mouse_scroll(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", mouse_scroll)
        
        # Создание карточек персонажей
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
            
            # Анимированный GIF
            gif = AnimatedGIF(card, char["image"], size=(150, 150))
            gif.pack(pady=10)
            self.animated_gifs.append(gif)
            
            # Имя персонажа
            name_label = tk.Label(
                card,
                text=char["name"],
                font=("Arial", 14, "bold"),
                bg="#3d0099",
                fg="#ffffff"
            )
            name_label.pack(pady=(5, 15))
            
            # Клик по всей карточке открывает профиль
            def on_click(e, c=char):
                self.show_profile(c)
            
            card.bind("<Button-1>", on_click)
            gif.bind("<Button-1>", on_click)
            name_label.bind("<Button-1>", on_click)
            
            # Эффект наведения на карточку
            def on_enter(e, card=card, name=name_label):
                card.config(bg="#5900ff")
                name.config(bg="#5900ff")
            
            def on_leave(e, card=card, name=name_label):
                card.config(bg="#3d0099")
                name.config(bg="#3d0099")
            
            card.bind("<Enter>", on_enter)
            card.bind("<Leave>", on_leave)
            gif.bind("<Enter>", on_enter)
            gif.bind("<Leave>", on_leave)
            name_label.bind("<Enter>", on_enter)
            name_label.bind("<Leave>", on_leave)
            
            col += 1
            if col == columns:
                col = 0
                row += 1
        
        for i in range(columns):
            scroll_frame.grid_columnconfigure(i, weight=1)
    
    def show_profile(self, character):
        """Показывает детальный профиль персонажа"""
        self.clear_window()
        
        # Кнопка назад
        back_btn = tk.Button(
            self.root,
            text="⬅ НАЗАД",
            font=("Arial", 12, "bold"),
            bg="#3d0099",
            fg="#ffffff",
            activebackground="#5900ff",
            relief="flat",
            cursor="hand2",
            command=self.show_main_menu
        )
        back_btn.pack(anchor="nw", padx=20, pady=10)
        
        # Основной контейнер профиля
        profile_frame = tk.Frame(self.root, bg="#1a0040")
        profile_frame.pack(expand=True, fill="both", padx=40, pady=20)
        
        # Верхняя часть: изображение и имя
        top_frame = tk.Frame(profile_frame, bg="#2a0066", relief="raised", borderwidth=3)
        top_frame.pack(fill="x", pady=(0, 20))
        
        gif = AnimatedGIF(top_frame, character["image"], size=(200, 200))
        gif.pack(side="left", padx=30, pady=20)
        self.animated_gifs.append(gif)
        
        info_frame = tk.Frame(top_frame, bg="#2a0066")
        info_frame.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        
        name_label = tk.Label(
            info_frame,
            text=character["name"],
            font=("Arial", 32, "bold"),
            bg="#2a0066",
            fg="#ffffff"
        )
        name_label.pack(anchor="w")
        
        desc_label = tk.Label(
            info_frame,
            text=character["description"],
            font=("Arial", 14),
            bg="#2a0066",
            fg="#cccccc",
            wraplength=400,
            justify="left"
        )
        desc_label.pack(anchor="w", pady=10)
        
        skill_label = tk.Label(
            info_frame,
            text=f"🎯 Особая способность: {character['skill']}",
            font=("Arial", 12, "bold"),
            bg="#2a0066",
            fg="#ffaa00"
        )
        skill_label.pack(anchor="w", pady=5)
        
        # Характеристики
        stats_frame = tk.Frame(profile_frame, bg="#2a0066", relief="raised", borderwidth=3)
        stats_frame.pack(fill="both", expand=True)
        
        stats_title = tk.Label(
            stats_frame,
            text="📊 ХАРАКТЕРИСТИКИ",
            font=("Arial", 20, "bold"),
            bg="#2a0066",
            fg="#ffffff"
        )
        stats_title.pack(pady=20)
        
        stats = [
            ("⚔️ Сила", character["power"], "#ff4444"),
            ("🧠 Интеллект", character["intelligence"], "#44aaff"),
            ("⚡ Скорость", character["speed"], "#ffaa44"),
            ("🛡️ Защита", character["defense"], "#44ff44"),
        ]
        
        for stat_name, value, color in stats:
            stat_container = tk.Frame(stats_frame, bg="#2a0066")
            stat_container.pack(fill="x", padx=40, pady=10)
            
            label = tk.Label(
                stat_container,
                text=f"{stat_name}: {value}",
                font=("Arial", 14, "bold"),
                bg="#2a0066",
                fg="#ffffff",
                width=20,
                anchor="w"
            )
            label.pack(side="left")
            
            # Прогресс-бар
            bar_bg = tk.Canvas(stat_container, width=300, height=25, bg="#1a0040", highlightthickness=0)
            bar_bg.pack(side="left", padx=10)
            
            bar_width = int(300 * (value / 100))
            bar_bg.create_rectangle(0, 0, bar_width, 25, fill=color, outline="")
            bar_bg.create_text(150, 12, text=f"{value}/100", font=("Arial", 10, "bold"), fill="#ffffff")

# ---------- Запуск приложения ----------
root = tk.Tk()
app = CharacterGallery(root)

def on_closing():
    for gif in app.animated_gifs:
        gif.stop_animation()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()