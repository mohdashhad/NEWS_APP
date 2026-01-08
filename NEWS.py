import sys
sys.stdout.reconfigure(encoding='utf-8')

import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
import requests
from io import BytesIO
import webbrowser

API_KEY = "8740dc33b39c4deea83d8224112da2f2"

root = tk.Tk()
root.title("Advanced News App")
root.geometry("900x650")
root.configure(bg="#f0f0f0")


# ----------------------------------------------------------
# Function to fetch and display news
# ----------------------------------------------------------
def fetch_news(query):
    url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&apiKey={API_KEY}"

    for widget in news_frame.winfo_children():
        widget.destroy()

    try:
        r = requests.get(url)
        data = r.json()

        if data.get("status") != "ok":
            tk.Label(news_frame, text="API Error: " + data.get("message", "Unknown error"),
                     font=("Arial", 14), fg="red").pack()
            return

        articles = data.get("articles", [])
        if not articles:
            tk.Label(news_frame, text="No news found.", font=("Arial", 14)).pack()
            return

        for article in articles[:10]:
            card = tk.Frame(news_frame, bg="white", bd=1, relief="solid")
            card.pack(fill="x", padx=10, pady=10)

            # Load article image
            img_url = article.get("urlToImage")
            if img_url:
                try:
                    img_data = requests.get(img_url).content
                    img = Image.open(BytesIO(img_data))
                    img = img.resize((200, 120))
                    photo = ImageTk.PhotoImage(img)

                    img_label = tk.Label(card, image=photo)
                    img_label.image = photo
                    img_label.pack(side="left", padx=10)
                except:
                    pass

            # Text area
            text_frame = tk.Frame(card, bg="white")
            text_frame.pack(side="left", fill="both", expand=True)

            # Title
            title = article["title"].encode("utf-8", "replace").decode()
            tk.Label(text_frame, text=title, font=("Arial", 14, "bold"),
                     bg="white", wraplength=600, justify="left").pack(anchor="w")

            # Description
            desc = article.get("description", "No description available.")
            tk.Label(text_frame, text=desc, bg="white",
                     wraplength=600, justify="left").pack(anchor="w")

            # URL (CLICKABLE)
            link = article["url"]

            url_label = tk.Label(text_frame, text=link, fg="blue",
                                 bg="white", cursor="hand2", wraplength=600)
            url_label.pack(anchor="w")

            # ✅ Make URL clickable
            url_label.bind("<Button-1>", lambda e, url=link: webbrowser.open(url))

    except:
        tk.Label(news_frame, text="Error fetching news", fg="red").pack()


# ----------------------------------------------------------
# Search Function
# ----------------------------------------------------------
def search():
    query = search_bar.get()
    if query:
        fetch_news(query)


# ----------------------------------------------------------
# Category Buttons
# ----------------------------------------------------------
def category_news(cat):
    fetch_news(cat)


# ----------------------------------------------------------
# UI Layout
# ----------------------------------------------------------

title = tk.Label(root, text="📰 Advanced News App",
                 font=("Arial", 22, "bold"), bg="#f0f0f0")
title.pack(pady=10)

# Search Bar
search_frame = tk.Frame(root, bg="#f0f0f0")
search_frame.pack(pady=10)

search_bar = tk.Entry(search_frame, font=("Arial", 16), width=40)
search_bar.pack(side="left", padx=10)

search_btn = tk.Button(search_frame, text="Search", font=("Arial", 14),
                       bg="#0078ff", fg="white", command=search)
search_btn.pack(side="left")

# Category Buttons
category_frame = tk.Frame(root, bg="#f0f0f0")
category_frame.pack(pady=10)

categories = ["Technology", "Sports", "Business", "Health", "Entertainment"]

for cat in categories:
    tk.Button(category_frame, text=cat, font=("Arial", 12),
              bg="#222", fg="white", padx=10, pady=5,
              command=lambda c=cat: category_news(c)).pack(side="left", padx=5)

# Scrollable News UI
canvas = tk.Canvas(root, bg="#f0f0f0")
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(root, command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

news_frame = tk.Frame(canvas, bg="#f0f0f0")
canvas.create_window((0, 0), window=news_frame, anchor="nw")

def update_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

news_frame.bind("<Configure>", update_scroll)

root.mainloop()

