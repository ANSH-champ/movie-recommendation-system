"""A small, in-memory MovieLens index. No all-pairs similarity matrix."""

import csv
import heapq
import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path


def normalize(title):
    text = unicodedata.normalize("NFKD", title.casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(re.findall(r"\w+", text.replace("'", "").replace("&", " and ")))


@dataclass
class Movie:
    id: int
    title: str
    year: str
    genres: tuple[str, ...]
    imdb: str
    keys: set[str]
    fans: set[int] = field(default_factory=set)
    count: int = 0
    total: float = 0
    quality: float = 0

    @property
    def rating(self):
        return self.total / self.count if self.count else None

    @classmethod
    def from_row(cls, row, imdb):
        raw = row["title"].strip()
        date = re.search(r"\((\d{4})\)$", raw)
        year = date[1] if date else ""
        name = raw[:date.start()].strip() if date else raw
        primary, *aliases = name.split(" (")
        title = re.sub(r"^(.+), (The|An|A)$", r"\2 \1", primary)
        keys = {normalize(s) for s in (raw, name, primary, title, *aliases)}
        keys.update(f"{key} {year}" for key in list(keys) if year)
        genres = tuple(g for g in row["genres"].split("|")
                       if g and g not in {"IMAX", "(no genres listed)"})
        return cls(int(row["movieId"]), title, year, genres, imdb, keys)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


class Catalog:
    def __init__(self, directory=Path(__file__).resolve().parent):
        links = directory / "links.csv"
        posters = {r["movieId"]: r["imdbId"] for r in read_csv(links)} if links.exists() else {}
        self.movies = {}
        self.genres = Counter()
        self.histogram = Counter()
        for row in read_csv(directory / "movies.csv"):
            movie = Movie.from_row(row, posters.get(row["movieId"], ""))
            self.movies[movie.id] = movie
            self.genres.update(movie.genres)

        for row in read_csv(directory / "ratings.csv"):
            movie = self.movies[int(row["movieId"])]
            rating = float(row["rating"])
            self.histogram[rating] += 1
            movie.total += rating
            movie.count += 1
            if rating >= 4:
                movie.fans.add(int(row["userId"]))

        self.rating_count = self.histogram.total()
        mean = sum(m.total for m in self.movies.values()) / max(self.rating_count, 1)
        for movie in self.movies.values():
            # Twenty prior votes temper extreme averages on rarely rated films.
            movie.quality = (movie.total + 20 * mean) / (movie.count + 20)

        self.popular = sorted(self.movies.values(), key=lambda m: (-m.count, m.id))
        self.top = sorted(self.popular, key=lambda m: -m.quality)

    def search(self, query, limit=8):
        query = normalize(query)
        if not query:
            return []
        exact, prefix, partial = [], [], []
        for movie in self.popular:
            if query in movie.keys:
                exact.append(movie)
            elif any(key.startswith(query) for key in movie.keys):
                prefix.append(movie)
            elif any(query in key for key in movie.keys):
                partial.append(movie)
        return (exact + prefix + partial)[:limit]

    @staticmethod
    def similarity(seed, other):
        shared = set(seed.genres).intersection(other.genres)
        overlap = len(seed.fans & other.fans)
        if not shared and overlap < 3:
            return 0

        # Cosine on binary vectors. Shrink small co-like counts towards zero.
        content = len(shared) / math.sqrt(len(seed.genres) * len(other.genres)) if shared else 0
        audience = overlap / math.sqrt(len(seed.fans) * len(other.fans)) if overlap else 0
        audience *= overlap / (overlap + 5)

        # Lean on genre and reliable ratings when the seed has few fans.
        confidence = len(seed.fans) / (len(seed.fans) + 12)
        quality = (other.quality - 3.5) + 0.2 * min(other.count / 30, 1)
        relevance = (0.52 - 0.26 * confidence) * content + 0.65 * audience
        return relevance * (1 + 0.42 * quality)

    def recommend(self, movie_id, limit=12):
        seed = self.movies[movie_id]
        candidates = ((self.similarity(seed, movie), movie) for movie in self.popular
                      if movie.id != seed.id)
        best = heapq.nlargest(limit, ((score, m) for score, m in candidates if score > 0),
                              key=lambda pair: pair[0])
        return [movie for _, movie in best]
