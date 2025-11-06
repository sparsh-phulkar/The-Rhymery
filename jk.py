import tkinter as tk
from tkinter import messagebox, Toplevel
from gtts import gTTS
import os
from PIL import Image, ImageTk
import pygame
import random

poem_text = ""
background_music_playing = True

def open_music_window():
    win = Toplevel(root)
    win.title("🎶 Music Player")
    win.geometry("500x300")
    win_bg_color = "#FFC0CB"  # Pink
    win.configure(bg=win_bg_color)
    button_fg_color = "black"

    pygame.mixer.init()

    def play_music():
        genre = var_genre.get()
        try:
            if genre == "Romantic":
                pygame.mixer.music.load("C:/Users/Sparsh/Downloads/love-romantic-hopeful-music-333017.mp3")
            elif genre == "Sad":
                pygame.mixer.music.load("C:/Users/Sparsh/Downloads/love-story-sad-music-background-336560.mp3")
            elif genre == "Peaceful":
                pygame.mixer.music.load("C:/Users/Sparsh/Downloads/background-music-soft-peaceful-336346.mp3")
            elif genre == "Happy":
                pygame.mixer.music.load("C:/Users/Sparsh/Downloads/background-music-happy-333014.mp3")
            else:
                messagebox.showwarning("Missing", "Select a genre!")
                return

            pygame.mixer.music.play(-1)
            messagebox.showinfo("Now Playing", f"{genre} music started 🎶")
            global background_music_playing
            background_music_playing = False
        except Exception as e:
            messagebox.showerror("Error", f"Music failed to play:\n{e}")

    def stop_music():
        pygame.mixer.music.stop()
        messagebox.showinfo("Stopped", "Music stopped 🎵")
        global background_music_playing
        background_music_playing = True
        play_background_music()

    tk.Label(win, text="Select Music Genre:", font=("archer", 14), bg=win_bg_color).pack(pady=15)
    var_genre = tk.StringVar()
    option_menu = tk.OptionMenu(win, var_genre, "Romantic", "Sad", "Peaceful", "Happy")
    option_menu.config(font=("archer", 14), width=15)
    option_menu.pack(pady=10)
    tk.Button(win, text="▶️ Play Music", command=play_music, bg="#6495ED", fg=button_fg_color, font=("Helvetica", 14), width=20).pack(pady=10) # Cornflower Blue
    tk.Button(win, text="⏹️ Stop Music", command=stop_music, bg="#FFA500", fg=button_fg_color, font=("Helvetica", 14), width=20).pack(pady=5) # Orange

