# <img src="public/static/mark.svg" width="32" alt=""> EigaLens

**[Try EigaLens live on Vercel](https://eigalens.vercel.app/)**

Pick a film you love and discover what to watch next. EigaLens combines genres and viewer ratings to recommend similar films from a catalog of 9,742 movies. **Ansh Chimurkar** built the app with Flask using 100,836 anonymous ratings from MovieLens.

## Screenshots

### Discover

Search by title, browse popular picks, or narrow the list by genre.

[![EigaLens homepage with the Blade Runner 2049 backdrop, movie search and popular picks](docs/screenshots/discover.jpg)](https://eigalens.vercel.app/)

### Recommendations for Interstellar

See how many viewers liked both films and bookmark a pick for later.

[![Interstellar recommendations including Inception, Arrival and The Martian, with ratings and shared viewer counts](docs/screenshots/recommendations.jpg)](https://eigalens.vercel.app/movie/109487)

## Run locally

Use Python 3.10 or newer. From the project directory, run the following commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

On macOS or Linux use `python3 -m venv .venv` and substitute `.venv/bin/python` for `.\.venv\Scripts\python.exe`.

Open [EigaLens](http://127.0.0.1:5000) in your browser. Press Ctrl+C in the terminal to stop the development server. If your Python environment already has Flask installed, start with `python main.py`.

## Explore the catalog

- The homepage cycles through three illustrated scenes every eight seconds. Select a bar to switch scenes or the film title to see recommendations. The pause button remembers your choice in this browser.
- Searching pauses the slideshow. The system's reduced-motion setting disables automatic rotation, floating lights, cursor effects and ripples. Scene selection still works.
- Search by title or add a year, such as `Titanic 1953`. Use the arrow keys and Enter to select a suggestion. Partial or ambiguous searches show a list of choices.
- Select a poster to see up to 12 similar movies. Each result shows either a shared genre or the number of people who gave both movies at least four stars.
- Browse a curated selection of popular movies or filter by genre to see the most frequently rated and highest ranked films in that genre. **Surprise me** selects from the 500 highest ranked movies.
- Bookmark movies to save them in this browser. The watchlist stores IDs in local storage and sends them to the local app to render the saved cards. It does not affect recommendations.
- Open **Insights** for the top 10 movies, genre counts and rating distribution.

## How ranking works

[recommender.py](recommender.py) indexes the CSV files once at startup. A request scores each candidate against the selected movie and keeps the highest scores with a bounded heap. There is no movie-by-movie matrix.

1. **Genre similarity** uses cosine similarity on the genre sets. The format label IMAX and the missing-genre marker are excluded.
2. **Audience similarity** uses cosine similarity between sets of viewers who rated each movie at least 4 out of 5. The overlap is discounted by `shared / (shared + 5)`. A movie without shared genres needs at least three shared fans to qualify.
3. **Ranking** gives genres more weight when the selected movie has few fans. It adjusts the combined score using rating volume and a weighted average with 20 prior ratings at the catalog mean. This limits the influence of an isolated five-star review.

The movie cards display raw averages. The top-rated ranking and Insights chart use weighted averages. The service excludes the selected ID and returns an empty state if there is too little evidence. Weights are hand-tuned. The model does not analyze plots or use a signed-in profile.

## Check the results

Run these commands with the project environment active.

```sh
python -m unittest -v
python evaluate.py
```

[evaluate.py](evaluate.py) withholds every rating from viewers whose ID is divisible by five. For each held-out viewer with at least two likes, one random like is the starting point (random seed 42). The test compares the remaining likes with 12 recommendations from each method. Both break ties by training-set rating count and movie ID.

| Method | Viewers with at least one match | Share of slots matching known likes |
| --- | ---: | ---: |
| Genre cosine only | 45.1% | 7.7% |
| EigaLens hybrid | 74.6% | 20.4% |

This is one offline check on 122 viewers from the bundled dataset. It counts unrated films as misses and can favor widely rated movies. The genre baseline uses the same cleaned genre sets as the hybrid. The numbers do not measure satisfaction or compare against the original Tkinter program directly.

## Data and artwork

- The homepage heading uses a CSS adaptation of [React Bits BlurText](https://github.com/DavidHDev/react-bits/blob/main/src/content/TextAnimations/BlurText/BlurText.jsx). See the [React Bits license](public/static/react-bits-license.txt).

- Movie posters use a warm, pointer-following light and edge glow adapted from [React Bits SpotlightCard](https://github.com/DavidHDev/react-bits/tree/main/src/content/Components/SpotlightCard) by David Haz. Keyboard focus centers the light. [React Bits license](public/static/react-bits-license.txt).
- The amber mouse trail adapts [React Bits Glow Cursor](https://reactbits.dev/c/animations/glow-cursor) by David Haz for this Flask app. The [WebGL renderer](public/static/glow-cursor.js) runs locally without a React build. Browsers without WebGL 2 get a lighter CSS trail. See the [React Bits license](public/static/react-bits-license.txt).
- [GroupLens MovieLens latest-small](https://grouplens.org/datasets/movielens/latest/) supplies `movies.csv`, `ratings.csv` and `links.csv`. See [dataset terms and citation](MovieLens-README.txt). F. Maxwell Harper and Joseph A. Konstan, [The MovieLens Datasets](https://doi.org/10.1145/2827872), 2015.
- Search, rankings, charts and the banner work offline. The browser requests posters by IMDb ID from [MetaHub](https://stremio.github.io/stremio-addon-guide/step3). This requires internet access and sends the film IDs to the poster host. A title card appears if artwork is unavailable. No API key is needed.
- The [banner](public/static/hero.png) is AI-generated concept artwork inspired by *Blade Runner 2049*. See the [generation prompt](ARTWORK.md). The presentation in the repository describes the earlier desktop version.
