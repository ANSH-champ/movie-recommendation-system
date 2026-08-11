from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ============== COLOR THEME ==============
BG_DARK = RGBColor(0x0D, 0x0D, 0x0D)
BG_CARD = RGBColor(0x1A, 0x1A, 0x2E)
ACCENT_CYAN = RGBColor(0x00, 0xD4, 0xFF)
ACCENT_MAGENTA = RGBColor(0xFF, 0x00, 0x80)
ACCENT_GOLD = RGBColor(0xFF, 0xD7, 0x00)
ACCENT_GREEN = RGBColor(0x00, 0xFF, 0x88)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xBB, 0xBB, 0xBB)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)
GRADIENT_BLUE = RGBColor(0x00, 0x47, 0x7A)
ORANGE = RGBColor(0xFF, 0x65, 0x00)


def set_slide_bg(slide, color):
    """Set solid background color for a slide"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape(slide, left, top, width, height, fill_color, 
              border_color=None, border_width=Pt(0)):
    """Add a rounded rectangle shape"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = border_width
    else:
        shape.line.fill.background()
    return shape


def add_text_box(slide, left, top, width, height, text, 
                 font_size=18, font_color=WHITE, bold=False,
                 alignment=PP_ALIGN.LEFT, font_name='Segoe UI'):
    """Add a text box with formatting"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_bullet_slide_content(slide, left, top, width, height, 
                              items, font_size=16, 
                              font_color=WHITE, bullet_color=ACCENT_CYAN):
    """Add bulleted text"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = font_color
        p.font.name = 'Segoe UI'
        p.space_after = Pt(8)
        p.level = 0
    return txBox


def add_icon_text(slide, left, top, icon, text, 
                  font_size=16, color=WHITE):
    """Add emoji icon with text"""
    add_text_box(slide, left, top, Inches(6), Inches(0.5),
                 f"{icon}  {text}", font_size, color)


# =====================================================
# SLIDE 1: TITLE SLIDE
# =====================================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
set_slide_bg(slide1, BG_DARK)

