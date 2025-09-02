import tkinter as tk
import random
import os, sys

INTERVAL = 300  # antall sekunder (5 minutter)

def load_quotes(filename="quotes.txt"):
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

class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.configure(bg="black")
        self.root.geometry("600x400")

        self.quotes = load_quotes()
        self.used_quotes = []
        self.time_left = INTERVAL

        self.quote_label = tk.Label(
            root,
            text="",
            wraplength=550,
            font=("Georgia", 16),
            fg="white",
            bg="black",
            justify="center"
        )
        self.quote_label.pack(expand=True)

        self.author_label = tk.Label(
            root,
            text="",
            font=("Georgia", 12, "italic"),
            fg="white",
            bg="black"
        )
        self.author_label.pack()

        self.timer_label = tk.Label(
            root,
            text="",
            font=("Consolas", 10),
            fg="white",
            bg="black",
            anchor="w"
        )
        self.timer_label.place(x=10, y=10)

        # "neste"-knappen (gjennomsiktig)
        self.next_label = tk.Label(
            root,
            text="[ neste ]",
            font=("Consolas", 10),
            fg="white",
            bg="black",
            cursor="hand2"
        )
        self.next_label.pack(side="top", anchor="ne", padx=5, pady=5)
        self.next_label.bind("<Button-1>", lambda e: self.next_quote())

        self.next_quote()  # vis første sitat
        self.update_timer()  # start timeren

    def next_quote(self):
        # reset timer
        self.time_left = INTERVAL

        # hent nytt sitat (unngå for rask gjentakelse)
        if len(self.used_quotes) == len(self.quotes):
            self.used_quotes.clear()

        remaining = [q for q in self.quotes if q not in self.used_quotes]
        quote, author = random.choice(remaining)
        self.used_quotes.append((quote, author))

        self.quote_label.config(text=quote)
        self.author_label.config(text=author if author else "")

    def update_timer(self):
        mins, secs = divmod(self.time_left, 60)
        self.timer_label.config(text=f"Neste sitat om {mins:02}:{secs:02}")
        if self.time_left > 0:
            self.time_left -= 1
            self.root.after(1000, self.update_timer)
        else:
            self.next_quote()
            self.update_timer()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    root.mainloop()
