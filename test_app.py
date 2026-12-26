import unittest
from dataclasses import replace

from main import app, catalog


class RankingTests(unittest.TestCase):
    def test_search_prioritizes_exact_display_title(self):
        for query, expected in [("the MATRIX", 2571), ("The Matrix (1999)", 2571),
                                ("Spirited Away", 5618), ("leon: the professional", 293),
                                ("Titanic 1953", 3404), ("Toy Story [1995]", 1)]:
            with self.subTest(query=query):
                self.assertEqual(catalog.search(query)[0].id, expected)

    def test_empty_and_punctuation(self):
        for query in ("", "   ", "[", "(.*)", "unknownzzzz"):
            self.assertEqual(catalog.search(query), [])

    def test_recommendations_unique_and_reproducible(self):
        for seed in (1, 79132, 109487, 3404, 2571):
            with self.subTest(seed=seed):
                ids = [m.id for m in catalog.recommend(seed)]
                self.assertEqual(len(set(ids)), 12)
                self.assertNotIn(seed, ids)
                self.assertEqual(ids[:4], [m.id for m in catalog.recommend(seed, 4)])

    def test_fans_change_rank_among_genre_ties(self):
        seed = replace(catalog.movies[1], fans={1, 2, 3, 4})
        similar = replace(seed, id=2, fans={1, 2, 3})
        different = replace(seed, id=3, fans={5, 6, 7})
        self.assertGreater(catalog.similarity(seed, similar), catalog.similarity(seed, different))

    def test_sparse_data(self):
        seed = replace(catalog.movies[1], fans=set())
        self.assertGreater(catalog.similarity(seed, catalog.movies[2355]), 0)
        self.assertEqual(catalog.similarity(seed, catalog.movies[2571]), 0)
        self.assertEqual(catalog.recommend(166024), [])

    def test_isolated_perfect_scores_are_tempered(self):
        rare = next(m for m in catalog.popular if m.count == 1 and m.rating == 5)
        self.assertLess(rare.quality, catalog.top[0].quality)


class PageTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_ambiguous_search_lists_years(self):
        page = self.client.get("/search?q=Titanic")
        self.assertEqual(page.status_code, 200)
        for year in (1953, 1997):
            self.assertIn(str(year).encode(), page.data)
        self.assertEqual(self.client.get("/search?q=Titanic+1953").location, "/movie/3404")

    def test_autocomplete(self):
        results = self.client.get("/suggest?q=the+dark+knight").get_json()
        self.assertLessEqual(len(results), 5)
        self.assertEqual(results[0]["id"], 58559)
        self.assertEqual(self.client.get("/suggest?q=%5B").get_json(), [])

    def test_search_escapes_query(self):
        page = self.client.get("/search?q=%3Cscript%3Ebad%3C/script%3E")
        self.assertNotIn(b"<script>bad", page.data)
        self.assertIn(b"No titles found", page.data)

    def test_pages(self):
        for path in ("/", "/?genre=Drama", "/insights", "/watchlist", "/surprise", "/movie/166024"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path, follow_redirects=True).status_code, 200)
        self.assertEqual(self.client.get("/movie/99999999").status_code, 404)
        self.assertIn(b"viewers liked both", self.client.get("/movie/1").data)

    def test_watchlist_preserves_order_and_skips_deleted_ids(self):
        page = self.client.post("/watchlist/cards", json=[318, 99999999, 1, 1])
        self.assertEqual(page.data.count(b"<article "), 2)
        self.assertLess(page.data.index(b"Shawshank"), page.data.index(b"Toy Story"))
        self.assertEqual(self.client.post("/watchlist/cards", json=["1"]).status_code, 400)


if __name__ == "__main__":
    unittest.main()