# Top accent line
add_shape(slide1, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

# Main title card
add_shape(slide1, Inches(1.5), Inches(1.2), 
          Inches(10.333), Inches(4.5), BG_CARD, ACCENT_CYAN, Pt(2))

# Movie emoji row
add_text_box(slide1, Inches(1.5), Inches(1.4), 
             Inches(10.333), Inches(1),
             "🎬 🎥 🍿 🎞️ ⭐", 40, ACCENT_GOLD, 
             alignment=PP_ALIGN.CENTER)

# Title
add_text_box(slide1, Inches(1.5), Inches(2.3), 
             Inches(10.333), Inches(1),
             "MOVIE RECOMMENDATION SYSTEM", 42, WHITE, True, 
             PP_ALIGN.CENTER)

# Subtitle
add_text_box(slide1, Inches(1.5), Inches(3.3), 
             Inches(10.333), Inches(0.6),
             "Content-Based Filtering Using Machine Learning", 
             22, ACCENT_CYAN, False, PP_ALIGN.CENTER)

# Divider line
add_shape(slide1, Inches(4.5), Inches(4.1), 
          Inches(4.333), Inches(0.03), ACCENT_MAGENTA)

# Author info
add_text_box(slide1, Inches(1.5), Inches(4.4), 
             Inches(10.333), Inches(0.5),
             "Presented by: [YOUR NAME]  |  [YOUR COLLEGE]  |  [DATE]", 
             16, LIGHT_GRAY, False, PP_ALIGN.CENTER)

# Bottom tech tags
tags = "Python  •  Tkinter  •  Scikit-Learn  •  Pandas  •  Matplotlib"
add_text_box(slide1, Inches(1.5), Inches(5.2), 
             Inches(10.333), Inches(0.5),
             tags, 14, ACCENT_GREEN, False, PP_ALIGN.CENTER)

# Bottom accent line
add_shape(slide1, Inches(0), Inches(7.44), 
          Inches(13.333), Inches(0.06), ACCENT_MAGENTA)


# =====================================================
# SLIDE 2: TABLE OF CONTENTS
# =====================================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide2, BG_DARK)

add_shape(slide2, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide2, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "📋 TABLE OF CONTENTS", 32, ACCENT_CYAN, True)

add_shape(slide2, Inches(0.5), Inches(1.1), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

toc_items = [
    ("01", "Introduction & Problem Statement", "🎯"),
    ("02", "Objectives of the Project", "🏆"),
    ("03", "Technologies & Tools Used", "🛠️"),
    ("04", "Dataset Description", "📊"),
    ("05", "System Architecture & Workflow", "⚙️"),
    ("06", "Algorithm: Content-Based Filtering (TF-IDF)", "🧠"),
    ("07", "Code Walkthrough", "💻"),
    ("08", "GUI Interface & Screenshots", "🖥️"),
    ("09", "Visualization & Analytics", "📈"),
    ("10", "Results & Demonstration", "✅"),
    ("11", "Future Enhancements", "🚀"),
    ("12", "Conclusion & References", "📚"),
]

for i, (num, title, icon) in enumerate(toc_items):
    y_pos = Inches(1.4 + i * 0.46)
    # Number badge
    badge = add_shape(slide2, Inches(1), y_pos, 
                      Inches(0.6), Inches(0.38), ACCENT_CYAN)
    badge.text_frame.paragraphs[0].text = num
    badge.text_frame.paragraphs[0].font.size = Pt(13)
    badge.text_frame.paragraphs[0].font.bold = True
    badge.text_frame.paragraphs[0].font.color.rgb = BG_DARK
    badge.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    add_text_box(slide2, Inches(1.8), y_pos, 
                 Inches(8), Inches(0.38),
                 f"{icon}  {title}", 16, WHITE)


# =====================================================
# SLIDE 3: INTRODUCTION
# =====================================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide3, BG_DARK)

add_shape(slide3, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide3, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🎯 INTRODUCTION & PROBLEM STATEMENT", 
             30, ACCENT_CYAN, True)

add_shape(slide3, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Left card - Problem
add_shape(slide3, Inches(0.5), Inches(1.4), 
          Inches(5.8), Inches(5.2), BG_CARD, ACCENT_CYAN, Pt(1))

add_text_box(slide3, Inches(0.8), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "❗ The Problem", 22, ACCENT_MAGENTA, True)

problem_items = [
    "• Users face information overload with thousands of movies",
    "• Difficult to discover new movies matching personal taste",
    "• Manual browsing is time-consuming and inefficient",
    "• Generic \"top lists\" don't consider individual preferences",
]
add_bullet_slide_content(slide3, Inches(0.8), Inches(2.2), 
                          Inches(5.3), Inches(3.5),
                          problem_items, 15, LIGHT_GRAY)

# Right card - Solution
add_shape(slide3, Inches(7), Inches(1.4), 
          Inches(5.8), Inches(5.2), BG_CARD, ACCENT_GREEN, Pt(1))

add_text_box(slide3, Inches(7.3), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "✅ Our Solution", 22, ACCENT_GREEN, True)

solution_items = [
    "• ML-powered recommendation engine",
    "• Content-based filtering using TF-IDF vectorization",
    "• Cosine similarity for finding related movies",
    "• Professional GUI dashboard with Tkinter",
    "• Interactive data visualizations with Matplotlib",
]
add_bullet_slide_content(slide3, Inches(7.3), Inches(2.2), 
                          Inches(5.3), Inches(3.5),
                          solution_items, 15, LIGHT_GRAY)


# =====================================================
# SLIDE 4: OBJECTIVES
# =====================================================
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide4, BG_DARK)

add_shape(slide4, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide4, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🏆 PROJECT OBJECTIVES", 30, ACCENT_CYAN, True)

add_shape(slide4, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

objectives = [
    ("🎯", "Build an intelligent movie recommendation system using ML"),
    ("📊", "Analyze movie datasets (movies.csv, ratings.csv) effectively"),
    ("🧠", "Implement TF-IDF vectorization & cosine similarity algorithm"),
    ("🖥️", "Create an attractive, user-friendly GUI using Tkinter"),
    ("📈", "Provide insightful data visualizations (graphs & charts)"),
    ("⚡", "Deliver fast, accurate, personalized recommendations"),
]

for i, (icon, obj) in enumerate(objectives):
    row = i // 2
    col = i % 2
    x = Inches(0.5 + col * 6.3)
    y = Inches(1.4 + row * 1.8)
    
    card = add_shape(slide4, x, y, Inches(5.8), 
                     Inches(1.5), BG_CARD, ACCENT_CYAN, Pt(1))
    add_text_box(slide4, x + Inches(0.2), y + Inches(0.15), 
                 Inches(0.6), Inches(0.6), icon, 28, WHITE)
    add_text_box(slide4, x + Inches(0.9), y + Inches(0.25), 
                 Inches(4.6), Inches(1), obj, 15, LIGHT_GRAY)


# =====================================================
# SLIDE 5: TECHNOLOGIES
# =====================================================
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide5, BG_DARK)

add_shape(slide5, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide5, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🛠️ TECHNOLOGIES & TOOLS USED", 30, ACCENT_CYAN, True)

add_shape(slide5, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

techs = [
    ("🐍", "Python 3.x", "Core programming language", ACCENT_CYAN),
    ("🖼️", "Tkinter + ttk", "GUI framework for desktop app", ACCENT_GREEN),
    ("🐼", "Pandas + NumPy", "Data manipulation & analysis", ACCENT_GOLD),
    ("🤖", "Scikit-Learn", "TF-IDF Vectorizer & Cosine Similarity", ACCENT_MAGENTA),
    ("📊", "Matplotlib", "Data visualization & graphs", ORANGE),
    ("📁", "CSV Dataset", "MovieLens movies.csv & ratings.csv", LIGHT_GRAY),
]

for i, (icon, name, desc, color) in enumerate(techs):
    row = i // 3
    col = i % 3
    x = Inches(0.5 + col * 4.2)
    y = Inches(1.4 + row * 2.8)
    
    card = add_shape(slide5, x, y, Inches(3.8), 
                     Inches(2.3), BG_CARD, color, Pt(2))
    add_text_box(slide5, x, y + Inches(0.2), 
                 Inches(3.8), Inches(0.6), icon, 36, 
                 color, alignment=PP_ALIGN.CENTER)
    add_text_box(slide5, x, y + Inches(0.9), 
                 Inches(3.8), Inches(0.5), name, 18, 
                 WHITE, True, PP_ALIGN.CENTER)
    add_text_box(slide5, x, y + Inches(1.4), 
                 Inches(3.8), Inches(0.6), desc, 13, 
                 LIGHT_GRAY, False, PP_ALIGN.CENTER)


# =====================================================
# SLIDE 6: DATASET DESCRIPTION
# =====================================================
slide6 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide6, BG_DARK)

add_shape(slide6, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide6, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "📊 DATASET DESCRIPTION", 30, ACCENT_CYAN, True)

add_shape(slide6, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# movies.csv card
add_shape(slide6, Inches(0.5), Inches(1.4), 
          Inches(5.8), Inches(5.2), BG_CARD, ACCENT_CYAN, Pt(1.5))

add_text_box(slide6, Inches(0.8), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "📁 movies.csv", 22, ACCENT_CYAN, True)

movies_info = [
    "• Contains movie metadata",
    "• Columns: movieId, title, genres",
    "• Genres are pipe-separated (Action|Comedy|Drama)",
    "• Used for content-based feature extraction",
    "• Example: 'Toy Story (1995)' → Animation|Children|Comedy",
]
add_bullet_slide_content(slide6, Inches(0.8), Inches(2.2), 
                          Inches(5.3), Inches(3.5),
                          movies_info, 14, LIGHT_GRAY)

# ratings.csv card
add_shape(slide6, Inches(7), Inches(1.4), 
          Inches(5.8), Inches(5.2), BG_CARD, ACCENT_GOLD, Pt(1.5))

add_text_box(slide6, Inches(7.3), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "📁 ratings.csv", 22, ACCENT_GOLD, True)

ratings_info = [
    "• Contains user rating data",
    "• Columns: userId, movieId, rating, timestamp",
    "• Rating scale: 0.5 to 5.0 stars",
    "• Used for computing average ratings",
    "• Powers the 'Top Rated Movies' visualization",
]
add_bullet_slide_content(slide6, Inches(7.3), Inches(2.2), 
                          Inches(5.3), Inches(3.5),
                          ratings_info, 14, LIGHT_GRAY)


# =====================================================
# SLIDE 7: SYSTEM ARCHITECTURE
# =====================================================
slide7 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide7, BG_DARK)

add_shape(slide7, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide7, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "⚙️ SYSTEM ARCHITECTURE & WORKFLOW", 
             30, ACCENT_CYAN, True)

add_shape(slide7, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Flow steps
steps = [
    ("1️⃣", "DATA\nLOADING", "Load movies.csv\n& ratings.csv\nusing Pandas", ACCENT_CYAN),
    ("2️⃣", "FEATURE\nEXTRACTION", "TF-IDF Vectorizer\non movie genres\ntext data", ACCENT_GREEN),
    ("3️⃣", "SIMILARITY\nMATRIX", "Compute cosine\nsimilarity between\nall movies", ACCENT_GOLD),
    ("4️⃣", "USER\nINPUT", "User enters movie\nname in GUI\nsearch box", ACCENT_MAGENTA),
    ("5️⃣", "RECOMMEND", "Find top 10 most\nsimilar movies\n& display results", ORANGE),
]

for i, (num, title, desc, color) in enumerate(steps):
    x = Inches(0.3 + i * 2.6)
    y = Inches(1.6)
    
    card = add_shape(slide7, x, y, Inches(2.3), 
                     Inches(3.5), BG_CARD, color, Pt(2))
    add_text_box(slide7, x, y + Inches(0.15), 
                 Inches(2.3), Inches(0.5), num, 28, 
                 color, alignment=PP_ALIGN.CENTER)
    add_text_box(slide7, x, y + Inches(0.7), 
                 Inches(2.3), Inches(0.7), title, 14, 
                 WHITE, True, PP_ALIGN.CENTER)
    add_text_box(slide7, x + Inches(0.15), y + Inches(1.6), 
                 Inches(2), Inches(1.5), desc, 12, 
                 LIGHT_GRAY, False, PP_ALIGN.CENTER)
    
    # Arrow between steps
    if i < len(steps) - 1:
        add_text_box(slide7, Inches(2.35 + i * 2.6), 
                     Inches(2.8), Inches(0.5), Inches(0.5),
                     "→", 28, ACCENT_CYAN, True, PP_ALIGN.CENTER)

# Bottom summary
add_shape(slide7, Inches(0.5), Inches(5.5), 
          Inches(12.3), Inches(1.3), BG_CARD, ACCENT_CYAN, Pt(1))
add_text_box(slide7, Inches(0.8), Inches(5.6), 
             Inches(11.8), Inches(1),
             "💡 Key Insight: The entire similarity matrix is precomputed at startup, "
             "making real-time recommendations instant! The GUI serves as an interactive "
             "dashboard combining search, recommendations, and data analytics.",
             14, LIGHT_GRAY)


# =====================================================
# SLIDE 8: ALGORITHM EXPLANATION
# =====================================================
slide8 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide8, BG_DARK)

add_shape(slide8, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide8, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🧠 ALGORITHM: TF-IDF + COSINE SIMILARITY", 
             28, ACCENT_CYAN, True)

add_shape(slide8, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# TF-IDF Card
add_shape(slide8, Inches(0.5), Inches(1.4), 
          Inches(5.8), Inches(2.5), BG_CARD, ACCENT_CYAN, Pt(1.5))
add_text_box(slide8, Inches(0.8), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "📐 TF-IDF (Term Frequency-Inverse Document Frequency)", 
             16, ACCENT_CYAN, True)

tfidf_desc = [
    "• Converts genre text into numerical vectors",
    "• TF: How often a genre appears in a movie",
    "• IDF: How rare a genre is across all movies",
    "• Result: Weighted feature matrix for all movies",
]
add_bullet_slide_content(slide8, Inches(0.8), Inches(2.1), 
                          Inches(5.3), Inches(1.5),
                          tfidf_desc, 13, LIGHT_GRAY)

# Cosine Similarity Card
add_shape(slide8, Inches(7), Inches(1.4), 
          Inches(5.8), Inches(2.5), BG_CARD, ACCENT_GREEN, Pt(1.5))
add_text_box(slide8, Inches(7.3), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "📏 Cosine Similarity", 16, ACCENT_GREEN, True)

cosine_desc = [
    "• Measures angle between two movie vectors",
    "• Score range: 0 (no similarity) to 1 (identical)",
    "• cos(θ) = (A·B) / (||A|| × ||B||)",
    "• Top N highest scores = recommendations",
]
add_bullet_slide_content(slide8, Inches(7.3), Inches(2.1), 
                          Inches(5.3), Inches(1.5),
                          cosine_desc, 13, LIGHT_GRAY)

# Formula card
add_shape(slide8, Inches(0.5), Inches(4.2), 
          Inches(12.3), Inches(2.8), BG_CARD, ACCENT_GOLD, Pt(1.5))
add_text_box(slide8, Inches(0.8), Inches(4.3), 
             Inches(11.8), Inches(0.5),
             "📝 How It Works - Step by Step:", 
             18, ACCENT_GOLD, True)

how_items = [
    "1. Genre strings are extracted: 'Action|Comedy|Drama' → treated as text documents",
    "2. TfidfVectorizer converts genres into a sparse numerical matrix (feature vectors)",
    "3. cosine_similarity() computes pairwise similarity scores between ALL movie pairs",
    "4. When user searches, we find the movie index and sort by similarity scores",
    "5. Top 10 most similar movies (excluding itself) are returned as recommendations",
]
add_bullet_slide_content(slide8, Inches(0.8), Inches(4.9), 
                          Inches(11.5), Inches(2),
                          how_items, 14, LIGHT_GRAY)


# =====================================================
# SLIDE 9: CODE WALKTHROUGH
# =====================================================
slide9 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide9, BG_DARK)

add_shape(slide9, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide9, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "💻 CODE WALKTHROUGH - KEY COMPONENTS", 
             28, ACCENT_CYAN, True)

add_shape(slide9, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Code block 1 - Data Loading
add_shape(slide9, Inches(0.5), Inches(1.3), 
          Inches(6), Inches(2.2), RGBColor(0x11, 0x11, 0x11), 
          ACCENT_CYAN, Pt(1))
add_text_box(slide9, Inches(0.7), Inches(1.35), 
             Inches(5.6), Inches(0.35),
             "📦 Data Loading & Preprocessing", 
             14, ACCENT_CYAN, True)
code1 = ("movies = pd.read_csv('movies.csv')\n"
         "ratings = pd.read_csv('ratings.csv')\n"
         "movies['genres'] = movies['genres'].fillna('')\n"
         "vectorizer = TfidfVectorizer(stop_words='english')\n"
         "features = vectorizer.fit_transform(movies['genres'])\n"
         "similarity = cosine_similarity(features)")
add_text_box(slide9, Inches(0.7), Inches(1.75), 
             Inches(5.6), Inches(1.7), code1, 11, 
             ACCENT_GREEN, font_name='Consolas')

# Code block 2 - Recommend function
add_shape(slide9, Inches(7), Inches(1.3), 
          Inches(5.8), Inches(2.2), RGBColor(0x11, 0x11, 0x11), 
          ACCENT_GOLD, Pt(1))
add_text_box(slide9, Inches(7.2), Inches(1.35), 
             Inches(5.4), Inches(0.35),
             "🔍 Recommendation Function", 14, ACCENT_GOLD, True)
code2 = ("def recommend(movie_name, n=10):\n"
         "    idx = movies[movies['title'].str\n"
         "        .contains(movie_name)].index[0]\n"
         "    scores = sorted(enumerate(\n"
         "        similarity[idx]),key=lambda x:x[1],\n"
         "        reverse=True)[1:n+1]\n"
         "    return [movies.iloc[i[0]]['title']\n"
         "            for i in scores]")
add_text_box(slide9, Inches(7.2), Inches(1.75), 
             Inches(5.4), Inches(1.7), code2, 11, 
             ACCENT_GREEN, font_name='Consolas')

# Code block 3 - GUI Setup
add_shape(slide9, Inches(0.5), Inches(3.8), 
          Inches(6), Inches(2.2), RGBColor(0x11, 0x11, 0x11), 
          ACCENT_MAGENTA, Pt(1))
add_text_box(slide9, Inches(0.7), Inches(3.85), 
             Inches(5.6), Inches(0.35),
             "🖥️ GUI Interface Setup", 14, ACCENT_MAGENTA, True)
code3 = ("root = tk.Tk()\n"
         "root.title('Movie Recommendation System')\n"
         "root.geometry('1000x700')\n"
         "root.configure(bg='#1e1e1e')\n"
         "style = ttk.Style()\n"
         "style.theme_use('clam')")
add_text_box(slide9, Inches(0.7), Inches(4.25), 
             Inches(5.6), Inches(1.7), code3, 11, 
             ACCENT_GREEN, font_name='Consolas')

# Code block 4 - Visualization
add_shape(slide9, Inches(7), Inches(3.8), 
          Inches(5.8), Inches(2.2), RGBColor(0x11, 0x11, 0x11), 
          ORANGE, Pt(1))
add_text_box(slide9, Inches(7.2), Inches(3.85), 
             Inches(5.4), Inches(0.35),
             "📊 Visualization Functions", 14, ORANGE, True)
code4 = ("def show_top_graph():\n"
         "    top = movies.sort_values(\n"
         "        'avg_rating',ascending=False).head(10)\n"
         "    plt.barh(top['title'],top['avg_rating'])\n"
         "    plt.title('Top Rated Movies')\n"
         "    plt.show()")
add_text_box(slide9, Inches(7.2), Inches(4.25), 
             Inches(5.4), Inches(1.7), code4, 11, 
             ACCENT_GREEN, font_name='Consolas')

# Module summary
add_shape(slide9, Inches(0.5), Inches(6.2), 
          Inches(12.3), Inches(0.9), BG_CARD, ACCENT_CYAN, Pt(1))
add_text_box(slide9, Inches(0.8), Inches(6.3), 
             Inches(11.8), Inches(0.6),
             "📦 Modules Used:  pandas  •  numpy  •  sklearn.feature_extraction"
             "  •  sklearn.metrics.pairwise  •  matplotlib  •  tkinter", 
             13, LIGHT_GRAY, False, PP_ALIGN.CENTER)


# =====================================================
# SLIDE 10: GUI SCREENSHOTS - MAIN INTERFACE
# =====================================================
slide10 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide10, BG_DARK)

add_shape(slide10, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide10, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🖥️ GUI INTERFACE - MAIN DASHBOARD", 
             28, ACCENT_CYAN, True)

add_shape(slide10, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Screenshot placeholder - Main window
add_shape(slide10, Inches(0.8), Inches(1.4), 
          Inches(7.5), Inches(5.2), RGBColor(0x22, 0x22, 0x22), 
          ACCENT_CYAN, Pt(2))
add_text_box(slide10, Inches(0.8), Inches(3.2), 
             Inches(7.5), Inches(1),
             "📸 INSERT SCREENSHOT HERE\n(Main Dashboard - Initial State)", 
             18, ACCENT_CYAN, False, PP_ALIGN.CENTER)
add_text_box(slide10, Inches(0.8), Inches(4.5), 
             Inches(7.5), Inches(0.5),
             "Right-click → Replace with: screenshot_main.png", 
             12, LIGHT_GRAY, False, PP_ALIGN.CENTER)

# Features callout cards
features_list = [
    ("🎬", "Dark themed UI\nwith cyan accents"),
    ("🔍", "Movie search\ninput field"),
    ("📋", "Results display\ntext area"),
    ("📊", "4 interactive\nbuttons"),
]

for i, (icon, desc) in enumerate(features_list):
    y = Inches(1.5 + i * 1.25)
    add_shape(slide10, Inches(9), y, 
              Inches(3.8), Inches(1), BG_CARD, ACCENT_GREEN, Pt(1))
    add_text_box(slide10, Inches(9.2), y + Inches(0.1), 
                 Inches(0.5), Inches(0.5), icon, 22, ACCENT_GREEN)
    add_text_box(slide10, Inches(9.7), y + Inches(0.1), 
                 Inches(2.9), Inches(0.8), desc, 13, WHITE)


# =====================================================
# SLIDE 11: GUI SCREENSHOTS - RECOMMENDATIONS
# =====================================================
slide11 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide11, BG_DARK)

add_shape(slide11, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide11, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🖥️ GUI - RECOMMENDATION RESULTS", 
             28, ACCENT_CYAN, True)

add_shape(slide11, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Screenshot placeholder - With results
add_shape(slide11, Inches(0.5), Inches(1.4), 
          Inches(6), Inches(5.2), RGBColor(0x22, 0x22, 0x22), 
          ACCENT_GOLD, Pt(2))
add_text_box(slide11, Inches(0.5), Inches(3.2), 
             Inches(6), Inches(1),
             "📸 INSERT SCREENSHOT\n(After searching 'Toy Story')", 
             16, ACCENT_GOLD, False, PP_ALIGN.CENTER)

# Screenshot placeholder - Error state
add_shape(slide11, Inches(7), Inches(1.4), 
          Inches(5.8), Inches(2.3), RGBColor(0x22, 0x22, 0x22), 
          ACCENT_MAGENTA, Pt(2))
add_text_box(slide11, Inches(7), Inches(2.2), 
             Inches(5.8), Inches(0.8),
             "📸 INSERT SCREENSHOT\n(Warning: Empty Input)", 
             14, ACCENT_MAGENTA, False, PP_ALIGN.CENTER)

# Screenshot placeholder - Not found
add_shape(slide11, Inches(7), Inches(4.0), 
          Inches(5.8), Inches(2.6), RGBColor(0x22, 0x22, 0x22), 
          ORANGE, Pt(2))
add_text_box(slide11, Inches(7), Inches(4.8), 
             Inches(5.8), Inches(0.8),
             "📸 INSERT SCREENSHOT\n(Movie Not Found Result)", 
             14, ORANGE, False, PP_ALIGN.CENTER)


# =====================================================
# SLIDE 12: VISUALIZATION SCREENSHOTS
# =====================================================
slide12 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide12, BG_DARK)

add_shape(slide12, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide12, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "📈 DATA VISUALIZATIONS & ANALYTICS", 
             28, ACCENT_CYAN, True)

add_shape(slide12, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Graph 1 - Top Rated
add_shape(slide12, Inches(0.3), Inches(1.4), 
          Inches(4.1), Inches(2.6), RGBColor(0x22, 0x22, 0x22), 
          ACCENT_CYAN, Pt(2))
add_text_box(slide12, Inches(0.3), Inches(2.3), 
             Inches(4.1), Inches(0.8),
             "📸 Top Rated Movies\n(Horizontal Bar Chart)", 
             13, ACCENT_CYAN, False, PP_ALIGN.CENTER)

# Graph 2 - Genres
add_shape(slide12, Inches(4.6), Inches(1.4), 
          Inches(4.1), Inches(2.6), RGBColor(0x22, 0x22, 0x22), 
          ACCENT_GREEN, Pt(2))
add_text_box(slide12, Inches(4.6), Inches(2.3), 
             Inches(4.1), Inches(0.8),
             "📸 Top Genres\n(Vertical Bar Chart)", 
             13, ACCENT_GREEN, False, PP_ALIGN.CENTER)

# Graph 3 - Distribution
add_shape(slide12, Inches(8.9), Inches(1.4), 
          Inches(4.1), Inches(2.6), RGBColor(0x22, 0x22, 0x22), 
          ACCENT_GOLD, Pt(2))
add_text_box(slide12, Inches(8.9), Inches(2.3), 
             Inches(4.1), Inches(0.8),
             "📸 Rating Distribution\n(Histogram)", 
             13, ACCENT_GOLD, False, PP_ALIGN.CENTER)

# Description cards
add_shape(slide12, Inches(0.3), Inches(4.3), 
          Inches(4.1), Inches(2.8), BG_CARD, ACCENT_CYAN, Pt(1))
add_text_box(slide12, Inches(0.5), Inches(4.4), 
             Inches(3.7), Inches(0.4),
             "📊 Top Rated Movies Graph", 14, ACCENT_CYAN, True)
desc1 = ("• Horizontal bar chart showing top 10\n"
         "  highest-rated movies\n"
         "• Average rating from all users\n"
         "• Helps identify best movies in dataset")
add_text_box(slide12, Inches(0.5), Inches(4.9), 
             Inches(3.7), Inches(1.8), desc1, 12, LIGHT_GRAY)

add_shape(slide12, Inches(4.6), Inches(4.3), 
          Inches(4.1), Inches(2.8), BG_CARD, ACCENT_GREEN, Pt(1))
add_text_box(slide12, Inches(4.8), Inches(4.4), 
             Inches(3.7), Inches(0.4),
             "🎭 Genre Distribution Graph", 14, ACCENT_GREEN, True)
desc2 = ("• Vertical bar chart of top 10 genres\n"
         "• Genre extracted by splitting '|'\n"
         "• Shows most popular categories\n"
         "• Drama, Comedy usually dominate")
add_text_box(slide12, Inches(4.8), Inches(4.9), 
             Inches(3.7), Inches(1.8), desc2, 12, LIGHT_GRAY)

add_shape(slide12, Inches(8.9), Inches(4.3), 
          Inches(4.1), Inches(2.8), BG_CARD, ACCENT_GOLD, Pt(1))
add_text_box(slide12, Inches(9.1), Inches(4.4), 
             Inches(3.7), Inches(0.4),
             "⭐ Ratings Distribution Graph", 14, ACCENT_GOLD, True)
desc3 = ("• Histogram of all user ratings\n"
         "• Shows rating frequency (0.5 - 5.0)\n"
         "• Reveals user rating patterns\n"
         "• Most ratings cluster around 3-4")
add_text_box(slide12, Inches(9.1), Inches(4.9), 
             Inches(3.7), Inches(1.8), desc3, 12, LIGHT_GRAY)


# =====================================================
# SLIDE 13: RESULTS
# =====================================================
slide13 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide13, BG_DARK)

add_shape(slide13, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide13, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "✅ RESULTS & DEMONSTRATION", 28, ACCENT_CYAN, True)

add_shape(slide13, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Example results
add_shape(slide13, Inches(0.5), Inches(1.4), 
          Inches(5.8), Inches(5.2), BG_CARD, ACCENT_GREEN, Pt(1.5))
add_text_box(slide13, Inches(0.8), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "🔍 Search: 'Toy Story'", 20, ACCENT_GREEN, True)

example_results = [
    "1.  Toy Story 2 (1999)",
    "2.  Antz (1998)",
    "3.  Adventures of Rocky and Bullwinkle (2000)",
    "4.  Emperor's New Groove (2000)",
    "5.  Monsters, Inc. (2001)",
    "6.  DuckTales: The Movie (1990)",
    "7.  Bug's Life, A (1998)",
    "8.  Shrek (2001)",
    "9.  Finding Nemo (2003)",
    "10. Ice Age (2002)",
]
add_bullet_slide_content(slide13, Inches(0.8), Inches(2.2), 
                          Inches(5.3), Inches(4),
                          example_results, 14, WHITE)

# Key results
add_shape(slide13, Inches(7), Inches(1.4), 
          Inches(5.8), Inches(5.2), BG_CARD, ACCENT_CYAN, Pt(1.5))
add_text_box(slide13, Inches(7.3), Inches(1.5), 
             Inches(5.3), Inches(0.5),
             "📊 Key Results", 20, ACCENT_CYAN, True)

key_results = [
    "✅ Successfully recommends similar movies",
    "✅ Genre-based matching works accurately",
    "✅ GUI is responsive and user-friendly",
    "✅ Graphs provide useful data insights",
    "✅ Handles edge cases (empty input, not found)",
    "✅ Precomputed similarity = instant results",
    "✅ Processes 10,000+ movies efficiently",
    "✅ Clean, dark-themed professional UI",
]
add_bullet_slide_content(slide13, Inches(7.3), Inches(2.2), 
                          Inches(5.3), Inches(4),
                          key_results, 14, LIGHT_GRAY)


# =====================================================
# SLIDE 14: FUTURE ENHANCEMENTS
# =====================================================
slide14 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide14, BG_DARK)

add_shape(slide14, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide14, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "🚀 FUTURE ENHANCEMENTS", 30, ACCENT_CYAN, True)

add_shape(slide14, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

enhancements = [
    ("🤝", "Collaborative Filtering",
     "Add user-based & item-based collaborative filtering for hybrid recommendations"),
    ("🌐", "Web Application",
     "Convert to Flask/Django web app with REST API for broader accessibility"),
    ("🎭", "Deep Learning",
     "Use neural networks (Autoencoders, NCF) for better accuracy"),
    ("🔐", "User Profiles",
     "Add login system with personalized watch history & preferences"),
    ("📱", "Mobile App",
     "Build cross-platform mobile app using React Native or Flutter"),
    ("🎬", "Movie Posters",
     "Integrate TMDb API for movie posters, trailers & detailed info"),
]

for i, (icon, title, desc) in enumerate(enhancements):
    row = i // 2
    col = i % 2
    x = Inches(0.5 + col * 6.3)
    y = Inches(1.4 + row * 1.9)
    
    card = add_shape(slide14, x, y, Inches(5.8), 
                     Inches(1.6), BG_CARD, ACCENT_CYAN, Pt(1))
    add_text_box(slide14, x + Inches(0.2), y + Inches(0.15), 
                 Inches(0.5), Inches(0.5), icon, 26, WHITE)
    add_text_box(slide14, x + Inches(0.8), y + Inches(0.1), 
                 Inches(4.8), Inches(0.4), title, 16, ACCENT_GOLD, True)
    add_text_box(slide14, x + Inches(0.8), y + Inches(0.6), 
                 Inches(4.8), Inches(0.8), desc, 13, LIGHT_GRAY)


# =====================================================
# SLIDE 15: CONCLUSION
# =====================================================
slide15 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide15, BG_DARK)

add_shape(slide15, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)

add_text_box(slide15, Inches(0.5), Inches(0.3), 
             Inches(12), Inches(0.8),
             "📚 CONCLUSION & REFERENCES", 30, ACCENT_CYAN, True)

add_shape(slide15, Inches(0.5), Inches(1.05), 
          Inches(8), Inches(0.03), ACCENT_MAGENTA)

# Conclusion card
add_shape(slide15, Inches(0.5), Inches(1.4), 
          Inches(7.5), Inches(3.5), BG_CARD, ACCENT_GREEN, Pt(1.5))
add_text_box(slide15, Inches(0.8), Inches(1.5), 
             Inches(7), Inches(0.5),
             "📝 Conclusion", 22, ACCENT_GREEN, True)

conclusion = [
    "• Successfully built a complete Movie Recommendation System",
    "• Implemented content-based filtering using TF-IDF & cosine similarity",
    "• Created professional dark-themed GUI with Tkinter",
    "• Added 3 types of data visualizations for analytics",
    "• System handles edge cases gracefully",
    "• Demonstrates practical application of ML in entertainment",
]
add_bullet_slide_content(slide15, Inches(0.8), Inches(2.1), 
                          Inches(7), Inches(2.5),
                          conclusion, 14, LIGHT_GRAY)

# References card
add_shape(slide15, Inches(0.5), Inches(5.2), 
          Inches(7.5), Inches(1.8), BG_CARD, ACCENT_CYAN, Pt(1))
add_text_box(slide15, Inches(0.8), Inches(5.3), 
             Inches(7), Inches(0.4),
             "📖 References", 18, ACCENT_CYAN, True)
refs = [
    "• MovieLens Dataset - https://grouplens.org/datasets/movielens/",
    "• Scikit-Learn Documentation - https://scikit-learn.org/",
    "• Python Tkinter Documentation - https://docs.python.org/3/library/tkinter.html",
]
add_bullet_slide_content(slide15, Inches(0.8), Inches(5.8), 
                          Inches(7), Inches(1),
                          refs, 12, LIGHT_GRAY)

# Right side - Key metrics
add_shape(slide15, Inches(8.5), Inches(1.4), 
          Inches(4.3), Inches(5.6), BG_CARD, ACCENT_GOLD, Pt(1.5))
add_text_box(slide15, Inches(8.8), Inches(1.5), 
             Inches(3.8), Inches(0.5),
             "📊 Project Summary", 20, ACCENT_GOLD, True)

metrics = [
    ("Lines of Code", "~80+"),
    ("Libraries Used", "6"),
    ("CSV Files", "2"),
    ("GUI Buttons", "4"),
    ("Visualizations", "3"),
    ("Algorithm", "TF-IDF + Cosine"),
    ("Recommendations", "Top 10"),
    ("Language", "Python 3.x"),
]

for i, (label, value) in enumerate(metrics):
    y = Inches(2.2 + i * 0.58)
    add_text_box(slide15, Inches(8.8), y, 
                 Inches(2.5), Inches(0.4), f"▸ {label}:", 
                 13, LIGHT_GRAY)
    add_text_box(slide15, Inches(11.3), y, 
                 Inches(1.3), Inches(0.4), value, 
                 13, ACCENT_CYAN, True)


# =====================================================
# SLIDE 16: THANK YOU
# =====================================================
slide16 = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide16, BG_DARK)

add_shape(slide16, Inches(0), Inches(0), 
          Inches(13.333), Inches(0.06), ACCENT_CYAN)
add_shape(slide16, Inches(0), Inches(7.44), 
          Inches(13.333), Inches(0.06), ACCENT_MAGENTA)

# Center card
add_shape(slide16, Inches(2.5), Inches(1.5), 
          Inches(8.333), Inches(4.5), BG_CARD, ACCENT_CYAN, Pt(2))

add_text_box(slide16, Inches(2.5), Inches(1.8), 
             Inches(8.333), Inches(1),
             "🎬 🍿 ⭐", 50, ACCENT_GOLD, 
             alignment=PP_ALIGN.CENTER)

add_text_box(slide16, Inches(2.5), Inches(2.8), 
             Inches(8.333), Inches(1),
             "THANK YOU!", 48, ACCENT_CYAN, True, PP_ALIGN.CENTER)

add_text_box(slide16, Inches(2.5), Inches(3.8), 
             Inches(8.333), Inches(0.6),
             "Movie Recommendation System", 
             22, WHITE, False, PP_ALIGN.CENTER)

add_shape(slide16, Inches(5), Inches(4.4), 
          Inches(3.333), Inches(0.03), ACCENT_MAGENTA)

add_text_box(slide16, Inches(2.5), Inches(4.6), 
             Inches(8.333), Inches(0.5),
             "Questions & Discussion", 18, ACCENT_GOLD, 
             False, PP_ALIGN.CENTER)

add_text_box(slide16, Inches(2.5), Inches(5.2), 
             Inches(8.333), Inches(0.5),
             "[Your Name]  •  [Your Email]  •  [Your College]", 
             14, LIGHT_GRAY, False, PP_ALIGN.CENTER)

# =====================================================
# SAVE THE PPT
# =====================================================
output_path = 'Movie_Recommendation_System_PPT.pptx'
prs.save(output_path)
print(f"✅ Presentation saved as: {output_path}")
print(f"📊 Total slides: {len(prs.slides)}")
print("\n📸 NEXT STEPS:")
print("1. Run your movie recommendation app")
print("2. Take screenshots of each state")
print("3. Open the PPT in PowerPoint")
print("4. Replace placeholder boxes with your screenshots")
print("   (Right-click shape → Edit/Replace or Insert → Pictures)")