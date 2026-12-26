"""Run with python main.py, then visit the local address in the terminal."""

import random

from flask import Flask, abort, redirect, render_template, request, url_for

from recommender import Catalog, normalize

app = Flask(__name__, static_folder="public/static")
catalog = Catalog()

# A hand-picked first shelf of widely rated movies across different genres.
PICKS = (79132, 109487, 58559, 296, 2959, 2571, 1, 356, 593, 260, 1704, 858,
         480, 60069, 318, 4993, 99114, 110)


@app.get("/")
def discover():
    genre = request.args.get("genre", "")
    if genre and genre not in catalog.genres:
        return redirect(url_for("discover"))
    if genre:
        popular = [m for m in catalog.popular if genre in m.genres][:18]
    else:
        popular = [catalog.movies[i] for i in PICKS if i in catalog.movies]
    top = [m for m in catalog.top if not genre or genre in m.genres][:18]
    return render_template("discover.html", popular=popular, top=top,
                           genres=sorted(catalog.genres), genre=genre)


@app.get("/suggest")
def suggest():
    return [dict(id=m.id, title=m.title, year=m.year, imdb=m.imdb)
            for m in catalog.search(request.args.get("q", "")[:160], limit=5)]


@app.get("/search")
def search():
    query = request.args.get("q", "").strip()[:160]
    if not query:
        return redirect(url_for("discover"))
    matches = catalog.search(query, limit=48)
    exact = [m for m in matches if normalize(query) in m.keys]
    if len(exact) == 1 or len(matches) == 1:
        return redirect(url_for("movie", movie_id=matches[0].id))
    return render_template("results.html", movies=matches, query=query)


@app.get("/movie/<int:movie_id>")
def movie(movie_id):
    seed = catalog.movies.get(movie_id)
    if not seed:
        abort(404)
    return render_template("results.html", seed=seed, movies=catalog.recommend(movie_id))


@app.get("/surprise")
def surprise():
    return redirect(url_for("movie", movie_id=random.choice(catalog.top[:500]).id))


@app.get("/watchlist")
def watchlist():
    return render_template("watchlist.html")


@app.post("/watchlist/cards")
def saved_cards():
    ids = request.get_json()
    if not isinstance(ids, list) or any(type(i) is not int for i in ids):
        abort(400)
    movies = [catalog.movies[i] for i in dict.fromkeys(ids) if i in catalog.movies]
    return render_template("cards.html", movies=movies)


@app.get("/insights")
def insights():
    return render_template("insights.html", top=catalog.top[:10],
                           genres=catalog.genres.most_common(10),
                           histogram=sorted(catalog.histogram.items()), catalog=catalog)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
