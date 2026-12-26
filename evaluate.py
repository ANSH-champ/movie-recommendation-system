"""Compare rankings on viewers whose entire rating histories were held out."""

import csv
import heapq
import math
import random
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from recommender import Catalog, read_csv


def split_data(folder):
    root = Path(__file__).resolve().parent
    (folder / "movies.csv").write_bytes((root / "movies.csv").read_bytes())
    held_out = defaultdict(list)
    with (folder / "ratings.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["userId", "movieId", "rating", "timestamp"])
        writer.writeheader()
        for row in read_csv(root / "ratings.csv"):
            user = int(row["userId"])
            if user % 5:
                writer.writerow(row)
            elif float(row["rating"]) >= 4:
                held_out[user].append(int(row["movieId"]))
    return Catalog(folder), held_out


def genre_only(catalog, seed_id, limit):
    genres = set(catalog.movies[seed_id].genres)

    def score(m):
        common = len(genres.intersection(m.genres))
        return common / math.sqrt(len(genres) * len(m.genres)) if common else 0

    # Both methods break ties by training-set rating count, then movie ID.
    others = (m for m in catalog.popular if m.id != seed_id)
    return heapq.nlargest(limit, others, key=score)


def evaluate(limit=12):
    with TemporaryDirectory() as tmp:
        catalog, viewers = split_data(Path(tmp))

    rng = random.Random(42)
    trials = [(rng.choice(likes), set(likes)) for likes in viewers.values() if len(likes) >= 2]
    print(f"{len(trials)} held-out viewers, one random liked movie per viewer")
    for name, rank in [("Genre only", lambda i: genre_only(catalog, i, limit)),
                       ("Hybrid", lambda i: catalog.recommend(i, limit))]:
        matches = [sum(m.id in likes for m in rank(seed)) for seed, likes in trials]
        hits = sum(count > 0 for count in matches)
        print(f"{name} | Hit rate at {limit} = {hits/len(trials):.1%} | "
              f"Precision at {limit} = {sum(matches)/(len(trials)*limit):.1%}")


if __name__ == "__main__":
    evaluate()
