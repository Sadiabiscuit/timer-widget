import customtkinter as ctk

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

QUOTES = ["Don't Chase, Attract.", "What belongs to you will simply find you.",
          "This too shall pass!", "Hope is a good thing and no good thing ever dies",
          "It gets easier but you have to do it everyday", "Float like a butterfly, Sting like a bee",
          "Bazinga!", "Winter is coming", "You know nothing, Jon Snow", "I am the danger",
          "The Lannisters send their regards", "Carpe Diem! Sieze the Day!"]

import datetime
import json
import os


