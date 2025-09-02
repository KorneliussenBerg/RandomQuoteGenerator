import tkinter as tk
import random

# --- Last inn sitater ---
import os

def load_quotes(filename="quotes.txt"):
    # finn mappen der app.py eller exe-en kjører fra
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    filepath = os.path.join(base_path, filename)
    quotes = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            if "—" in line:
                text, author = line.split("—", 1)
                quotes.append((text.strip(), author.strip()))
            else:
                quotes.append((line.strip(), ""))
    return quotes


quotes = load_quotes()

# --- App-logikk ---
used_quotes = []
cooldown = max(1, len(quotes)//3)

def get_new_quote():
    global used_quotes
    available = [q for q in quotes if q not in used_quotes]
    if not available:
        used_quotes = []
        available = quotes[:]
    quote = random.choice(available)
    used_quotes.append(quote)
    if len(used_quotes) > cooldown:
        used_quotes.pop(0)
    return quote

def show_quote(event=None):
    global time_left
    text, author = get_new_quote()
    quote_label.config(text=text)
    author_label.config(text=f"{author}" if author else "")
    time_left = 1800

def auto_update():
    show_quote()
    root.after(1800000, auto_update)

def update_timer():
    global time_left
    if time_left > 0:
        mins, secs = divmod(time_left, 60)
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        time_left -= 1
    else:
        timer_label.config(text="Bytter nå...")
    root.after(1000, update_timer)

# --- Dynamisk font ved resize ---
def resize_font(event):
    # Beregn fontstørrelse basert på høyden på vinduet
    new_size_quote = max(12, int(event.height * 0.08))  # 8% av høyden
    new_size_author = max(8, int(event.height * 0.035))
    new_size_timer = max(8, int(event.height * 0.03))
    
    quote_label.config(font=("Georgia", new_size_quote, "italic"))
    author_label.config(font=("Helvetica", new_size_author))
    timer_label.config(font=("Helvetica", new_size_timer))

# --- GUI ---
root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("800x450")
root.configure(bg="black")

# Timer øverst høyre
timer_label = tk.Label(root, text="", font=("Helvetica", 12),
                       fg="#b9b5b5", bg="black", cursor="hand2")
timer_label.place(relx=0.92, rely=0.02)  # relativ posisjon
timer_label.bind("<Button-1>", show_quote)

def on_enter(event):
    timer_label.config(fg="white")
def on_leave(event):
    timer_label.config(fg="#ffffff")
timer_label.bind("<Enter>", on_enter)
timer_label.bind("<Leave>", on_leave)

# Quote + author
quote_label = tk.Label(root, text="", wraplength=750,
                       font=("Georgia", 45, "italic"), fg="white", bg="black", justify="center")
quote_label.pack(expand=True, fill="both", pady=(40,10))

author_label = tk.Label(root, text="", font=("Helvetica", 14),
                        fg="lightgray", bg="black", justify="center")
author_label.pack()

# Bind resize
root.bind("<Configure>", resize_font)

# Start
time_left = 1800
show_quote()
update_timer()
root.after(1800000, auto_update)
root.mainloop()
