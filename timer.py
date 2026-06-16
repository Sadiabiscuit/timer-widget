import customtkinter as ctk
import datetime
import json
import os
import threading
import time
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("✿ My Timer")
app.geometry("420x580")
app.resizable(False, False)
app.configure(fg_color = "#1C1218")
app.attributes("-topmost", True)

PINK = "#E75480"
LIGHT_PINK = "#FFB6C1"
GOLD = "#D4AF37"
WHITE = "#FFFFFF"
CARD_BG = "#2A1A22"
LIGHT_GOLD = "#F1E5AC"

QUOTES = ["Don't Chase, Attract.", "What belongs to you will simply find you.",
          "This too shall pass!", "Hope is a good thing and no good thing ever dies",
          "It gets easier but you have to do it everyday", "Float like a butterfly, Sting like a bee",
          "Bazinga!", "Winter is coming", "You know nothing, Jon Snow", "I am the danger",
          "The Lannisters send their regards", "Carpe Diem! Sieze the Day!"]


QUOTES_FILE = "quotes.json"

def load_quotes():
    if os.path.exists(QUOTES_FILE):
        with open(QUOTES_FILE, "r") as f:
            saved = json.load(f)
            return QUOTES + saved
    return QUOTES

def save_quotes(quotes_list):
    with open(QUOTES_FILE, "w") as f:
        json.dump(quotes_list, f)

current_quote_index = 0

def get_next_quote(quotes_list):
    global current_quote_index
    current_quote_index = (current_quote_index + 1) % len(quotes_list)
    return quotes_list[current_quote_index]

timer_running = False
timer_paused = False
timer_thread = None
remaining_secs = 0
current_mode = "pomodro25"
all_quotes = load_quotes()

def stop_timer():
    global timer_running, timer_paused
    timer_paused, timer_running = False, False
    

def set_mode(mode, minutes):
    global current_mode, remaining_secs, timer_paused, timer_running
    stop_timer()
    current_mode = mode
    remaining_secs = minutes * 60

def pause_timer():
    global timer_running, timer_paused
    timer_running = False
    timer_paused = True

def run_timer():
    global remaining_secs, timer_running
    while timer_running and remaining_secs > 0:
        time.sleep(1)
        if timer_running:
            remaining_secs -=1
            app.after(0, update_display)
    if remaining_secs == 0 and timer_running:
        app.after(0, timer_done)

def start_timer():
    global timer_running, timer_paused, timer_thread
    if timer_paused:
        timer_paused = False
        timer_running = True
        timer_thread = threading.Thread(target=run_timer, daemon=True)
        timer_thread.start()
    elif not timer_running:
        timer_running = True
        timer_thread = threading.Thread(target=run_timer, daemon=True)
        timer_thread.start()
    else:
        pause_timer()

def reset_timer():
    global remaining_secs
    stop_timer()
    if current_mode == "pomodro25":
        remaining_secs = 25 * 60
    elif current_mode == "pomodro50":
        remaining_secs = 50 * 60

def update_display():
    m, s = divmod(remaining_secs, 60)
    timer_label.configure(text=f"{m:02d}:{s:02d}")

def timer_done():
    global timer_running, all_quotes
    timer_running = False
    new_quote = get_next_quote(all_quotes)
    quote_label.configure(text=new_quote)

quote_label = ctk.CTkLabel(
    app,
    text = all_quotes[0],
    font = ("Georgia", 13, "italic"),
    text_color = LIGHT_GOLD,
    wraplength=360,
    justify = "center"
)
quote_label.pack(pady=(28, 4))

title_label = ctk.CTkLabel(
    app,
    text="✿ focus timer ✿",
    font=("Georgia", 18, "bold"),
    text_color=LIGHT_PINK
)
title_label.pack(pady=(0, 16))