def open_poem_window():
    win = Toplevel(root)
    win.title("✍️ Create a Poem")
    win.geometry("900x800")
    dark_blue_bg = "#191970"  # Midnight Blue
    win.configure(bg=dark_blue_bg)
    light_text = "white"

    def create_poem():
        topic = entry_topic.get().lower()
        global poem_text

        poems = {
            "anniversary": "Wishing you joy on this special day,\nLove that grows in every way.\nTheir twinkle whispers tales untold,\nIn silence vast, their dreams unfold.\nThey paint the dark with silver light,\nGuarding dreams through every night.\Happy anniversary—love’s pure light!",
            "nature": "The trees sway soft in whispered breeze,\nBirdsongs echo through forest seas.\nFlowers bloom with morning dew,\nMountains kiss the skies so blue.\nRivers hum a lullaby sweet,\nNature's rhythm, calm and neat.\nPeace it brings with every beat.",
            "dreams": "Dreams arise in the quiet night,\nFilling minds with future's light.\nThey float like stars in skies so wide,\nCarrying hope on every tide.\nWith courage, they gently grow,\nLeading hearts where winds may blow.\nThey bloom beyond what we know.",
            "love": "Love ignites like a tender flame,\nCalling softly the dearest name.\nIt dances in each stolen glance,\nA rhythm felt in every chance.\nHearts beat close in silent talk,\nTogether in life’s winding walk.\nA magic nothing else can claim."
        }

        poem_text = poems.get(topic, f"No poem available for '{topic}'. Try: Stars, Nature, Dreams, Love.")
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, poem_text)

    def mood_poem():
        mood = var_mood.get()
        global poem_text
        if mood == "Happy":
            poem_text = "Sunbeams dance and hearts do sing,\nJoy arrives on golden wing.\nLaughter rings through skies so wide,\nWith every step, we beam with pride.\nSmiles bloom like morning dew,\nThe world looks fresh, the sky so blue.\nHappiness hugs us like spring’s hue."
        elif mood == "Sad":
            poem_text = "Clouds may cry and skies turn blue,\nBut brighter days will visit you.\nTears may fall like gentle rain,\nBut healing follows after pain.\nNight may seem too long to bear,\nYet stars will shine with tender care.\nYou're not alone, hearts always share."
        elif mood == "Peaceful":
            poem_text = "Soft winds blow and rivers sigh,\nPeace is where the calm hearts lie.\nQuiet moments in moonlight’s gaze,\nDrift like clouds through silent haze.\nA stillness wraps the earth so tight,\nBringing warmth in silver light.\nPeace remains through day and night."
        else:
            poem_text = "Please choose a mood."
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, poem_text)

    def multilingual_poem():
        lang = var_lang.get()
        global poem_text
        if lang == "Hindi":
            poem_text = "सितारे चमकते रात के साथ,\nसपनों में बुनते नयी बात।\nचाँदनी बिखरे शांति का रूप,\nदिलों में भर दे सुख की धूप।\nहर बूँद बोले प्रेम की बात,\nये कविता है दिल का साथ।\nखुशियों से भर जाए हर रात।"
        elif lang == "Telugu":
            poem_text = "నక్షత్రాలు మెరిసే రాత్రి వలే,\nకలలు ఊహలతో నిండే చెలే।\nచంద్రుని వెలుగు శాంతిని పంచే,\nప్రతి మనసుకి ప్రేమను చోర్చే।\nమరొక రోజుకు ఆశతో నడిపే,\nపద్యమిది హృదయాన్ని తాకే,\nసాంత్వనతో జీవితం సాగే।"
        elif lang == "French":
            poem_text = "Les étoiles brillent dans le ciel noir,\nElles racontent des rêves à chaque espoir.\nLa lune chante une douce chanson,\nApportant paix et émotions.\nChaque nuit murmure un secret doux,\nDes vers d’amour au rendez-vous.\nEt le silence parle tout bas."
        elif lang == "Chinese":
            poem_text = "星光闪烁在夜空中，\n梦随微风悄悄送。\n月色洒下温柔光，\n抚慰心灵伴时光。\n每夜静语似诗情，\n温暖藏在柔风中。\n宁静如水永不停。"
        else:
            poem_text = "Please choose a language."
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, poem_text)

    tk.Label(win, text="Enter Topic (e.g., Stars, Nature, Dreams, Love):", font=("archer", 16), bg=dark_blue_bg, fg=light_text).pack(pady=10)
    entry_topic = tk.Entry(win, width=60, font=("archer", 16))
    entry_topic.pack(pady=5)
    tk.Button(win, text="🎯 Generate Topic-Based Poem", command=create_poem, bg="#228B22", fg=light_text, font=("archer", 16), width=30).pack(pady=10) # Darker Green

    tk.Label(win, text="Or Select Mood:", font=("archer", 16), bg=dark_blue_bg, fg=light_text).pack(pady=10)
    var_mood = tk.StringVar()
    option_menu_mood = tk.OptionMenu(win, var_mood, "Happy", "Sad", "Peaceful")
    option_menu_mood.config(font=("archer", 16), width=15)
    option_menu_mood.pack(pady=5)
    tk.Button(win, text="🌈 Generate Mood-Based Poem", command=mood_poem, bg="#8B008B", fg=light_text, font=("archer", 16), width=30).pack(pady=10) # Dark Magenta

    tk.Label(win, text="Or Try Multilingual Poems:", font=("archer", 16), bg=dark_blue_bg, fg=light_text).pack(pady=10)
    var_lang = tk.StringVar()
    option_menu_lang = tk.OptionMenu(win, var_lang, "Hindi", "Telugu", "French", "Chinese")
    option_menu_lang.config(font=("archer", 16), width=15)
    option_menu_lang.pack(pady=5)
    tk.Button(win, text="🌐 Generate Multilingual Poem", command=multilingual_poem, bg="#FFFF00", fg="black", font=("archer", 16), width=30).pack(pady=10) # Yellow with black text

    tk.Label(win, text="🖋️ Your Poem:", font=("archer", 16, "bold"), bg=dark_blue_bg, fg=light_text).pack(pady=10)
    text_output = tk.Text(win, height=20, width=80, font=("archer", 16), bg="white", fg="black")
    text_output.pack(pady=10)

