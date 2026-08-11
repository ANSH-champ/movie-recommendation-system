import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load data (keep root logic same)
movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

# Prepare genres text
movies['genres'] = movies['genres'].fillna('')
vectorizer = TfidfVectorizer(stop_words='english')
features = vectorizer.fit_transform(movies['genres'])
similarity = cosine_similarity(features)

# Avg ratings graph data
rating_stats = ratings.groupby('movieId')['rating'].mean().reset_index()
rating_stats.columns = ['movieId','avg_rating']
movies = movies.merge(rating_stats, on='movieId', how='left')
movies['avg_rating'] = movies['avg_rating'].fillna(0)

# Recommend function
def recommend(movie_name, n=10):
    idx_list = movies[movies['title'].str.contains(movie_name, case=False, na=False)].index.tolist()
    if not idx_list:
        return []
    idx = idx_list[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:n+1]
    return [movies.iloc[i[0]]['title'] for i in scores]

# UI
root = tk.Tk()
root.title('Professional Movie Recommendation System')
root.geometry('1000x700')
root.configure(bg='#1e1e1e')

style = ttk.Style()
style.theme_use('clam')
style.configure('TButton', font=('Segoe UI', 11), padding=8)
style.configure('TLabel', background='#1e1e1e', foreground='white', font=('Segoe UI', 11))

header = tk.Label(root, text='🎬 Movie Recommendation Dashboard', bg='#1e1e1e', fg='cyan', font=('Segoe UI', 22, 'bold'))
header.pack(pady=15)

frame = tk.Frame(root, bg='#1e1e1e')
frame.pack(pady=10)

entry = tk.Entry(frame, width=50, font=('Segoe UI', 12))
entry.grid(row=0, column=0, padx=10)

result_box = tk.Text(root, height=18, width=90, font=('Consolas', 11), bg='#111', fg='white')
result_box.pack(pady=15)

def run_recommend():
    name = entry.get().strip()
    result_box.delete('1.0', tk.END)
    if not name:
        messagebox.showwarning('Input Required', 'Enter a movie name.')
        return
    recs = recommend(name)
    if not recs:
        result_box.insert(tk.END, 'Movie not found.')
        return
    result_box.insert(tk.END, f'Recommendations for {name}:\n\n')
    for i, r in enumerate(recs, 1):
        result_box.insert(tk.END, f'{i}. {r}\n')

def show_top_graph():
    top = movies.sort_values('avg_rating', ascending=False).head(10)
    plt.figure(figsize=(10,5))
    plt.barh(top['title'], top['avg_rating'])
    plt.gca().invert_yaxis()
    plt.title('Top Rated Movies')
    plt.xlabel('Average Rating')
    plt.tight_layout()
    plt.show()

def show_genre_graph():
    g = movies['genres'].str.split('|').explode().value_counts().head(10)
    plt.figure(figsize=(8,5))
    plt.bar(g.index, g.values)
    plt.xticks(rotation=45, ha='right')
    plt.title('Top Genres')
    plt.tight_layout()
    plt.show()

def show_distribution():
    plt.figure(figsize=(8,5))
    plt.hist(ratings['rating'], bins=10)
    plt.title('Ratings Distribution')
    plt.xlabel('Rating')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.show()

btn_frame = tk.Frame(root, bg='#1e1e1e')
btn_frame.pack(pady=10)

ttk.Button(btn_frame, text='Recommend', command=run_recommend).grid(row=0, column=0, padx=8)
ttk.Button(btn_frame, text='Top Rated Graph', command=show_top_graph).grid(row=0, column=1, padx=8)
ttk.Button(btn_frame, text='Genre Graph', command=show_genre_graph).grid(row=0, column=2, padx=8)
ttk.Button(btn_frame, text='Ratings Graph', command=show_distribution).grid(row=0, column=3, padx=8)

footer = tk.Label(root, text='Uses movies.csv + ratings.csv', bg='#1e1e1e', fg='gray')
footer.pack(side='bottom', pady=10)

root.mainloop()