def open_voice_window():
    if not poem_text.strip():
        messagebox.showwarning("No Poem", "Generate a poem first!")
        return

    try:
        tts = gTTS(text=poem_text, lang='en')
        tts.save("poem_voice.mp3")

        if os.name == 'nt':
            os.system("start poem_voice.mp3")
        elif os.name == 'posix':
            if os.system("which afplay") == 0:
                os.system("afplay poem_voice.mp3")
            elif os.system("which xdg-open") == 0:
                os.system("xdg-open poem_voice.mp3")
            else:
                messagebox.showinfo("Saved", "Poem voice saved as 'poem_voice.mp3'. Please open it manually.")
        else:
            messagebox.showinfo("Saved", "Poem voice saved as 'poem_voice.mp3'. Please open it manually.")
    except Exception as e:
        messagebox.showerror("Error", f"Voice playback failed.\n{str(e)}")

def play_background_music():
    global background_music_playing
    if background_music_playing and not pygame.mixer.music.get_busy():
        try:
            pygame.mixer.music.load("C:/Users/Sparsh/Downloads/background-music-happy-333014.mp3")
            pygame.mixer.music.play(-1)
        except pygame.error as e:
            messagebox.showerror("Music Error", f"Failed to load background music:\n{e}")

# MAIN APP WINDOW
root = tk.Tk()
root.title("🎨 Rhymery App")
root.state('zoomed')

pygame.mixer.init()
play_background_music()

canvas = tk.Canvas(root, width=root.winfo_screenwidth(), height=root.winfo_screenheight(), bd=0, highlightthickness=0)
canvas.pack(fill="both", expand=True)

height = root.winfo_screenheight()
width = root.winfo_screenwidth()
for i in range(0, height):
    r = 128 + int(127 * i / height)
    g = 0 + int(153 * i / height)
    b = 255 - int(155 * i / height)
    color = f"#{r:02x}{g:02x}{b:02x}"
    canvas.create_rectangle(0, i, width, i+1, outline=color, fill=color)

welcome_text_id = canvas.create_text(width//2, 80, text="🎨 Welcome to Rhymery 🎨", font=("archer", 28, "bold"), fill="white")

def blink_welcome_text():
    current_color = canvas.itemcget(welcome_text_id, "fill")
    new_color = "white" if current_color == "black" else "black"
    canvas.itemconfig(welcome_text_id, fill=new_color)
    root.after(500, blink_welcome_text)

blink_welcome_text()

btn1 = tk.Button(root, text="✍️ Create Poem", command=open_poem_window, width=40, bg="#d0f0c0", font=("archer", 18))
btn2 = tk.Button(root, text="🎵 Music Simulator", command=open_music_window, width=40, bg="#e0bbff", font=("archer", 18))
btn3 = tk.Button(root, text="🔊 Voice Output", command=open_voice_window, width=40, bg="#add8e6", font=("archer", 18))

canvas.create_window(width//2, 220, window=btn1)
canvas.create_window(width//2, 320, window=btn2)
canvas.create_window(width//2, 420, window=btn3)

class Star:
    def __init__(self):
        self.x = random.randint(0, width)
        self.y = random.randint(-height, 0)
        self.size = random.randint(5, 7)
        self.speed = random.uniform(1, 3)
        self.id = canvas.create_oval(self.x, self.y, self.x + self.size, self.y + self.size, fill="white", outline="")

    def move(self):
        self.y += self.speed
        if self.y > height:
            self.y = random.randint(-100, 0)
            self.x = random.randint(0, width)
        canvas.coords(self.id, self.x, self.y, self.x + self.size, self.y + self.size)

stars = [Star() for _ in range(200)]

def animate_stars():
    for star in stars:
        star.move()
    root.after(30, animate_stars)

animate_stars()

root.mainloop()