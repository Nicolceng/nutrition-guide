#!/usr/bin/env python3
"""
Programmatic SEO Nutrition & Recipe Site Generator
Generates 170+ pages for GitHub Pages deployment
"""

import os
import json
import re
from pathlib import Path

BASE_URL = "https://nicolceng.github.io/nutrition-guide"
SITE_NAME = "NutriGuide - Nutrition Facts, Healthy Recipes & Food Storage"

# ─── CSS ────────────────────────────────────────────────────────────────────

GLOBAL_CSS = """
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --primary: #0F3460;
  --nav: #16213E;
  --accent: #E94560;
  --accent2: #0F9B8E;
  --light: #f8f9fa;
  --text: #2d3748;
  --text-muted: #718096;
  --border: #e2e8f0;
  --card-shadow: 0 2px 12px rgba(0,0,0,0.08);
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, sans-serif;
  color: var(--text);
  line-height: 1.6;
  background: #fff;
}

a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }

/* ── Header ── */
header {
  background: var(--primary);
  color: white;
  padding: 0 1rem;
}
.header-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 0;
}
.logo { font-size: 1.5rem; font-weight: 700; color: white; letter-spacing: -0.5px; }
.logo span { color: var(--accent); }

/* ── Nav ── */
nav {
  background: var(--nav);
}
.nav-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  gap: 0;
  padding: 0 1rem;
  overflow-x: auto;
}
.nav-inner a {
  color: rgba(255,255,255,0.85);
  padding: 0.75rem 1.1rem;
  font-size: 0.9rem;
  font-weight: 500;
  white-space: nowrap;
  transition: color 0.2s, background 0.2s;
}
.nav-inner a:hover, .nav-inner a.active {
  color: white;
  background: rgba(255,255,255,0.1);
  text-decoration: none;
}

/* ── Breadcrumb ── */
.breadcrumb {
  background: var(--light);
  border-bottom: 1px solid var(--border);
  padding: 0.5rem 1rem;
  font-size: 0.85rem;
  color: var(--text-muted);
}
.breadcrumb a { color: var(--text-muted); }
.breadcrumb a:hover { color: var(--accent); }

/* ── Main Content ── */
main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

/* ── Hero ── */
.hero {
  background: linear-gradient(135deg, var(--primary) 0%, #1a4a8a 50%, var(--accent) 100%);
  color: white;
  padding: 4rem 1rem;
  text-align: center;
}
.hero h1 { font-size: clamp(1.8rem, 5vw, 3rem); font-weight: 800; margin-bottom: 1rem; }
.hero p { font-size: 1.15rem; opacity: 0.9; max-width: 600px; margin: 0 auto 2rem; }
.hero-btns { display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }
.btn {
  padding: 0.85rem 1.8rem;
  border-radius: 50px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  border: none;
  transition: transform 0.2s, box-shadow 0.2s;
  display: inline-block;
}
.btn:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,0.2); text-decoration: none; }
.btn-primary { background: var(--accent); color: white; }
.btn-outline { background: transparent; color: white; border: 2px solid white; }

/* ── Section ── */
.section { margin: 3rem 0; }
.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1.5rem;
}
.section-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--primary);
  position: relative;
  padding-bottom: 0.5rem;
}
.section-title::after {
  content: '';
  position: absolute;
  left: 0; bottom: 0;
  width: 40px; height: 3px;
  background: var(--accent);
  border-radius: 2px;
}
.view-all { color: var(--accent); font-size: 0.9rem; font-weight: 600; }

/* ── Cards ── */
.cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
  gap: 1.5rem;
}
.card {
  background: white;
  border: 1px solid var(--border);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: var(--card-shadow);
  transition: transform 0.2s, box-shadow 0.2s;
}
.card:hover { transform: translateY(-4px); box-shadow: 0 8px 24px rgba(0,0,0,0.12); }
.card-img {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  height: 140px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 3.5rem;
}
.card-body { padding: 1.2rem; }
.card-category {
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: var(--accent);
  margin-bottom: 0.4rem;
}
.card h3 { font-size: 1rem; font-weight: 600; margin-bottom: 0.5rem; color: var(--primary); }
.card p { font-size: 0.88rem; color: var(--text-muted); line-height: 1.5; }
.card-meta {
  display: flex;
  gap: 1rem;
  margin-top: 0.8rem;
  font-size: 0.8rem;
  color: var(--text-muted);
}
.card-link { display: block; color: inherit; }
.card-link:hover { text-decoration: none; }

/* ── Ad Units ── */
.ad-unit {
  background: var(--light);
  border: 1px dashed var(--border);
  border-radius: 8px;
  padding: 1.5rem;
  text-align: center;
  color: var(--text-muted);
  font-size: 0.85rem;
  margin: 2rem 0;
  min-height: 90px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.ad-unit::before { content: "📢 Advertisement"; display: block; }

/* ── Article ── */
article .article-header { margin-bottom: 2rem; }
article h1 { font-size: clamp(1.5rem, 4vw, 2.2rem); color: var(--primary); margin-bottom: 0.75rem; }
.article-meta { color: var(--text-muted); font-size: 0.9rem; margin-bottom: 1rem; }
.article-intro { font-size: 1.05rem; color: #4a5568; border-left: 4px solid var(--accent); padding-left: 1rem; }

article h2 { font-size: 1.35rem; color: var(--primary); margin: 2rem 0 1rem; }
article h3 { font-size: 1.1rem; color: var(--nav); margin: 1.5rem 0 0.75rem; }
article p { margin-bottom: 1rem; }
article ul, article ol { margin: 0.5rem 0 1rem 1.5rem; }
article li { margin-bottom: 0.4rem; }

/* ── Nutrition Table ── */
.nutrition-table {
  width: 100%;
  border-collapse: collapse;
  margin: 1.5rem 0;
  font-size: 0.95rem;
}
.nutrition-table th {
  background: var(--primary);
  color: white;
  padding: 0.7rem 1rem;
  text-align: left;
}
.nutrition-table td { padding: 0.6rem 1rem; border-bottom: 1px solid var(--border); }
.nutrition-table tr:nth-child(even) { background: var(--light); }
.nutrition-table tr:hover { background: #e6f0ff; }
.nut-high { color: #276749; font-weight: 600; }
.nut-medium { color: #744210; font-weight: 600; }
.nut-low { color: var(--text-muted); }

/* ── Recipe ── */
.recipe-info-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  background: var(--light);
  border-radius: 10px;
  padding: 1.2rem;
  margin: 1.5rem 0;
}
.recipe-info-item { text-align: center; flex: 1; min-width: 80px; }
.recipe-info-icon { font-size: 1.5rem; display: block; margin-bottom: 0.2rem; }
.recipe-info-label { font-size: 0.7rem; text-transform: uppercase; color: var(--text-muted); }
.recipe-info-value { font-weight: 700; color: var(--primary); font-size: 0.95rem; }

.ingredient-list { list-style: none; padding: 0; }
.ingredient-list li {
  padding: 0.5rem 0;
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.95rem;
}
.ingredient-list li::before { content: "✓"; color: var(--accent2); font-weight: 700; }

.steps-list { list-style: none; padding: 0; counter-reset: steps; }
.steps-list li {
  counter-increment: steps;
  padding: 1rem;
  margin-bottom: 0.75rem;
  background: var(--light);
  border-radius: 8px;
  display: flex;
  gap: 1rem;
  align-items: flex-start;
  font-size: 0.95rem;
}
.steps-list li::before {
  content: counter(steps);
  background: var(--accent);
  color: white;
  width: 28px; height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.85rem;
  flex-shrink: 0;
}

/* ── Storage ── */
.storage-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 1rem;
  margin: 1.5rem 0;
}
.storage-card {
  background: white;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 1rem;
  text-align: center;
}
.storage-icon { font-size: 2rem; margin-bottom: 0.5rem; }
.storage-method { font-size: 0.75rem; text-transform: uppercase; color: var(--text-muted); font-weight: 600; }
.storage-days { font-size: 1.2rem; font-weight: 700; color: var(--primary); }
.storage-days.safe { color: #276749; }
.storage-days.moderate { color: #744210; }
.storage-days.short { color: #c53030; }

/* ── Tools / Calculator ── */
.calculator {
  background: var(--light);
  border-radius: 12px;
  padding: 2rem;
  max-width: 600px;
  margin: 0 auto;
}
.calculator h2 { text-align: center; color: var(--primary); margin-bottom: 1.5rem; }
.form-group { margin-bottom: 1.2rem; }
.form-group label { display: block; font-weight: 600; margin-bottom: 0.4rem; font-size: 0.9rem; }
.form-group input, .form-group select {
  width: 100%;
  padding: 0.7rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 1rem;
  background: white;
}
.result-box {
  background: var(--primary);
  color: white;
  border-radius: 10px;
  padding: 1.5rem;
  text-align: center;
  margin-top: 1.5rem;
  display: none;
}
.result-box.show { display: block; }
.result-main { font-size: 2.5rem; font-weight: 800; }
.result-label { opacity: 0.8; font-size: 0.9rem; }
.macro-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-top: 1rem; }
.macro-item { background: rgba(255,255,255,0.1); border-radius: 8px; padding: 0.75rem; }
.macro-val { font-size: 1.3rem; font-weight: 700; }
.macro-name { font-size: 0.75rem; opacity: 0.8; }

/* ── Sidebar ── */
.content-with-sidebar {
  display: grid;
  grid-template-columns: 1fr 300px;
  gap: 2rem;
  align-items: start;
}
.sidebar { position: sticky; top: 1rem; }
.sidebar-widget {
  background: var(--light);
  border-radius: 10px;
  padding: 1.2rem;
  margin-bottom: 1.5rem;
}
.sidebar-widget h3 { font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.5px; color: var(--primary); margin-bottom: 1rem; }
.sidebar-widget ul { list-style: none; padding: 0; }
.sidebar-widget ul li { padding: 0.4rem 0; border-bottom: 1px solid var(--border); font-size: 0.9rem; }
.sidebar-widget ul li:last-child { border-bottom: none; }

/* ── Tags ── */
.tags { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 1rem 0; }
.tag {
  background: var(--light);
  border: 1px solid var(--border);
  border-radius: 50px;
  padding: 0.25rem 0.75rem;
  font-size: 0.8rem;
  color: var(--text-muted);
}
.tag:hover { background: var(--accent); color: white; border-color: var(--accent); text-decoration: none; }

/* ── Footer ── */
footer {
  background: var(--nav);
  color: rgba(255,255,255,0.7);
  padding: 3rem 1rem 1rem;
  margin-top: 4rem;
}
.footer-grid {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
  margin-bottom: 2rem;
}
.footer-col h4 { color: white; font-size: 0.95rem; margin-bottom: 1rem; }
.footer-col ul { list-style: none; padding: 0; }
.footer-col ul li { margin-bottom: 0.4rem; font-size: 0.85rem; }
.footer-col a { color: rgba(255,255,255,0.65); }
.footer-col a:hover { color: white; }
.footer-bottom {
  max-width: 1200px;
  margin: 0 auto;
  padding-top: 1.5rem;
  border-top: 1px solid rgba(255,255,255,0.1);
  text-align: center;
  font-size: 0.8rem;
}
.footer-disclaimer { font-size: 0.75rem; opacity: 0.6; margin-top: 0.5rem; }

/* ── Responsive ── */
@media (max-width: 768px) {
  .content-with-sidebar { grid-template-columns: 1fr; }
  .sidebar { position: static; }
  .macro-grid { grid-template-columns: repeat(3, 1fr); }
}
@media (max-width: 480px) {
  .hero { padding: 2.5rem 1rem; }
  .cards-grid { grid-template-columns: 1fr; }
  .storage-grid { grid-template-columns: repeat(2, 1fr); }
}
"""

# ─── Helpers ────────────────────────────────────────────────────────────────

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    return text.strip('-')

def nav_html(active=""):
    links = [
        ("Home", "/nutrition-guide/"),
        ("Recipes", "/nutrition-guide/recipes/"),
        ("Nutrition", "/nutrition-guide/nutrition/"),
        ("Storage", "/nutrition-guide/storage/"),
        ("Tools", "/nutrition-guide/tools/"),
    ]
    items = ""
    for label, url in links:
        cls = ' class="active"' if active == label else ""
        items += f'<a href="{url}"{cls}>{label}</a>\n'
    return f'<nav><div class="nav-inner">{items}</div></nav>'

def head_html(title, desc, canonical, schema_json=None):
    schema_block = ""
    if schema_json:
        schema_block = f'<script type="application/ld+json">{json.dumps(schema_json, indent=2)}</script>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="website">
<link rel="stylesheet" href="/nutrition-guide/assets/style.css">
<!-- Google AdSense -->
<!-- <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script> -->
{schema_block}
</head>
<body>
"""

def header_html():
    return """<header>
<div class="header-inner">
  <a href="/nutrition-guide/" class="logo">🥗 Nutri<span>Guide</span></a>
  <p style="color:rgba(255,255,255,0.7);font-size:0.85rem;">Your trusted nutrition resource</p>
</div>
</header>
"""

def footer_html():
    return """<footer>
<div class="footer-grid">
  <div class="footer-col">
    <h4>🥗 NutriGuide</h4>
    <p style="font-size:0.85rem;">Your trusted source for nutrition facts, healthy recipes, and food storage guides.</p>
  </div>
  <div class="footer-col">
    <h4>Recipes</h4>
    <ul>
      <li><a href="/nutrition-guide/recipes/">All Recipes</a></li>
      <li><a href="/nutrition-guide/recipes/chicken-breast-meal-prep.html">Meal Prep</a></li>
      <li><a href="/nutrition-guide/recipes/overnight-oats.html">Breakfast</a></li>
      <li><a href="/nutrition-guide/recipes/protein-smoothie.html">Smoothies</a></li>
    </ul>
  </div>
  <div class="footer-col">
    <h4>Nutrition</h4>
    <ul>
      <li><a href="/nutrition-guide/nutrition/">All Foods</a></li>
      <li><a href="/nutrition-guide/nutrition/chicken-breast.html">Chicken Breast</a></li>
      <li><a href="/nutrition-guide/nutrition/salmon.html">Salmon</a></li>
      <li><a href="/nutrition-guide/nutrition/eggs.html">Eggs</a></li>
    </ul>
  </div>
  <div class="footer-col">
    <h4>Tools</h4>
    <ul>
      <li><a href="/nutrition-guide/tools/">TDEE Calculator</a></li>
      <li><a href="/nutrition-guide/tools/">Macro Calculator</a></li>
      <li><a href="/nutrition-guide/storage/">Food Storage Guide</a></li>
    </ul>
  </div>
</div>
<div class="footer-bottom">
  <p>&copy; 2025 NutriGuide. All rights reserved.</p>
  <p class="footer-disclaimer">This site is for informational purposes only. Always consult a registered dietitian for personalized advice. We may earn commissions from affiliate links.</p>
</div>
</footer>
</body></html>"""

def ad_unit():
    return '<div class="ad-unit"></div>'

# ─── DATA ────────────────────────────────────────────────────────────────────

RECIPES = [
    {"name": "Chicken Breast Meal Prep", "emoji": "🍗", "time": 45, "servings": 4, "cals": 285, "protein": 52, "carbs": 8, "fat": 6,
     "desc": "Perfect high-protein meal prep chicken breast with herbs and spices. Great for weight loss and muscle building.",
     "ingredients": ["4 boneless chicken breasts (6 oz each)", "2 tbsp olive oil", "1 tsp garlic powder", "1 tsp paprika", "1 tsp Italian seasoning", "Salt and pepper to taste", "1 lemon, juiced"],
     "steps": ["Preheat oven to 400°F (200°C).", "Pat chicken dry and pound to even thickness.", "Mix olive oil with all spices. Rub all over chicken.", "Place in baking dish. Add lemon juice on top.", "Bake 22-25 minutes until internal temp reaches 165°F.", "Rest 5 minutes before slicing.", "Divide into meal prep containers with chosen sides."],
     "tags": ["meal prep", "high protein", "low carb", "gluten free"]},
    {"name": "Greek Yogurt Parfait", "emoji": "🫙", "time": 10, "servings": 1, "cals": 320, "protein": 22, "carbs": 42, "fat": 7,
     "desc": "Creamy Greek yogurt layered with fresh berries, granola, and honey for a protein-packed breakfast or snack.",
     "ingredients": ["1 cup Greek yogurt (plain, 2%)", "1/2 cup mixed berries", "1/4 cup granola", "1 tbsp honey", "1 tsp chia seeds"],
     "steps": ["Layer half the Greek yogurt in a glass or bowl.", "Add half the berries.", "Sprinkle half the granola.", "Repeat layers.", "Drizzle with honey and top with chia seeds.", "Serve immediately or refrigerate up to 4 hours."],
     "tags": ["breakfast", "high protein", "quick", "no cook"]},
    {"name": "Overnight Oats", "emoji": "🌙", "time": 5, "servings": 1, "cals": 380, "protein": 15, "carbs": 58, "fat": 9,
     "desc": "Prep these creamy overnight oats in 5 minutes the night before for a nutritious grab-and-go breakfast.",
     "ingredients": ["1/2 cup rolled oats", "1/2 cup milk (or almond milk)", "1/2 cup Greek yogurt", "1 tbsp chia seeds", "1 tbsp maple syrup", "1/2 tsp vanilla extract", "Toppings: banana slices, nut butter"],
     "steps": ["Combine oats, milk, yogurt, chia seeds, maple syrup, and vanilla in a jar.", "Stir well to combine.", "Seal jar and refrigerate overnight (at least 6 hours).", "In the morning, stir and add splash of milk if too thick.", "Top with banana and nut butter.", "Enjoy cold or microwave 60-90 seconds."],
     "tags": ["breakfast", "meal prep", "no cook", "vegetarian"]},
    {"name": "Tuna Avocado Salad", "emoji": "🥑", "time": 10, "servings": 2, "cals": 290, "protein": 28, "carbs": 12, "fat": 16,
     "desc": "Quick and nutritious tuna avocado salad with lemon and herbs — perfect for lunch or a light dinner.",
     "ingredients": ["2 cans (5 oz) tuna in water", "1 ripe avocado, diced", "1/2 red onion, finely diced", "1 celery stalk, diced", "2 tbsp lemon juice", "2 tbsp fresh parsley", "Salt and pepper to taste"],
     "steps": ["Drain tuna and flake into bowl.", "Dice avocado and add to bowl.", "Add red onion, celery, and parsley.", "Drizzle lemon juice over everything.", "Gently fold together — don't mash avocado.", "Season with salt and pepper.", "Serve on lettuce or with whole-grain crackers."],
     "tags": ["lunch", "high protein", "low carb", "quick", "gluten free"]},
    {"name": "Egg White Omelette", "emoji": "🍳", "time": 15, "servings": 1, "cals": 180, "protein": 26, "carbs": 8, "fat": 5,
     "desc": "Light and fluffy egg white omelette packed with vegetables — a low-calorie, high-protein breakfast classic.",
     "ingredients": ["6 egg whites", "1/2 cup baby spinach", "1/4 cup bell pepper, diced", "1/4 cup mushrooms, sliced", "2 tbsp feta cheese", "1 tsp olive oil", "Salt, pepper, herbs to taste"],
     "steps": ["Whisk egg whites with salt and pepper until frothy.", "Heat olive oil in non-stick pan over medium heat.", "Sauté vegetables 2-3 minutes until softened.", "Pour egg whites over vegetables.", "Cook until edges set, then gently fold.", "Sprinkle feta cheese on top.", "Serve immediately."],
     "tags": ["breakfast", "low calorie", "high protein", "gluten free", "low carb"]},
    {"name": "Turkey Meatballs", "emoji": "🫕", "time": 35, "servings": 4, "cals": 240, "protein": 28, "carbs": 10, "fat": 10,
     "desc": "Lean turkey meatballs seasoned with Italian herbs — great for meal prep, pasta, or as a protein-rich snack.",
     "ingredients": ["1 lb ground turkey (93% lean)", "1/3 cup breadcrumbs", "1 egg", "2 garlic cloves, minced", "1/4 cup parmesan cheese", "1 tsp Italian seasoning", "Salt and pepper", "Marinara sauce for serving"],
     "steps": ["Preheat oven to 400°F.", "Mix turkey, breadcrumbs, egg, garlic, parmesan, and seasoning.", "Roll into 1.5-inch balls (about 20).", "Place on lined baking sheet.", "Bake 18-22 minutes until cooked through.", "Serve with marinara sauce over pasta or zucchini noodles.", "Store in fridge up to 4 days."],
     "tags": ["meal prep", "high protein", "Italian"]},
    {"name": "Salmon with Quinoa", "emoji": "🐟", "time": 30, "servings": 2, "cals": 480, "protein": 42, "carbs": 38, "fat": 16,
     "desc": "Pan-seared salmon fillet served over fluffy quinoa with lemon butter — a complete, nutritious dinner.",
     "ingredients": ["2 salmon fillets (6 oz each)", "1 cup quinoa, rinsed", "2 cups vegetable broth", "2 tbsp butter", "2 garlic cloves", "1 lemon", "Fresh dill", "Salt and pepper"],
     "steps": ["Cook quinoa in broth per package directions.", "Season salmon with salt, pepper, and lemon zest.", "Heat butter in skillet over medium-high heat.", "Cook salmon 4 minutes per side until golden.", "Add garlic and lemon juice in last minute.", "Fluff quinoa and serve salmon on top.", "Garnish with fresh dill."],
     "tags": ["dinner", "omega-3", "gluten free", "high protein"]},
    {"name": "Black Bean Soup", "emoji": "🍲", "time": 40, "servings": 6, "cals": 210, "protein": 12, "carbs": 36, "fat": 3,
     "desc": "Hearty and filling black bean soup with cumin and lime — a plant-based protein powerhouse.",
     "ingredients": ["3 cans (15 oz) black beans, drained", "1 onion, diced", "4 garlic cloves", "1 bell pepper", "2 cups vegetable broth", "2 tsp cumin", "1 tsp smoked paprika", "1 lime, juiced", "Salt and pepper", "Cilantro to garnish"],
     "steps": ["Sauté onion and bell pepper 5 minutes.", "Add garlic, cumin, paprika — cook 1 minute.", "Add beans and broth. Bring to boil.", "Reduce heat and simmer 20 minutes.", "Use immersion blender to partially blend (leave some texture).", "Add lime juice and adjust seasoning.", "Serve with sour cream and cilantro."],
     "tags": ["soup", "plant-based", "high fiber", "meal prep", "budget friendly"]},
    {"name": "Lentil Curry", "emoji": "🍛", "time": 35, "servings": 4, "cals": 320, "protein": 18, "carbs": 52, "fat": 6,
     "desc": "Rich and warming red lentil curry with coconut milk — a nutritious vegan meal that's easy on the wallet.",
     "ingredients": ["2 cups red lentils, rinsed", "1 can coconut milk", "1 onion, diced", "3 garlic cloves", "1 tbsp ginger, grated", "2 tbsp curry powder", "1 tsp turmeric", "1 can diced tomatoes", "Salt to taste", "Fresh cilantro"],
     "steps": ["Sauté onion until golden, 5 minutes.", "Add garlic, ginger, curry powder, turmeric — cook 2 minutes.", "Add lentils, tomatoes, and 2 cups water.", "Bring to boil, then simmer 15 minutes.", "Add coconut milk, cook another 5 minutes.", "Adjust seasoning and consistency.", "Serve over basmati rice with fresh cilantro."],
     "tags": ["vegan", "gluten free", "high fiber", "budget friendly", "Indian"]},
    {"name": "Sweet Potato Buddha Bowl", "emoji": "🥣", "time": 40, "servings": 2, "cals": 450, "protein": 16, "carbs": 68, "fat": 14,
     "desc": "Colorful and nutritious Buddha bowl with roasted sweet potato, chickpeas, and tahini dressing.",
     "ingredients": ["2 medium sweet potatoes, cubed", "1 can chickpeas, drained", "2 cups baby spinach", "1/2 avocado", "1/4 cup tahini", "2 tbsp lemon juice", "1 tbsp olive oil", "Cumin, paprika, salt"],
     "steps": ["Preheat oven to 425°F.", "Toss sweet potato and chickpeas with olive oil and spices.", "Roast 25-30 minutes until golden.", "Whisk tahini with lemon juice, water, and salt for dressing.", "Build bowls: spinach base, sweet potato, chickpeas, avocado.", "Drizzle generously with tahini dressing.", "Serve immediately."],
     "tags": ["vegan", "gluten free", "meal prep", "colorful", "plant-based"]},
    {"name": "Protein Smoothie", "emoji": "🥤", "time": 5, "servings": 1, "cals": 360, "protein": 32, "carbs": 40, "fat": 8,
     "desc": "Thick and creamy protein smoothie with banana, peanut butter, and whey protein — perfect post-workout fuel.",
     "ingredients": ["1 scoop whey protein powder", "1 frozen banana", "2 tbsp peanut butter", "1 cup almond milk", "1/2 cup Greek yogurt", "1 tbsp honey", "Ice cubes"],
     "steps": ["Add all ingredients to blender.", "Blend on high 45-60 seconds until smooth.", "Add more milk if too thick.", "Pour into tall glass.", "Consume within 30 minutes for best results."],
     "tags": ["breakfast", "post-workout", "quick", "high protein"]},
    {"name": "Cottage Cheese Pancakes", "emoji": "🥞", "time": 20, "servings": 2, "cals": 280, "protein": 24, "carbs": 28, "fat": 8,
     "desc": "Fluffy and protein-rich cottage cheese pancakes that taste indulgent while keeping macros in check.",
     "ingredients": ["1 cup cottage cheese", "2 eggs", "1/2 cup oat flour", "1 tsp baking powder", "1 tsp vanilla extract", "1 tbsp honey", "Cooking spray", "Fresh berries to serve"],
     "steps": ["Blend cottage cheese, eggs, vanilla, and honey until smooth.", "Mix in oat flour and baking powder.", "Heat pan over medium heat, spray with cooking oil.", "Pour 1/4 cup batter per pancake.", "Cook 2-3 minutes until bubbles form, flip.", "Cook another 1-2 minutes until golden.", "Serve with berries and a drizzle of maple syrup."],
     "tags": ["breakfast", "high protein", "gluten free option"]},
    {"name": "Shrimp Stir Fry", "emoji": "🦐", "time": 20, "servings": 2, "cals": 310, "protein": 32, "carbs": 22, "fat": 10,
     "desc": "Quick and delicious shrimp stir fry with colorful vegetables in a savory garlic-ginger sauce.",
     "ingredients": ["1 lb large shrimp, peeled", "2 cups broccoli florets", "1 bell pepper, sliced", "2 garlic cloves", "1 tbsp ginger", "3 tbsp soy sauce", "1 tbsp sesame oil", "1 tbsp cornstarch", "Scallions to garnish"],
     "steps": ["Toss shrimp with cornstarch, salt, pepper.", "Heat wok on high heat, add sesame oil.", "Cook shrimp 1-2 min per side, remove.", "Stir-fry vegetables 3-4 minutes.", "Add garlic and ginger, cook 30 seconds.", "Return shrimp, add soy sauce.", "Toss to coat and serve over rice or cauliflower rice."],
     "tags": ["dinner", "quick", "high protein", "low calorie", "Asian"]},
    {"name": "Chicken Caesar Wrap", "emoji": "🌯", "time": 15, "servings": 1, "cals": 420, "protein": 38, "carbs": 35, "fat": 14,
     "desc": "Grilled chicken Caesar wrap with crunchy romaine, parmesan, and light Caesar dressing — perfect lunch on the go.",
     "ingredients": ["1 grilled chicken breast, sliced", "1 large whole wheat tortilla", "1 cup romaine lettuce, chopped", "2 tbsp Caesar dressing (light)", "2 tbsp parmesan, grated", "1/4 cup croutons", "Lemon wedge"],
     "steps": ["Warm tortilla 20 seconds in microwave.", "Toss romaine with Caesar dressing and parmesan.", "Layer salad in center of tortilla.", "Add sliced chicken and croutons.", "Squeeze lemon juice over top.", "Fold sides in, roll tightly.", "Cut in half diagonally and serve."],
     "tags": ["lunch", "quick", "high protein", "wrap"]},
    {"name": "Beef Stir Fry", "emoji": "🥩", "time": 25, "servings": 3, "cals": 390, "protein": 36, "carbs": 24, "fat": 16,
     "desc": "Tender beef stir fry with broccoli and snap peas in a savory ginger-soy sauce over brown rice.",
     "ingredients": ["1 lb sirloin steak, thinly sliced", "2 cups broccoli", "1 cup snap peas", "3 garlic cloves", "2 tbsp soy sauce", "1 tbsp oyster sauce", "1 tsp sesame oil", "1 tbsp cornstarch", "Brown rice to serve"],
     "steps": ["Marinate beef with soy sauce, cornstarch, 15 min.", "Heat wok on high heat until smoking.", "Cook beef in batches, 1-2 min per side. Remove.", "Stir-fry vegetables 3-4 minutes.", "Add garlic, oyster sauce, sesame oil.", "Return beef, toss everything together.", "Serve immediately over brown rice."],
     "tags": ["dinner", "high protein", "Asian", "quick"]},
    {"name": "Spinach Smoothie Bowl", "emoji": "💚", "time": 10, "servings": 1, "cals": 340, "protein": 14, "carbs": 52, "fat": 9,
     "desc": "Gorgeous green smoothie bowl packed with spinach, banana, and mango — topped with crunchy granola and seeds.",
     "ingredients": ["2 cups baby spinach", "1 frozen banana", "1 cup frozen mango", "1/2 cup almond milk", "Toppings: granola, chia seeds, coconut flakes, berries"],
     "steps": ["Blend spinach, banana, mango, and almond milk.", "Blend until thick and smooth (use minimal liquid).", "Pour into bowl.", "Top with granola, chia seeds, coconut flakes.", "Add fresh berries and banana slices.", "Serve immediately."],
     "tags": ["breakfast", "vegan", "colorful", "antioxidants"]},
    {"name": "Chickpea Salad", "emoji": "🥗", "time": 10, "servings": 3, "cals": 280, "protein": 12, "carbs": 38, "fat": 10,
     "desc": "Easy Mediterranean chickpea salad with cucumber, tomato, and herb vinaigrette — a nutritious plant-based lunch.",
     "ingredients": ["2 cans chickpeas, drained", "1 cucumber, diced", "1 cup cherry tomatoes, halved", "1/2 red onion, diced", "1/4 cup fresh parsley", "3 tbsp olive oil", "2 tbsp lemon juice", "1 tsp cumin", "Salt and pepper"],
     "steps": ["Drain and rinse chickpeas.", "Combine all vegetables and chickpeas in bowl.", "Whisk olive oil, lemon juice, cumin, salt.", "Pour dressing over salad.", "Toss well to coat.", "Refrigerate 30 min to marinate.", "Serve cold."],
     "tags": ["vegan", "high fiber", "meal prep", "Mediterranean", "no cook"]},
    {"name": "Zucchini Noodles", "emoji": "🍝", "time": 15, "servings": 2, "cals": 180, "protein": 8, "carbs": 18, "fat": 9,
     "desc": "Light and low-carb zucchini noodles with marinara and parmesan — all the pasta feels without the guilt.",
     "ingredients": ["3 medium zucchini", "1 cup marinara sauce", "2 garlic cloves", "1 tbsp olive oil", "2 tbsp parmesan", "Fresh basil", "Red pepper flakes"],
     "steps": ["Spiralize zucchini into noodles.", "Salt and let sit 10 min to remove moisture. Pat dry.", "Sauté garlic in olive oil 1 minute.", "Add marinara and heat through.", "Add zucchini noodles, toss gently 1-2 min.", "Don't overcook — they should stay al dente.", "Top with parmesan and fresh basil."],
     "tags": ["low carb", "keto option", "vegetarian", "quick", "Italian"]},
    {"name": "Cauliflower Rice", "emoji": "🥦", "time": 15, "servings": 3, "cals": 80, "protein": 5, "carbs": 12, "fat": 3,
     "desc": "Light and versatile cauliflower rice — a perfect low-carb side dish or base for bowls and stir-fries.",
     "ingredients": ["1 large head cauliflower", "2 garlic cloves", "1 tbsp olive oil", "2 tbsp soy sauce or coconut aminos", "2 eggs (optional)", "Scallions", "Salt and pepper"],
     "steps": ["Break cauliflower into florets, process in food processor until rice-like.", "Heat oil in large pan over high heat.", "Add cauliflower, spread in pan.", "Cook without stirring 3-4 min until slightly golden.", "Add garlic, soy sauce.", "Push to side, scramble eggs if using.", "Mix everything together. Serve hot."],
     "tags": ["low carb", "keto", "vegan option", "gluten free", "side dish"]},
    {"name": "Turkey Lettuce Wraps", "emoji": "🥬", "time": 20, "servings": 4, "cals": 230, "protein": 26, "carbs": 12, "fat": 9,
     "desc": "Fresh and crunchy turkey lettuce wraps with Asian-inspired flavors — light, satisfying, and packed with protein.",
     "ingredients": ["1 lb ground turkey", "1 head butter lettuce", "3 garlic cloves", "1 cup water chestnuts, diced", "1/4 cup hoisin sauce", "2 tbsp soy sauce", "1 tbsp sesame oil", "Carrots and scallions for garnish"],
     "steps": ["Brown turkey in skillet, breaking up.", "Add garlic, cook 1 minute.", "Add hoisin sauce, soy sauce, sesame oil.", "Stir in water chestnuts.", "Simmer 3-4 minutes until flavors meld.", "Separate lettuce into cups.", "Spoon turkey mixture into lettuce cups.", "Top with carrots and scallions."],
     "tags": ["low carb", "quick", "Asian", "gluten free option", "high protein"]},
    {"name": "Baked Cod", "emoji": "🐠", "time": 25, "servings": 2, "cals": 220, "protein": 38, "carbs": 6, "fat": 6,
     "desc": "Simple and flaky baked cod with lemon and herbs — one of the leanest, most nutritious fish you can eat.",
     "ingredients": ["2 cod fillets (6 oz each)", "2 tbsp olive oil", "3 garlic cloves, minced", "1 lemon, sliced", "1 tsp paprika", "1 tsp dried thyme", "Salt and pepper", "Fresh parsley"],
     "steps": ["Preheat oven to 400°F.", "Place cod in baking dish.", "Mix olive oil, garlic, paprika, thyme.", "Brush mixture over fish.", "Top with lemon slices.", "Bake 15-18 minutes until fish flakes.", "Garnish with fresh parsley.", "Serve with vegetables or salad."],
     "tags": ["dinner", "low calorie", "high protein", "gluten free", "Mediterranean"]},
    {"name": "Tofu Scramble", "emoji": "🫘", "time": 15, "servings": 2, "cals": 220, "protein": 18, "carbs": 14, "fat": 12,
     "desc": "Savory tofu scramble with vegetables and turmeric — a delicious vegan alternative to scrambled eggs.",
     "ingredients": ["1 block firm tofu, drained", "1 cup baby spinach", "1/2 bell pepper, diced", "1/4 onion, diced", "1 tsp turmeric", "1 tsp nutritional yeast", "1/2 tsp garlic powder", "1 tbsp olive oil", "Salt and pepper"],
     "steps": ["Press tofu 10 minutes, then crumble.", "Sauté onion and pepper 3 minutes.", "Add crumbled tofu, spread in pan.", "Sprinkle turmeric, garlic powder, nutritional yeast.", "Cook 5-7 minutes, stirring occasionally.", "Add spinach, cook until wilted.", "Season and serve with toast or tortilla."],
     "tags": ["vegan", "breakfast", "gluten free", "high protein", "plant-based"]},
    {"name": "Mushroom Risotto", "emoji": "🍄", "time": 45, "servings": 4, "cals": 380, "protein": 12, "carbs": 62, "fat": 10,
     "desc": "Creamy and comforting mushroom risotto made with arborio rice, white wine, and fresh parmesan.",
     "ingredients": ["1.5 cups arborio rice", "500g mixed mushrooms, sliced", "1 onion, diced", "3 garlic cloves", "1/2 cup white wine", "5 cups warm broth", "1/3 cup parmesan", "2 tbsp butter", "Fresh thyme"],
     "steps": ["Sauté mushrooms until golden, set aside.", "In same pan, cook onion until soft.", "Add garlic and rice, toast 2 minutes.", "Add wine, stir until absorbed.", "Add warm broth one ladle at a time, stirring constantly.", "Continue 25-30 minutes until creamy.", "Stir in butter, parmesan, mushrooms.", "Season and serve immediately."],
     "tags": ["vegetarian", "Italian", "comfort food", "dinner"]},
    {"name": "Chicken Tikka", "emoji": "🍢", "time": 40, "servings": 4, "cals": 310, "protein": 38, "carbs": 10, "fat": 13,
     "desc": "Tender marinated chicken tikka with yogurt and spices — perfect grilled or baked for a flavorful Indian-inspired meal.",
     "ingredients": ["1.5 lb chicken breast, cubed", "1 cup Greek yogurt", "2 tbsp tikka masala paste", "1 tsp garam masala", "1 tsp cumin", "1 tsp turmeric", "3 garlic cloves, minced", "1 tbsp ginger", "Lemon juice", "Fresh cilantro"],
     "steps": ["Mix yogurt with all spices and garlic-ginger.", "Marinate chicken at least 2 hours (overnight best).", "Thread onto skewers.", "Grill or broil 8-10 minutes, turning once.", "Internal temp should reach 165°F.", "Rest 5 minutes.", "Serve with naan, rice, or salad and cilantro chutney."],
     "tags": ["Indian", "high protein", "gluten free", "grilling", "meal prep"]},
    {"name": "Greek Salad", "emoji": "🫒", "time": 10, "servings": 4, "cals": 180, "protein": 6, "carbs": 14, "fat": 13,
     "desc": "Classic authentic Greek salad with tomatoes, cucumber, olives, and creamy feta — no lettuce needed!",
     "ingredients": ["3 large tomatoes, chunked", "1 English cucumber, chunked", "1 red onion, sliced", "1 cup kalamata olives", "200g feta cheese, crumbled", "3 tbsp olive oil", "1 tbsp red wine vinegar", "1 tsp dried oregano", "Salt and pepper"],
     "steps": ["Combine tomatoes, cucumber, onion in bowl.", "Add kalamata olives.", "Drizzle olive oil and vinegar over top.", "Sprinkle dried oregano.", "Top with feta cheese.", "Toss gently just before serving.", "Pairs perfectly with grilled proteins."],
     "tags": ["salad", "vegetarian", "Mediterranean", "gluten free", "quick", "no cook"]},
    {"name": "Avocado Toast", "emoji": "🍞", "time": 10, "servings": 1, "cals": 290, "protein": 9, "carbs": 28, "fat": 18,
     "desc": "Elevated avocado toast with everything bagel seasoning, red pepper flakes, and a squeeze of lemon.",
     "ingredients": ["2 slices whole grain bread", "1 ripe avocado", "1/2 lemon, juiced", "Everything bagel seasoning", "Red pepper flakes", "Optional: poached egg on top"],
     "steps": ["Toast bread to desired crispness.", "Mash avocado with lemon juice, salt, pepper.", "Spread evenly on toast.", "Sprinkle everything bagel seasoning.", "Add red pepper flakes to taste.", "Optional: top with poached egg.", "Serve immediately."],
     "tags": ["breakfast", "vegetarian", "vegan option", "quick", "Instagram-worthy"]},
    {"name": "Banana Protein Muffins", "emoji": "🍌", "time": 30, "servings": 12, "cals": 145, "protein": 8, "carbs": 22, "fat": 4,
     "desc": "Moist and delicious banana protein muffins — a healthier baked treat that supports your fitness goals.",
     "ingredients": ["3 ripe bananas", "2 eggs", "1 cup oat flour", "1 scoop protein powder", "1/4 cup Greek yogurt", "2 tbsp honey", "1 tsp baking powder", "1 tsp vanilla", "1/2 tsp cinnamon"],
     "steps": ["Preheat oven to 350°F. Line muffin tin.", "Mash bananas until smooth.", "Mix in eggs, yogurt, honey, vanilla.", "Add dry ingredients: oat flour, protein powder, baking powder, cinnamon.", "Stir until just combined.", "Fill muffin cups 3/4 full.", "Bake 18-20 minutes until toothpick clean.", "Cool 10 minutes before removing."],
     "tags": ["baking", "meal prep", "high protein", "snack", "gluten free option"]},
    {"name": "Tuna Pasta Salad", "emoji": "🍝", "time": 20, "servings": 4, "cals": 340, "protein": 24, "carbs": 42, "fat": 8,
     "desc": "Classic tuna pasta salad with celery, pickles, and light mayo — a budget-friendly high-protein meal prep staple.",
     "ingredients": ["2 cups pasta, cooked and cooled", "2 cans tuna, drained", "1/2 cup light mayo", "2 celery stalks, diced", "1/4 cup dill pickles, diced", "1/4 red onion", "1 tbsp Dijon mustard", "Salt, pepper, dill"],
     "steps": ["Cook pasta al dente, drain, rinse with cold water.", "Mix mayo, mustard, and seasonings.", "Combine pasta, tuna, celery, pickles, onion.", "Add dressing and toss to coat.", "Taste and adjust seasoning.", "Refrigerate at least 30 minutes.", "Serve cold. Keeps 4 days in fridge."],
     "tags": ["meal prep", "budget friendly", "lunch", "high protein"]},
    {"name": "Vegetable Curry", "emoji": "🥕", "time": 35, "servings": 4, "cals": 290, "protein": 10, "carbs": 48, "fat": 8,
     "desc": "Rich and aromatic vegetable curry with chickpeas and coconut milk — a satisfying vegan weeknight dinner.",
     "ingredients": ["1 can chickpeas", "2 cups mixed vegetables (peas, carrots, potatoes)", "1 onion", "3 garlic cloves", "1 can diced tomatoes", "1 can coconut milk", "2 tbsp curry powder", "1 tsp garam masala", "Fresh ginger"],
     "steps": ["Sauté onion until golden.", "Add garlic, ginger, curry powder, garam masala.", "Add tomatoes and cook 5 minutes.", "Add vegetables and chickpeas.", "Pour in coconut milk.", "Simmer 20-25 minutes until vegetables tender.", "Serve over basmati rice with naan."],
     "tags": ["vegan", "gluten free", "budget friendly", "Indian", "meal prep"]},
    {"name": "Chicken Fajitas", "emoji": "🌮", "time": 25, "servings": 4, "cals": 360, "protein": 34, "carbs": 32, "fat": 11,
     "desc": "Sizzling chicken fajitas with colorful bell peppers and onions, served with warm tortillas and all the fixings.",
     "ingredients": ["1.5 lb chicken breast, strips", "3 bell peppers (mixed), sliced", "1 large onion, sliced", "3 tbsp olive oil", "1 tsp cumin", "1 tsp chili powder", "1 tsp garlic powder", "Lime juice", "Whole wheat tortillas"],
     "steps": ["Marinate chicken with spices and lime juice 30 min.", "Heat cast iron skillet on high.", "Cook chicken strips 5-6 minutes. Remove.", "Add peppers and onion, cook 5 minutes.", "Return chicken, squeeze lime over everything.", "Serve sizzling with warm tortillas.", "Top with guacamole, salsa, cilantro."],
     "tags": ["Mexican", "high protein", "quick", "family friendly"]},
    {"name": "Salmon Patties", "emoji": "🐟", "time": 25, "servings": 4, "cals": 260, "protein": 28, "carbs": 14, "fat": 10,
     "desc": "Crispy salmon patties made with canned salmon, herbs, and a touch of lemon — budget-friendly omega-3 goodness.",
     "ingredients": ["2 cans (14 oz) salmon, drained", "1/3 cup breadcrumbs", "1 egg", "2 tbsp mayo", "1 tbsp Dijon mustard", "Dill, parsley", "1/2 lemon, zested and juiced", "Salt and pepper", "Olive oil for frying"],
     "steps": ["Mix salmon, breadcrumbs, egg, mayo, mustard.", "Add herbs, lemon, salt and pepper.", "Form 8 patties.", "Refrigerate 15 min to firm up.", "Heat oil in skillet over medium heat.", "Cook patties 4 minutes per side.", "Serve with tartar sauce and lemon wedge."],
     "tags": ["budget friendly", "omega-3", "high protein", "lunch", "dinner"]},
    {"name": "Quinoa Stuffed Peppers", "emoji": "🫑", "time": 45, "servings": 4, "cals": 320, "protein": 16, "carbs": 45, "fat": 9,
     "desc": "Colorful bell peppers stuffed with quinoa, black beans, and cheese — a complete vegetarian meal.",
     "ingredients": ["4 large bell peppers", "1 cup quinoa, cooked", "1 can black beans", "1 cup corn", "1 cup salsa", "1/2 cup cheddar cheese", "1 tsp cumin", "Cilantro and lime"],
     "steps": ["Preheat oven to 375°F.", "Halve peppers, remove seeds. Brush with oil.", "Mix quinoa, beans, corn, salsa, cumin.", "Fill pepper halves generously.", "Top with shredded cheese.", "Bake 30 minutes until peppers tender.", "Garnish with cilantro and lime wedge."],
     "tags": ["vegetarian", "gluten free", "meal prep", "colorful", "Mexican"]},
    {"name": "Egg Muffins", "emoji": "🥚", "time": 30, "servings": 12, "cals": 85, "protein": 8, "carbs": 2, "fat": 5,
     "desc": "Easy make-ahead egg muffins packed with vegetables and cheese — the ultimate low-carb meal prep breakfast.",
     "ingredients": ["8 eggs", "1/4 cup milk", "1/2 cup bell pepper, diced", "1/2 cup spinach, chopped", "1/4 cup onion, diced", "1/2 cup cheddar cheese", "Salt, pepper, Italian seasoning"],
     "steps": ["Preheat oven to 350°F. Grease muffin tin.", "Whisk eggs with milk and seasonings.", "Distribute vegetables among muffin cups.", "Pour egg mixture over vegetables.", "Top with shredded cheese.", "Bake 20-25 minutes until set.", "Cool and refrigerate up to 5 days."],
     "tags": ["meal prep", "breakfast", "keto", "low carb", "gluten free"]},
    {"name": "Protein Overnight Oats", "emoji": "💪", "time": 5, "servings": 1, "cals": 420, "protein": 28, "carbs": 52, "fat": 10,
     "desc": "High-protein overnight oats with protein powder and Greek yogurt — the ultimate muscle-building breakfast.",
     "ingredients": ["1/2 cup rolled oats", "1 scoop protein powder", "1/2 cup Greek yogurt", "1/2 cup almond milk", "1 tbsp chia seeds", "1/2 banana, sliced", "1 tbsp almond butter", "Cinnamon"],
     "steps": ["Mix oats, protein powder, yogurt, milk, chia.", "Stir well to combine protein powder.", "Add cinnamon.", "Seal jar and refrigerate overnight.", "Morning: stir well, add milk if too thick.", "Top with banana and almond butter.", "Consume within 2 days."],
     "tags": ["breakfast", "high protein", "meal prep", "no cook", "post-workout"]},
    {"name": "Turkey Chili", "emoji": "🌶️", "time": 45, "servings": 6, "cals": 280, "protein": 28, "carbs": 28, "fat": 8,
     "desc": "Hearty lean turkey chili with kidney beans and fire-roasted tomatoes — a crowd-pleasing high-protein meal.",
     "ingredients": ["1.5 lb ground turkey", "2 cans kidney beans", "1 can fire-roasted tomatoes", "1 onion", "3 garlic cloves", "2 tbsp chili powder", "1 tsp cumin", "1 tsp smoked paprika", "Beef or chicken broth", "Toppings: sour cream, cheese, scallions"],
     "steps": ["Brown turkey in large pot. Remove excess fat.", "Add onion and garlic, cook 5 minutes.", "Add chili powder, cumin, paprika.", "Add tomatoes, beans, and broth.", "Bring to boil, reduce and simmer 30 minutes.", "Adjust seasoning.", "Serve with toppings and cornbread."],
     "tags": ["meal prep", "high protein", "budget friendly", "freezer friendly"]},
    {"name": "Baked Sweet Potato", "emoji": "🍠", "time": 50, "servings": 2, "cals": 210, "protein": 5, "carbs": 48, "fat": 0,
     "desc": "Perfect baked sweet potato — a nutrient-dense side dish or meal base loaded with vitamins and fiber.",
     "ingredients": ["2 large sweet potatoes", "1 tbsp olive oil", "Salt and pepper", "Toppings: Greek yogurt, cinnamon, pecans OR black beans, salsa, cheese"],
     "steps": ["Preheat oven to 425°F.", "Scrub sweet potatoes and pat dry.", "Pierce all over with fork.", "Rub with olive oil and salt.", "Bake directly on rack 45-50 minutes.", "Skin should be crispy, inside very tender.", "Split and load with toppings of choice."],
     "tags": ["vegan", "gluten free", "side dish", "budget friendly", "nutrient dense"]},
    {"name": "Chicken Vegetable Soup", "emoji": "🍜", "time": 50, "servings": 6, "cals": 230, "protein": 28, "carbs": 18, "fat": 5,
     "desc": "Nourishing homemade chicken vegetable soup with carrots, celery, and fresh herbs — comfort food at its best.",
     "ingredients": ["1.5 lb chicken breast", "4 cups chicken broth", "2 carrots, diced", "3 celery stalks", "1 onion", "3 garlic cloves", "1 cup frozen peas", "1 tsp thyme", "1 bay leaf", "Fresh parsley"],
     "steps": ["Bring broth to boil with whole chicken breasts.", "Add onion, garlic, thyme, bay leaf.", "Simmer 20 minutes until chicken cooked.", "Remove chicken and shred.", "Add carrots and celery, simmer 10 min.", "Return chicken and add peas.", "Adjust seasoning, add fresh parsley.", "Remove bay leaf before serving."],
     "tags": ["soup", "meal prep", "comfort food", "gluten free", "high protein"]},
    {"name": "Hummus Veggie Wrap", "emoji": "🫙", "time": 10, "servings": 1, "cals": 310, "protein": 12, "carbs": 48, "fat": 10,
     "desc": "Quick and satisfying hummus veggie wrap loaded with fresh vegetables — a nutritious vegan lunch in minutes.",
     "ingredients": ["1 large whole wheat tortilla", "4 tbsp hummus", "1/2 avocado, sliced", "1/2 cup spinach", "1/4 cup cucumber, sliced", "1/4 cup roasted red peppers", "1/4 cup shredded carrots", "Lemon juice"],
     "steps": ["Spread hummus generously on tortilla.", "Layer spinach leaves.", "Add cucumber, peppers, carrots, avocado.", "Squeeze lemon juice over vegetables.", "Roll tightly, tucking in sides.", "Cut diagonally.", "Serve immediately or wrap for later."],
     "tags": ["vegan", "quick", "lunch", "no cook", "plant-based"]},
    {"name": "Ahi Tuna Bowl", "emoji": "🐟", "time": 20, "servings": 2, "cals": 450, "protein": 38, "carbs": 48, "fat": 12,
     "desc": "Restaurant-quality ahi tuna poke bowl with sushi rice, edamame, and creamy sriracha mayo.",
     "ingredients": ["12 oz sushi-grade ahi tuna", "2 cups sushi rice, cooked", "1 cup edamame, shelled", "1 avocado", "1 cucumber", "4 tbsp soy sauce", "1 tbsp sesame oil", "1 tsp sriracha", "2 tbsp mayo", "Sesame seeds, nori strips"],
     "steps": ["Dice tuna into 3/4-inch cubes.", "Marinate in soy sauce and sesame oil 10 min.", "Mix mayo and sriracha for spicy mayo.", "Divide rice into bowls.", "Arrange tuna, edamame, avocado, cucumber.", "Drizzle spicy mayo on top.", "Garnish with sesame seeds and nori strips."],
     "tags": ["Japanese", "high protein", "omega-3", "poke bowl", "restaurant quality"]},
    {"name": "Cottage Cheese Bowl", "emoji": "🥛", "time": 5, "servings": 1, "cals": 250, "protein": 24, "carbs": 20, "fat": 7,
     "desc": "Simple and satisfying cottage cheese bowl with fresh fruit and honey — a high-protein snack or breakfast.",
     "ingredients": ["1 cup cottage cheese (2%)", "1/2 cup mixed berries", "1 tbsp honey or agave", "1 tbsp walnuts, chopped", "Mint leaves optional"],
     "steps": ["Spoon cottage cheese into bowl.", "Arrange berries on top.", "Drizzle honey.", "Sprinkle chopped walnuts.", "Garnish with mint if desired.", "Serve immediately."],
     "tags": ["breakfast", "snack", "high protein", "quick", "no cook"]},
    {"name": "Protein Banana Bread", "emoji": "🍌", "time": 60, "servings": 10, "cals": 185, "protein": 11, "carbs": 24, "fat": 5,
     "desc": "Moist protein-packed banana bread with no refined sugar — a guilt-free baked treat you'll make on repeat.",
     "ingredients": ["4 ripe bananas", "2 eggs", "1 cup oat flour", "2 scoops protein powder", "1/3 cup Greek yogurt", "2 tbsp honey", "1 tsp baking soda", "1 tsp vanilla", "1/2 tsp cinnamon", "Pinch of salt"],
     "steps": ["Preheat oven to 350°F. Grease loaf pan.", "Mash bananas thoroughly.", "Whisk in eggs, yogurt, honey, vanilla.", "Add oat flour, protein powder, baking soda, cinnamon, salt.", "Mix until just combined.", "Pour into pan.", "Bake 50-55 minutes until toothpick clean.", "Cool 15 minutes before slicing."],
     "tags": ["baking", "high protein", "meal prep", "no refined sugar", "gluten free option"]},
    {"name": "Air Fryer Chicken", "emoji": "🍗", "time": 25, "servings": 4, "cals": 240, "protein": 42, "carbs": 4, "fat": 6,
     "desc": "Perfectly crispy air fryer chicken breast — juicy inside, golden outside, ready in under 25 minutes.",
     "ingredients": ["4 chicken breasts (6 oz each)", "1 tbsp olive oil", "1 tsp garlic powder", "1 tsp onion powder", "1 tsp smoked paprika", "1/2 tsp Italian seasoning", "Salt and pepper"],
     "steps": ["Pound chicken to even 3/4-inch thickness.", "Coat with olive oil.", "Mix all spices and rub all over chicken.", "Preheat air fryer to 375°F.", "Cook 10 minutes, flip, cook 5-7 more minutes.", "Internal temp must reach 165°F.", "Rest 5 minutes before slicing."],
     "tags": ["air fryer", "high protein", "quick", "meal prep", "low carb"]},
    {"name": "Greek Chicken Bowls", "emoji": "🫙", "time": 35, "servings": 4, "cals": 420, "protein": 38, "carbs": 40, "fat": 12,
     "desc": "Satisfying Greek chicken bowls with rice, tzatziki, and fresh vegetables — meal prep perfection.",
     "ingredients": ["1.5 lb chicken thighs", "2 cups rice, cooked", "1 cup tzatziki", "1 cup cherry tomatoes", "1 cucumber", "1/2 red onion", "1/2 cup kalamata olives", "Feta cheese", "Lemon juice", "Greek seasoning"],
     "steps": ["Season chicken with Greek seasoning.", "Grill or pan-fry 5-7 min per side.", "Let rest and slice.", "Divide rice among meal prep containers.", "Add sliced chicken.", "Top with vegetables, olives, feta.", "Add tzatziki on side.", "Refrigerate up to 4 days."],
     "tags": ["meal prep", "Greek", "high protein", "meal prep"]},
    {"name": "Lemon Herb Salmon", "emoji": "🐟", "time": 25, "servings": 4, "cals": 320, "protein": 36, "carbs": 3, "fat": 18,
     "desc": "Perfectly cooked lemon herb salmon with a simple garlic butter sauce — an elegant dinner in minutes.",
     "ingredients": ["4 salmon fillets", "3 tbsp butter", "4 garlic cloves", "1 lemon, juice and zest", "2 tbsp fresh dill", "1 tbsp fresh parsley", "Salt and pepper"],
     "steps": ["Season salmon with salt and pepper.", "Melt butter in oven-safe skillet.", "Sear salmon skin-side up 3 minutes.", "Flip, add garlic to pan.", "Add lemon juice and zest.", "Baste salmon with butter repeatedly.", "Finish 8 minutes in 400°F oven.", "Garnish with fresh herbs."],
     "tags": ["dinner", "omega-3", "gluten free", "quick", "elegant"]},
    {"name": "Black Bean Tacos", "emoji": "🌮", "time": 20, "servings": 4, "cals": 290, "protein": 12, "carbs": 44, "fat": 8,
     "desc": "Quick and easy black bean tacos with corn salsa and avocado — a delicious meatless Monday staple.",
     "ingredients": ["2 cans black beans, drained", "8 corn tortillas", "1 cup corn", "1 avocado, diced", "1 cup cabbage, shredded", "1/2 cup salsa", "Lime juice", "1 tsp cumin", "Cilantro"],
     "steps": ["Heat beans with cumin and salt in pan.", "Warm tortillas in dry pan or microwave.", "Mix corn with lime juice and cilantro for salsa.", "Load tortillas with beans.", "Top with corn salsa, cabbage, avocado.", "Add dollop of salsa.", "Squeeze lime over everything.", "Serve immediately."],
     "tags": ["vegan", "Mexican", "budget friendly", "quick", "meatless"]},
    {"name": "Turkey Burger", "emoji": "🍔", "time": 20, "servings": 4, "cals": 320, "protein": 34, "carbs": 26, "fat": 9,
     "desc": "Juicy and flavorful turkey burgers with a secret moisture trick — healthier than beef without sacrificing taste.",
     "ingredients": ["1.5 lb ground turkey", "1/4 cup breadcrumbs", "1 egg", "2 garlic cloves", "1 tbsp Worcestershire sauce", "1 tsp onion powder", "Whole wheat buns", "Lettuce, tomato, onion", "Your favorite condiments"],
     "steps": ["Mix turkey, breadcrumbs, egg, garlic, Worcestershire, seasonings.", "Don't overmix — key for juicy burgers.", "Form 4 patties, indent center.", "Grill or cook in pan 5-6 min per side.", "Internal temp must reach 165°F.", "Toast buns briefly.", "Load with toppings and serve."],
     "tags": ["lunch", "dinner", "high protein", "quick", "family friendly"]},
    {"name": "Veggie Omelette", "emoji": "🍳", "time": 12, "servings": 1, "cals": 240, "protein": 18, "carbs": 10, "fat": 16,
     "desc": "Fluffy vegetable-packed omelette with mushrooms, spinach, and goat cheese — a perfect any-time-of-day meal.",
     "ingredients": ["3 eggs", "1/2 cup mushrooms, sliced", "1/2 cup baby spinach", "1/4 cup cherry tomatoes", "2 tbsp goat cheese", "1 tsp butter", "Salt, pepper, herbs"],
     "steps": ["Beat eggs with salt, pepper, and dried herbs.", "Melt butter in non-stick pan over medium heat.", "Sauté mushrooms 3 minutes until golden.", "Add spinach and tomatoes, 1 minute.", "Push vegetables to side, add more butter.", "Pour eggs over vegetables.", "When edges set, fold omelette in half.", "Slide onto plate, top with crumbled goat cheese."],
     "tags": ["breakfast", "quick", "vegetarian", "keto", "gluten free"]},
    {"name": "Protein Waffles", "emoji": "🧇", "time": 20, "servings": 2, "cals": 340, "protein": 26, "carbs": 38, "fat": 9,
     "desc": "Crispy protein waffles made with oats and protein powder — a fun high-protein breakfast that doesn't taste healthy.",
     "ingredients": ["1 cup oat flour", "1 scoop protein powder", "2 eggs", "1/2 cup Greek yogurt", "1/2 cup almond milk", "1 tbsp honey", "1 tsp baking powder", "1 tsp vanilla", "Cooking spray"],
     "steps": ["Preheat waffle iron, spray with cooking oil.", "Blend all ingredients until smooth batter.", "Let rest 5 minutes for oats to absorb.", "Pour 1/2 cup batter per waffle.", "Cook per waffle iron instructions (usually 3-4 min).", "Serve with fresh berries and maple syrup.", "Extra waffles freeze well — reheat in toaster."],
     "tags": ["breakfast", "high protein", "meal prep", "family friendly"]},
    {"name": "Chicken Shawarma", "emoji": "🫓", "time": 35, "servings": 4, "cals": 380, "protein": 40, "carbs": 28, "fat": 12,
     "desc": "Flavorful homemade chicken shawarma with warm spices and garlic sauce — bring the street food home!",
     "ingredients": ["1.5 lb chicken thighs", "1 tsp cumin", "1 tsp turmeric", "1 tsp coriander", "1 tsp smoked paprika", "1/2 tsp cinnamon", "3 garlic cloves", "2 tbsp olive oil", "Lemon juice", "Pita bread", "Garlic sauce, pickles, tomatoes"],
     "steps": ["Mix all spices with olive oil and lemon juice.", "Marinate chicken minimum 2 hours.", "Cook in hot skillet 6-8 minutes per side.", "Rest and slice thinly.", "Warm pita breads.", "Load pita with chicken slices.", "Add garlic sauce, pickles, tomatoes.", "Wrap tightly and serve."],
     "tags": ["Middle Eastern", "high protein", "street food", "lunch", "dinner"]},
    {"name": "Beef and Broccoli", "emoji": "🥦", "time": 25, "servings": 3, "cals": 350, "protein": 34, "carbs": 18, "fat": 16,
     "desc": "Better-than-takeout beef and broccoli stir fry with a glossy, savory sauce — ready faster than delivery.",
     "ingredients": ["1 lb flank steak, thinly sliced", "3 cups broccoli florets", "4 garlic cloves", "1 tbsp ginger", "4 tbsp soy sauce", "2 tbsp oyster sauce", "1 tbsp brown sugar", "1 tsp sesame oil", "1 tbsp cornstarch", "Sesame seeds"],
     "steps": ["Marinate beef with 2 tbsp soy sauce and cornstarch.", "Mix sauce: remaining soy, oyster sauce, sugar, sesame oil.", "Blanch broccoli 2 minutes, drain.", "Sear beef in very hot wok, 1-2 min. Remove.", "Stir-fry garlic and ginger 30 seconds.", "Add broccoli and sauce.", "Return beef, toss until sauce thickens.", "Garnish with sesame seeds."],
     "tags": ["Chinese", "high protein", "quick", "better than takeout", "meal prep"]},
]

NUTRITION_DATA = [
    {"name": "Chicken Breast", "emoji": "🍗", "serving": "100g cooked", "cals": 165, "protein": 31, "carbs": 0, "fat": 3.6, "fiber": 0,
     "highlight": "One of the best sources of lean protein available.", "benefits": ["Builds and repairs muscle tissue", "High in B vitamins for energy", "Supports weight management", "Boosts immune function"],
     "minerals": "High in phosphorus, selenium, niacin"},
    {"name": "Salmon", "emoji": "🐟", "serving": "100g cooked", "cals": 208, "protein": 28, "carbs": 0, "fat": 12, "fiber": 0,
     "highlight": "Exceptional source of omega-3 fatty acids and complete protein.", "benefits": ["Reduces heart disease risk", "Supports brain health", "Anti-inflammatory properties", "Excellent vitamin D source"],
     "minerals": "Rich in omega-3s, vitamin D, B12, selenium"},
    {"name": "Tuna", "emoji": "🐠", "serving": "100g (canned in water)", "cals": 116, "protein": 26, "carbs": 0, "fat": 1, "fiber": 0,
     "highlight": "Budget-friendly protein powerhouse with very low fat content.", "benefits": ["Extremely high protein-to-calorie ratio", "Rich in omega-3 fatty acids", "High in B vitamins", "Contains antioxidant selenium"],
     "minerals": "Selenium, niacin, B12, phosphorus"},
    {"name": "Eggs", "emoji": "🥚", "serving": "1 large egg", "cals": 78, "protein": 6, "carbs": 0.6, "fat": 5, "fiber": 0,
     "highlight": "Nature's multivitamin — eggs contain almost every nutrient you need.", "benefits": ["Complete protein with all amino acids", "Supports eye health (lutein, zeaxanthin)", "High choline for brain health", "Boosts HDL cholesterol"],
     "minerals": "Choline, selenium, riboflavin, B12, vitamin D"},
    {"name": "Greek Yogurt", "emoji": "🫙", "serving": "170g (6 oz)", "cals": 100, "protein": 17, "carbs": 6, "fat": 0.7, "fiber": 0,
     "highlight": "Strained yogurt with double the protein of regular yogurt.", "benefits": ["Probiotic cultures support gut health", "High calcium for bone strength", "Promotes satiety and weight management", "Supports muscle recovery"],
     "minerals": "Calcium, phosphorus, potassium, vitamin B12"},
    {"name": "Cottage Cheese", "emoji": "🥛", "serving": "1 cup (226g)", "cals": 206, "protein": 28, "carbs": 8, "fat": 5, "fiber": 0,
     "highlight": "Slow-digesting casein protein makes this ideal for muscle recovery.", "benefits": ["High in casein for sustained amino acid release", "Rich in calcium", "Supports weight loss", "Good source of selenium"],
     "minerals": "Selenium, phosphorus, calcium, riboflavin"},
    {"name": "Lentils", "emoji": "🫘", "serving": "1 cup cooked (198g)", "cals": 230, "protein": 18, "carbs": 40, "fat": 0.8, "fiber": 16,
     "highlight": "One of the best plant-based protein sources with extraordinary fiber content.", "benefits": ["15.6g fiber per cup aids digestion", "Stable blood sugar due to low glycemic index", "Rich in iron and folate", "Budget-friendly nutrition"],
     "minerals": "Iron, folate, manganese, phosphorus, copper"},
    {"name": "Black Beans", "emoji": "🫘", "serving": "1 cup cooked (172g)", "cals": 227, "protein": 15, "carbs": 41, "fat": 0.9, "fiber": 15,
     "highlight": "Fiber and protein together make black beans exceptionally filling.", "benefits": ["High fiber reduces cholesterol", "Antioxidants protect cells", "Supports blood sugar control", "Excellent plant-based iron"],
     "minerals": "Iron, manganese, magnesium, phosphorus, folate"},
    {"name": "Quinoa", "emoji": "🌾", "serving": "1 cup cooked (185g)", "cals": 222, "protein": 8, "carbs": 39, "fat": 3.5, "fiber": 5,
     "highlight": "The only plant food that contains all 9 essential amino acids.", "benefits": ["Complete protein — rare for a plant food", "Gluten-free grain alternative", "High in magnesium for energy", "Fiber supports digestive health"],
     "minerals": "Magnesium, manganese, phosphorus, folate, iron"},
    {"name": "Sweet Potato", "emoji": "🍠", "serving": "1 medium (130g)", "cals": 112, "protein": 2, "carbs": 26, "fat": 0.1, "fiber": 3.8,
     "highlight": "Exceptional beta-carotene content and natural sweetness.", "benefits": ["Extremely high in vitamin A (beta-carotene)", "Supports immune system", "Natural sweetness without blood sugar spike", "Rich in potassium"],
     "minerals": "Vitamin A, potassium, vitamin C, manganese, B6"},
    {"name": "Brown Rice", "emoji": "🍚", "serving": "1 cup cooked (202g)", "cals": 216, "protein": 5, "carbs": 45, "fat": 1.8, "fiber": 3.5,
     "highlight": "Whole grain with more fiber and nutrients than white rice.", "benefits": ["Sustained energy from complex carbs", "Supports digestive health", "Contains antioxidants", "Gluten-free"],
     "minerals": "Manganese, magnesium, phosphorus, selenium, niacin"},
    {"name": "Oats", "emoji": "🌾", "serving": "1 cup dry (81g)", "cals": 307, "protein": 11, "carbs": 55, "fat": 5, "fiber": 8,
     "highlight": "Beta-glucan fiber uniquely reduces LDL cholesterol.", "benefits": ["Beta-glucan lowers cholesterol", "Reduces blood sugar spikes", "Increases fullness hormones", "Contains unique antioxidants (avenanthramides)"],
     "minerals": "Manganese, phosphorus, magnesium, iron, zinc"},
    {"name": "Broccoli", "emoji": "🥦", "serving": "1 cup (91g)", "cals": 31, "protein": 2.5, "carbs": 6, "fat": 0.3, "fiber": 2.4,
     "highlight": "One of the most nutrient-dense vegetables per calorie.", "benefits": ["Very high in vitamin C and K", "Sulforaphane has anti-cancer properties", "Supports detoxification", "Excellent bone health"],
     "minerals": "Vitamin C, vitamin K, folate, potassium, chromium"},
    {"name": "Spinach", "emoji": "🥬", "serving": "1 cup raw (30g)", "cals": 7, "protein": 0.9, "carbs": 1.1, "fat": 0.1, "fiber": 0.7,
     "highlight": "Incredibly low calorie with high concentrations of key nutrients.", "benefits": ["Exceptional vitamin K for bone health", "High iron for energy", "Nitrates improve athletic performance", "Protects eye health"],
     "minerals": "Vitamin K, vitamin A, folate, iron, manganese"},
    {"name": "Kale", "emoji": "🥬", "serving": "1 cup raw (67g)", "cals": 33, "protein": 2.2, "carbs": 6, "fat": 0.5, "fiber": 1.3,
     "highlight": "King of leafy greens — extraordinarily nutrient-dense.", "benefits": ["Highest vitamin K of any food", "Powerful antioxidants (quercetin, kaempferol)", "Supports eye health", "Excellent vitamin C"],
     "minerals": "Vitamin K, vitamin C, vitamin A, calcium, manganese"},
    {"name": "Avocado", "emoji": "🥑", "serving": "1/2 avocado (68g)", "cals": 114, "protein": 1.3, "carbs": 6, "fat": 10.5, "fiber": 4.6,
     "highlight": "Unique fruit high in heart-healthy monounsaturated fats.", "benefits": ["Oleic acid reduces inflammation", "High potassium (more than banana)", "Boosts nutrient absorption from other foods", "Supports heart health"],
     "minerals": "Potassium, folate, vitamin K, vitamin C, B6"},
    {"name": "Banana", "emoji": "🍌", "serving": "1 medium (118g)", "cals": 105, "protein": 1.3, "carbs": 27, "fat": 0.3, "fiber": 3.1,
     "highlight": "Nature's energy bar — perfect pre-workout fuel.", "benefits": ["Quick energy from natural sugars", "Potassium prevents muscle cramps", "Resistant starch feeds good gut bacteria", "Dopamine and serotonin precursors"],
     "minerals": "Potassium, vitamin B6, vitamin C, manganese, magnesium"},
    {"name": "Apple", "emoji": "🍎", "serving": "1 medium (182g)", "cals": 95, "protein": 0.5, "carbs": 25, "fat": 0.3, "fiber": 4.4,
     "highlight": "Quercetin and pectin make apples potent health promoters.", "benefits": ["Pectin feeds healthy gut bacteria", "Quercetin is a powerful antioxidant", "Associated with reduced risk of diabetes", "Natural tooth cleaning"],
     "minerals": "Fiber, vitamin C, potassium, quercetin"},
    {"name": "Almonds", "emoji": "🥜", "serving": "1 oz (28g, ~23 nuts)", "cals": 164, "protein": 6, "carbs": 6, "fat": 14, "fiber": 3.5,
     "highlight": "Highest protein and fiber content of any tree nut.", "benefits": ["Lowers LDL cholesterol", "High vitamin E for skin health", "Improves blood sugar control", "Reduces hunger between meals"],
     "minerals": "Vitamin E, magnesium, manganese, phosphorus, copper"},
    {"name": "Walnuts", "emoji": "🌰", "serving": "1 oz (28g, ~14 halves)", "cals": 185, "protein": 4, "carbs": 4, "fat": 18, "fiber": 2,
     "highlight": "Only nut with significant plant-based omega-3s (ALA).", "benefits": ["ALA omega-3s support heart health", "Antioxidants reduce inflammation", "Supports brain health and cognition", "May reduce cancer risk"],
     "minerals": "Omega-3 ALA, manganese, copper, magnesium, phosphorus"},
    {"name": "Olive Oil", "emoji": "🫙", "serving": "1 tbsp (14g)", "cals": 119, "protein": 0, "carbs": 0, "fat": 13.5, "fiber": 0,
     "highlight": "The foundation of the Mediterranean diet's health benefits.", "benefits": ["Oleocanthal has anti-inflammatory properties", "Oleic acid reduces heart disease risk", "Antioxidants protect against oxidative damage", "Supports brain health"],
     "minerals": "Vitamin E, vitamin K, polyphenols, oleic acid"},
    {"name": "Whole Milk", "emoji": "🥛", "serving": "1 cup (244g)", "cals": 149, "protein": 8, "carbs": 12, "fat": 8, "fiber": 0,
     "highlight": "Complete nutrition with fat-soluble vitamins and complete protein.", "benefits": ["High calcium for strong bones", "Fat aids absorption of vitamins A, D, E, K", "Complete protein with all amino acids", "Supports muscle growth"],
     "minerals": "Calcium, vitamin D, phosphorus, riboflavin, B12"},
    {"name": "Greek Feta", "emoji": "🧀", "serving": "1 oz (28g)", "cals": 74, "protein": 4, "carbs": 1.1, "fat": 6, "fiber": 0,
     "highlight": "Lower in calories and fat than most cheeses, with probiotic cultures.", "benefits": ["Probiotics support gut health", "Lower calorie than cheddar or parmesan", "High calcium content", "Contains CLA for fat metabolism"],
     "minerals": "Calcium, phosphorus, riboflavin, sodium, vitamin B12"},
    {"name": "Cheddar Cheese", "emoji": "🧀", "serving": "1 oz (28g)", "cals": 114, "protein": 7, "carbs": 0.4, "fat": 9, "fiber": 0,
     "highlight": "Calcium and protein powerhouse — great in moderation.", "benefits": ["Excellent calcium for bone health", "Vitamin K2 for arterial health", "Butyrate supports gut health", "Good source of conjugated linoleic acid"],
     "minerals": "Calcium, phosphorus, vitamin K2, B12, zinc"},
    {"name": "Turkey Breast", "emoji": "🦃", "serving": "100g cooked", "cals": 135, "protein": 30, "carbs": 0, "fat": 1, "fiber": 0,
     "highlight": "Extremely lean protein with one of the best protein-to-fat ratios.", "benefits": ["Very low in fat and calories", "Tryptophan supports mood and sleep", "Selenium supports thyroid function", "High niacin for energy metabolism"],
     "minerals": "Niacin, selenium, phosphorus, vitamin B6, zinc"},
    {"name": "Beef (Lean)", "emoji": "🥩", "serving": "100g cooked (95% lean)", "cals": 172, "protein": 26, "carbs": 0, "fat": 7, "fiber": 0,
     "highlight": "Heme iron in beef is the most bioavailable form of this mineral.", "benefits": ["Heme iron prevents anemia", "Complete protein for muscle building", "Zinc supports immune function", "Carnitine supports fat metabolism"],
     "minerals": "Iron, zinc, B12, selenium, phosphorus, creatine"},
    {"name": "Pork Tenderloin", "emoji": "🥩", "serving": "100g cooked", "cals": 143, "protein": 26, "carbs": 0, "fat": 4, "fiber": 0,
     "highlight": "One of the leanest cuts of pork — comparable to chicken breast.", "benefits": ["As lean as skinless chicken breast", "High thiamine for energy metabolism", "Complete protein profile", "Rich in B vitamins"],
     "minerals": "Thiamine, niacin, phosphorus, selenium, B6, zinc"},
    {"name": "Shrimp", "emoji": "🦐", "serving": "100g cooked", "cals": 99, "protein": 24, "carbs": 0.2, "fat": 0.3, "fiber": 0,
     "highlight": "Extremely high protein with almost zero fat or carbs.", "benefits": ["Highest protein per calorie of seafood", "Iodine supports thyroid health", "Astaxanthin is a powerful antioxidant", "Very low in fat and calories"],
     "minerals": "Iodine, selenium, phosphorus, vitamin B12, zinc"},
    {"name": "Cod", "emoji": "🐠", "serving": "100g cooked", "cals": 105, "protein": 23, "carbs": 0, "fat": 0.9, "fiber": 0,
     "highlight": "Supremely lean white fish — one of the lowest calorie proteins.", "benefits": ["Very high protein to calorie ratio", "Rich in B vitamins", "Supports thyroid function", "May improve bone health"],
     "minerals": "Vitamin B12, iodine, phosphorus, selenium, niacin"},
    {"name": "Tilapia", "emoji": "🐟", "serving": "100g cooked", "cals": 128, "protein": 26, "carbs": 0, "fat": 2.7, "fiber": 0,
     "highlight": "Budget-friendly lean protein that's mild and versatile.", "benefits": ["Affordable complete protein", "Niacin supports energy metabolism", "Phosphorus for bone health", "Low in saturated fat"],
     "minerals": "Niacin, phosphorus, selenium, vitamin B12, potassium"},
    {"name": "Tofu", "emoji": "🫘", "serving": "1/2 cup firm (126g)", "cals": 94, "protein": 10, "carbs": 2.3, "fat": 6, "fiber": 0.5,
     "highlight": "Complete vegan protein made from soy — extremely versatile.", "benefits": ["Complete plant-based protein", "Isoflavones support heart health", "May reduce cancer risk", "High calcium when made with calcium sulfate"],
     "minerals": "Calcium, manganese, selenium, phosphorus, iron"},
    {"name": "Tempeh", "emoji": "🫘", "serving": "100g", "cals": 193, "protein": 19, "carbs": 9, "fat": 11, "fiber": 7,
     "highlight": "Fermented soy with higher protein and gut-health benefits than tofu.", "benefits": ["Probiotics from fermentation", "Higher protein than tofu", "Complete amino acid profile", "Prebiotics feed good gut bacteria"],
     "minerals": "Manganese, phosphorus, magnesium, calcium, B2"},
    {"name": "Chickpeas", "emoji": "🫘", "serving": "1 cup cooked (164g)", "cals": 269, "protein": 15, "carbs": 45, "fat": 4, "fiber": 12.5,
     "highlight": "Incredibly versatile legume with exceptional fiber and protein.", "benefits": ["12.5g fiber supports digestive health", "Reduces blood sugar spikes", "Supports weight management", "Rich in plant-based iron"],
     "minerals": "Folate, manganese, phosphorus, iron, copper"},
    {"name": "Kidney Beans", "emoji": "🫘", "serving": "1 cup cooked (177g)", "cals": 225, "protein": 15, "carbs": 40, "fat": 0.9, "fiber": 11,
     "highlight": "One of the best plant-based protein and fiber combinations.", "benefits": ["11g fiber per cup", "Slow-digesting carbs for stable energy", "High in plant-based iron", "Rich in antioxidants"],
     "minerals": "Folate, manganese, phosphorus, iron, thiamine"},
    {"name": "Edamame", "emoji": "🫛", "serving": "1 cup (155g)", "cals": 188, "protein": 17, "carbs": 14, "fat": 8, "fiber": 8,
     "highlight": "Young soybeans with complete protein and significant fiber.", "benefits": ["Complete plant protein", "8g fiber per cup", "Isoflavones support hormonal health", "Rich in vitamin K"],
     "minerals": "Vitamin K, folate, manganese, phosphorus, copper"},
    {"name": "Pumpkin Seeds", "emoji": "🌰", "serving": "1 oz (28g)", "cals": 151, "protein": 7, "carbs": 5, "fat": 13, "fiber": 1.7,
     "highlight": "Exceptional zinc source — great for immune and reproductive health.", "benefits": ["Highest zinc of any seed", "Magnesium supports 300+ body functions", "Tryptophan supports sleep", "Antioxidants reduce inflammation"],
     "minerals": "Zinc, magnesium, phosphorus, iron, copper, manganese"},
    {"name": "Chia Seeds", "emoji": "🌱", "serving": "1 oz (28g)", "cals": 138, "protein": 4.7, "carbs": 12, "fat": 8.7, "fiber": 9.8,
     "highlight": "Gram for gram, one of the most nutrient-dense foods on Earth.", "benefits": ["9.8g fiber absorbs 10x its weight in water", "ALA omega-3s for heart health", "Complete protein for a plant food", "Bone-building calcium and phosphorus"],
     "minerals": "Calcium, phosphorus, magnesium, omega-3 ALA, manganese"},
    {"name": "Flaxseeds", "emoji": "🌱", "serving": "1 tbsp ground (7g)", "cals": 37, "protein": 1.3, "carbs": 2, "fat": 3, "fiber": 2,
     "highlight": "Richest plant source of omega-3 ALA and lignans.", "benefits": ["Lignans have anti-cancer properties", "Soluble fiber reduces cholesterol", "ALA omega-3 supports heart health", "May reduce menopausal symptoms"],
     "minerals": "ALA omega-3, manganese, thiamine, magnesium, phosphorus"},
    {"name": "Blueberries", "emoji": "🫐", "serving": "1 cup (148g)", "cals": 84, "protein": 1.1, "carbs": 21, "fat": 0.5, "fiber": 3.6,
     "highlight": "The antioxidant king — highest antioxidant capacity of any common fruit.", "benefits": ["Anthocyanins improve brain function", "Reduces DNA damage", "Lowers blood pressure", "Supports eye health"],
     "minerals": "Vitamin C, vitamin K, manganese, anthocyanins"},
    {"name": "Strawberries", "emoji": "🍓", "serving": "1 cup (152g)", "cals": 49, "protein": 1, "carbs": 12, "fat": 0.5, "fiber": 3,
     "highlight": "Highest vitamin C per calorie of all berries.", "benefits": ["Very high vitamin C boosts immunity", "Anthocyanins reduce heart disease risk", "Folate for healthy cell division", "Natural teeth whitening"],
     "minerals": "Vitamin C, manganese, folate, potassium"},
    {"name": "Raspberries", "emoji": "🍇", "serving": "1 cup (123g)", "cals": 64, "protein": 1.5, "carbs": 15, "fat": 0.8, "fiber": 8,
     "highlight": "Highest fiber of any fresh berry — exceptional gut health support.", "benefits": ["8g fiber — highest of fresh berries", "Ellagic acid is anti-cancer", "Low glycemic index", "High vitamin C and manganese"],
     "minerals": "Vitamin C, manganese, folate, magnesium, ellagic acid"},
    {"name": "Mango", "emoji": "🥭", "serving": "1 cup sliced (165g)", "cals": 99, "protein": 1.4, "carbs": 25, "fat": 0.6, "fiber": 2.6,
     "highlight": "Tropical vitamin C powerhouse with immune-boosting antioxidants.", "benefits": ["Very high vitamin C for immunity", "Unique polyphenols fight cancer cells", "Digestive enzymes (amylases) aid digestion", "Vitamin A for eye health"],
     "minerals": "Vitamin C, vitamin A, folate, vitamin B6, copper"},
    {"name": "Pineapple", "emoji": "🍍", "serving": "1 cup chunks (165g)", "cals": 82, "protein": 0.9, "carbs": 22, "fat": 0.2, "fiber": 2.3,
     "highlight": "Only food source of bromelain — a unique digestive enzyme.", "benefits": ["Bromelain reduces inflammation", "Aids protein digestion", "High vitamin C for immunity", "Manganese for bone health"],
     "minerals": "Vitamin C, manganese, vitamin B6, thiamine, copper"},
    {"name": "Orange", "emoji": "🍊", "serving": "1 medium (131g)", "cals": 62, "protein": 1.2, "carbs": 15, "fat": 0.2, "fiber": 3.1,
     "highlight": "Synonymous with vitamin C — immune boosting in every bite.", "benefits": ["70mg vitamin C (78% daily value)", "Hesperidin reduces blood pressure", "Fiber in pulp aids digestion", "Folate for heart health"],
     "minerals": "Vitamin C, folate, thiamine, potassium, antioxidants"},
    {"name": "Carrot", "emoji": "🥕", "serving": "1 medium (61g)", "cals": 25, "protein": 0.6, "carbs": 6, "fat": 0.1, "fiber": 1.7,
     "highlight": "Beta-carotene richness gives carrots their iconic orange color and health power.", "benefits": ["Beta-carotene converts to vitamin A", "Supports eye health and night vision", "Antioxidants protect against cancer", "Fiber supports gut health"],
     "minerals": "Vitamin A (beta-carotene), vitamin K, potassium, biotin"},
    {"name": "Cucumber", "emoji": "🥒", "serving": "1 cup sliced (119g)", "cals": 16, "protein": 0.7, "carbs": 3.8, "fat": 0.1, "fiber": 0.5,
     "highlight": "96% water makes cucumber one of the most hydrating foods.", "benefits": ["Exceptional hydration (96% water)", "Cucurbitacins have anti-inflammatory properties", "May help lower blood sugar", "Very low in calories"],
     "minerals": "Vitamin K, potassium, magnesium, vitamin C"},
    {"name": "Tomato", "emoji": "🍅", "serving": "1 medium (123g)", "cals": 22, "protein": 1.1, "carbs": 4.8, "fat": 0.2, "fiber": 1.5,
     "highlight": "Lycopene in tomatoes is one of the most powerful antioxidants.", "benefits": ["Lycopene reduces prostate cancer risk", "Cooking increases lycopene availability", "Vitamin C for immunity", "Potassium for heart health"],
     "minerals": "Lycopene, vitamin C, potassium, vitamin K, folate"},
    {"name": "Bell Pepper", "emoji": "🫑", "serving": "1 medium (119g)", "cals": 31, "protein": 1, "carbs": 7, "fat": 0.3, "fiber": 2.5,
     "highlight": "Red bell peppers have more vitamin C than oranges.", "benefits": ["Extremely high vitamin C (169% daily value)", "Capsanthin is a carotenoid antioxidant", "Supports eye health", "Very low in calories"],
     "minerals": "Vitamin C, vitamin A, vitamin B6, folate, potassium"},
    {"name": "Zucchini", "emoji": "🥒", "serving": "1 medium (196g)", "cals": 33, "protein": 2.4, "carbs": 6, "fat": 0.6, "fiber": 2,
     "highlight": "Extremely low calorie with good fiber content and versatile cooking uses.", "benefits": ["Very low in calories for volume", "High water content aids hydration", "Manganese for metabolism", "Folate for cell health"],
     "minerals": "Vitamin C, vitamin B6, manganese, riboflavin, potassium"},
    {"name": "Cauliflower", "emoji": "🥦", "serving": "1 cup (107g)", "cals": 27, "protein": 2, "carbs": 5, "fat": 0.3, "fiber": 2.7,
     "highlight": "Extraordinary versatility — can replace rice, pizza crust, mash, and more.", "benefits": ["Glucosinolates have anti-cancer properties", "Sulforaphane reduces inflammation", "Very low carb for a vegetable", "Rich in vitamin C and K"],
     "minerals": "Vitamin C, vitamin K, folate, vitamin B6, choline"},
    {"name": "Brussels Sprouts", "emoji": "🥦", "serving": "1 cup cooked (156g)", "cals": 56, "protein": 4, "carbs": 11, "fat": 0.8, "fiber": 4.1,
     "highlight": "Mini cabbages packed with cancer-fighting sulforaphane.", "benefits": ["Sulforaphane supports cancer prevention", "Vitamin K for blood clotting and bones", "ALA omega-3 for a vegetable", "Supports detoxification enzymes"],
     "minerals": "Vitamin K, vitamin C, folate, manganese, omega-3 ALA"},
    {"name": "Asparagus", "emoji": "🌿", "serving": "1 cup (134g)", "cals": 27, "protein": 3, "carbs": 5, "fat": 0.2, "fiber": 2.8,
     "highlight": "Prebiotic fiber feeds beneficial bacteria for a healthy gut.", "benefits": ["Prebiotic inulin feeds good gut bacteria", "Folate critical for pregnancy", "Asparagine acts as a diuretic", "Vitamin K for bone health"],
     "minerals": "Folate, vitamin K, vitamin C, vitamin A, iron"},
    {"name": "Green Beans", "emoji": "🫛", "serving": "1 cup cooked (125g)", "cals": 44, "protein": 2.4, "carbs": 10, "fat": 0.4, "fiber": 4,
     "highlight": "Unique carotenoid combination for eye protection.", "benefits": ["Lutein and zeaxanthin protect eyes", "Silicon supports bone health", "Low glycemic index", "Good source of vitamin K"],
     "minerals": "Vitamin K, vitamin C, silicon, manganese, folate"},
    {"name": "Peas", "emoji": "🫛", "serving": "1 cup cooked (160g)", "cals": 134, "protein": 9, "carbs": 25, "fat": 0.4, "fiber": 9,
     "highlight": "Surprisingly high in protein for a vegetable, with excellent fiber.", "benefits": ["9g protein — exceptional for a vegetable", "Leucine promotes muscle growth", "Very high in fiber", "Anti-inflammatory properties"],
     "minerals": "Vitamin K, vitamin C, thiamine, folate, manganese"},
    {"name": "Corn", "emoji": "🌽", "serving": "1 cup kernels (154g)", "cals": 132, "protein": 4.7, "carbs": 29, "fat": 1.8, "fiber": 3.6,
     "highlight": "Antioxidant lutein and zeaxanthin make corn protective for eye health.", "benefits": ["Lutein and zeaxanthin protect vision", "Resistant starch feeds good gut bacteria", "Thiamine for energy metabolism", "Folate for heart health"],
     "minerals": "Thiamine, folate, vitamin C, magnesium, phosphorus"},
    {"name": "Potato", "emoji": "🥔", "serving": "1 medium baked (173g)", "cals": 161, "protein": 4.3, "carbs": 37, "fat": 0.2, "fiber": 3.8,
     "highlight": "Ounce for ounce, potatoes are the most filling food tested on the satiety index.", "benefits": ["Highest satiety rating of any food tested", "Resistant starch when cooled", "Excellent potassium (more than banana)", "Vitamin B6 for brain health"],
     "minerals": "Potassium, vitamin B6, vitamin C, manganese, phosphorus"},
    {"name": "White Rice", "emoji": "🍚", "serving": "1 cup cooked (186g)", "cals": 242, "protein": 4.4, "carbs": 53, "fat": 0.4, "fiber": 0.6,
     "highlight": "Easy-to-digest carb fuel — the world's most consumed grain.", "benefits": ["Easy to digest", "Quick energy source", "Gluten-free", "Good for sensitive stomachs"],
     "minerals": "Folate, thiamine, niacin, manganese, selenium"},
    {"name": "Pasta", "emoji": "🍝", "serving": "1 cup cooked (140g)", "cals": 220, "protein": 8, "carbs": 43, "fat": 1.3, "fiber": 2.5,
     "highlight": "Semolina pasta has a surprisingly low glycemic index.", "benefits": ["Lower glycemic index than white bread", "Good source of plant protein", "Selenium antioxidant", "B vitamins for energy"],
     "minerals": "Selenium, manganese, folate, thiamine, niacin"},
    {"name": "Whole Wheat Bread", "emoji": "🍞", "serving": "1 slice (43g)", "cals": 110, "protein": 4, "carbs": 20, "fat": 2, "fiber": 3,
     "highlight": "Whole grain bread retains all three parts of the wheat kernel.", "benefits": ["3g fiber per slice vs. 0.6g white", "B vitamins for energy metabolism", "Iron and zinc for immunity", "Manganese antioxidant"],
     "minerals": "Selenium, manganese, phosphorus, folate, B vitamins"},
    {"name": "Bagel", "emoji": "🥯", "serving": "1 medium (105g)", "cals": 270, "protein": 10, "carbs": 53, "fat": 1.7, "fiber": 2.3,
     "highlight": "Dense, satisfying carb source — choose whole wheat for more nutrition.", "benefits": ["Chewy and satisfying", "Good source of complex carbohydrates", "Folate for cell health", "Choose whole wheat for more fiber"],
     "minerals": "Folate, niacin, thiamine, selenium, iron"},
    {"name": "Whole Wheat Tortilla", "emoji": "🫓", "serving": "1 medium (45g)", "cals": 130, "protein": 4, "carbs": 22, "fat": 3.5, "fiber": 3,
     "highlight": "Versatile wrap base with more fiber than flour tortillas.", "benefits": ["3g fiber for digestive health", "Iron for energy", "Flexible meal option", "Lower calorie bread alternative"],
     "minerals": "Iron, folate, niacin, magnesium, phosphorus"},
    {"name": "Whey Protein Powder", "emoji": "💪", "serving": "1 scoop (30g)", "cals": 120, "protein": 25, "carbs": 3, "fat": 1.5, "fiber": 0,
     "highlight": "Fast-absorbing complete protein — the gold standard for post-workout recovery.", "benefits": ["Fastest absorbing protein for recovery", "Complete amino acid profile", "Increases muscle protein synthesis", "Leucine triggers muscle growth"],
     "minerals": "Calcium, phosphorus, sodium, BCAA amino acids"},
    {"name": "Peanut Butter", "emoji": "🥜", "serving": "2 tbsp (32g)", "cals": 188, "protein": 8, "carbs": 7, "fat": 16, "fiber": 1.9,
     "highlight": "Satisfying combination of protein, healthy fats, and fiber.", "benefits": ["Oleic acid reduces heart disease risk", "Niacin supports metabolism", "Reduces risk of type 2 diabetes", "Filling — helps control appetite"],
     "minerals": "Niacin, manganese, vitamin E, magnesium, phosphorus"},
    {"name": "Almond Butter", "emoji": "🥜", "serving": "2 tbsp (32g)", "cals": 196, "protein": 7, "carbs": 7, "fat": 18, "fiber": 1.7,
     "highlight": "Higher in vitamin E and calcium than peanut butter.", "benefits": ["More vitamin E than peanut butter", "More calcium than peanut butter", "Monounsaturated fats for heart health", "Magnesium for muscle function"],
     "minerals": "Vitamin E, magnesium, calcium, phosphorus, riboflavin"},
    {"name": "Honey", "emoji": "🍯", "serving": "1 tbsp (21g)", "cals": 64, "protein": 0.1, "carbs": 17, "fat": 0, "fiber": 0,
     "highlight": "Natural sweetener with antimicrobial and antioxidant properties.", "benefits": ["Antibacterial properties", "Antioxidants reduce oxidative stress", "Soothes sore throats", "Quick energy without refined sugar processing"],
     "minerals": "Antioxidants, trace minerals, enzymes"},
    {"name": "Dark Chocolate", "emoji": "🍫", "serving": "1 oz (28g, 70-85%)", "cals": 170, "protein": 2.2, "carbs": 13, "fat": 12, "fiber": 3.1,
     "highlight": "One of the richest sources of flavanols that improve heart health.", "benefits": ["Flavanols improve blood flow", "Reduces LDL oxidation", "Improves brain function", "Mood-boosting compound phenylethylamine"],
     "minerals": "Iron, magnesium, copper, manganese, flavanols"},
    {"name": "Coconut Oil", "emoji": "🫙", "serving": "1 tbsp (14g)", "cals": 121, "protein": 0, "carbs": 0, "fat": 13.5, "fiber": 0,
     "highlight": "High smoke point and unique MCT content for sustained energy.", "benefits": ["MCTs provide quick brain fuel", "Lauric acid has antimicrobial properties", "High smoke point for cooking", "May support weight management"],
     "minerals": "Medium-chain triglycerides (MCTs), lauric acid"},
    {"name": "Butter", "emoji": "🧈", "serving": "1 tbsp (14g)", "cals": 102, "protein": 0.1, "carbs": 0, "fat": 11.5, "fiber": 0,
     "highlight": "Real butter contains fat-soluble vitamins and butyrate.", "benefits": ["Butyrate feeds gut cells", "Vitamin A, D, E, K (fat-soluble)", "CLA may reduce body fat", "Better flavor than margarine"],
     "minerals": "Vitamin A, vitamin D, vitamin K2, CLA"},
    {"name": "Cream Cheese", "emoji": "🧀", "serving": "2 tbsp (30g)", "cals": 99, "protein": 1.8, "carbs": 1.6, "fat": 10, "fiber": 0,
     "highlight": "Rich, creamy spreadable cheese — use in moderation.", "benefits": ["Calcium for bone health", "Vitamin A for immune function", "Good source of fat-soluble vitamins", "Probiotic content in some brands"],
     "minerals": "Vitamin A, calcium, riboflavin, phosphorus"},
    {"name": "Mozzarella", "emoji": "🧀", "serving": "1 oz (28g)", "cals": 85, "protein": 6.3, "carbs": 0.6, "fat": 6.3, "fiber": 0,
     "highlight": "Lower in sodium and calories than most cheeses.", "benefits": ["Lower sodium than aged cheeses", "Good calcium-phosphorus ratio", "Probiotics in fresh mozzarella", "Vitamin B12 for nerve function"],
     "minerals": "Calcium, phosphorus, vitamin B12, riboflavin, selenium"},
    {"name": "Ricotta", "emoji": "🧀", "serving": "1/2 cup (123g)", "cals": 171, "protein": 14, "carbs": 6, "fat": 10, "fiber": 0,
     "highlight": "Whey-based cheese with high protein and calcium content.", "benefits": ["High protein per serving", "Excellent calcium source", "Supports muscle protein synthesis", "Probiotic content"],
     "minerals": "Calcium, phosphorus, riboflavin, vitamin A, zinc"},
    {"name": "Tahini", "emoji": "🫙", "serving": "2 tbsp (30g)", "cals": 178, "protein": 5, "carbs": 6.4, "fat": 16, "fiber": 1.4,
     "highlight": "Ground sesame seeds with exceptional copper and calcium content.", "benefits": ["Sesamin and sesamolin antioxidants", "High copper for antioxidant enzymes", "Calcium without dairy", "Lignan phytoestrogens"],
     "minerals": "Copper, selenium, phosphorus, iron, zinc, calcium"},
    {"name": "Hummus", "emoji": "🫘", "serving": "2 tbsp (28g)", "cals": 50, "protein": 1.2, "carbs": 4, "fat": 3, "fiber": 0.7,
     "highlight": "The original healthy dip — fiber-rich chickpeas with olive oil.", "benefits": ["Prebiotic fiber for gut health", "Antioxidants from tahini and olive oil", "Low glycemic index snack", "Plant protein and healthy fats together"],
     "minerals": "Iron, folate, phosphorus, vitamin B6, manganese"},
    {"name": "Salsa", "emoji": "🍅", "serving": "2 tbsp (30g)", "cals": 10, "protein": 0.5, "carbs": 2, "fat": 0, "fiber": 0.5,
     "highlight": "Near-zero calorie flavor boost with lycopene from tomatoes.", "benefits": ["Almost no calories", "Lycopene from tomatoes", "Capsaicin from peppers boosts metabolism", "Adds flavor without fat"],
     "minerals": "Lycopene, vitamin C, capsaicin, potassium"},
    {"name": "Hot Sauce", "emoji": "🌶️", "serving": "1 tsp (5g)", "cals": 0, "protein": 0, "carbs": 0.2, "fat": 0, "fiber": 0,
     "highlight": "Zero calorie flavor bomb — capsaicin boosts metabolism.", "benefits": ["Capsaicin increases metabolism", "Reduces appetite", "Anti-inflammatory properties", "Zero calories"],
     "minerals": "Capsaicin, vitamin C trace"},
    {"name": "Soy Sauce", "emoji": "🫙", "serving": "1 tbsp (18g)", "cals": 8, "protein": 1, "carbs": 0.8, "fat": 0, "fiber": 0,
     "highlight": "Fermented condiment with umami — adds depth with minimal calories.", "benefits": ["Glutamates create umami flavor", "Fermentation produces beneficial compounds", "Isoflavones from soy", "Very low in calories"],
     "minerals": "Sodium, manganese, iron"},
]

STORAGE_DATA = [
    {"name": "Chicken (Raw)", "emoji": "🍗", "category": "Poultry", "fridge_days": "1-2", "freezer_days": "365", "pantry": "N/A",
     "tips": ["Store on bottom shelf to prevent drips", "Keep in original packaging or sealed bag", "Do not wash raw chicken", "Use by use-by date on package"]},
    {"name": "Chicken (Cooked)", "emoji": "🍗", "category": "Poultry", "fridge_days": "3-4", "freezer_days": "120", "pantry": "2 hours max",
     "tips": ["Cool to room temp before refrigerating (max 2 hrs)", "Store in airtight container", "Reheat to 165°F internal temperature", "Don't reheat more than once"]},
    {"name": "Beef (Raw)", "emoji": "🥩", "category": "Meat", "fridge_days": "3-5", "freezer_days": "365", "pantry": "N/A",
     "tips": ["Ground beef: only 1-2 days in fridge", "Wrap tightly to prevent freezer burn", "Store on bottom shelf", "Thaw in refrigerator, not counter"]},
    {"name": "Beef (Cooked)", "emoji": "🥩", "category": "Meat", "fridge_days": "3-4", "freezer_days": "90", "pantry": "2 hours max",
     "tips": ["Let cool before storing", "Store in shallow containers", "Can be reheated once safely", "Gravy/sauce helps retain moisture"]},
    {"name": "Fish (Raw)", "emoji": "🐟", "category": "Seafood", "fridge_days": "1-2", "freezer_days": "180", "pantry": "N/A",
     "tips": ["Store on bed of ice in fridge", "Use within 1-2 days of purchase", "Never refreeze thawed raw fish", "Smell test — fresh fish has mild ocean scent"]},
    {"name": "Fish (Cooked)", "emoji": "🐟", "category": "Seafood", "fridge_days": "3-4", "freezer_days": "90", "pantry": "2 hours max",
     "tips": ["Store in airtight container", "Reheat gently to avoid drying", "Best eaten within 2 days", "Add lemon juice before storing"]},
    {"name": "Eggs", "emoji": "🥚", "category": "Dairy/Eggs", "fridge_days": "35-45", "freezer_days": "365 (beaten)", "pantry": "2 weeks (unwashed)",
     "tips": ["Store in original carton", "Don't store in door (temperature fluctuates)", "Hard-boiled eggs: 7 days in fridge", "Float test: if it floats, discard"]},
    {"name": "Milk", "emoji": "🥛", "category": "Dairy/Eggs", "fridge_days": "7", "freezer_days": "90", "pantry": "N/A",
     "tips": ["Store at 40°F or below", "Keep in back of fridge, not door", "Freeze in airtight container with headroom", "May separate after freezing — shake well"]},
    {"name": "Yogurt", "emoji": "🫙", "category": "Dairy/Eggs", "fridge_days": "14", "freezer_days": "60", "pantry": "N/A",
     "tips": ["Store face down to prevent mold", "Don't double-dip with used spoons", "OK 1-2 weeks past sell-by if sealed", "Texture changes after freezing"]},
    {"name": "Cheese (Hard)", "emoji": "🧀", "category": "Dairy/Eggs", "fridge_days": "21-28", "freezer_days": "180", "pantry": "N/A",
     "tips": ["Wrap in cheese paper or wax paper", "Hard cheese can handle brief mold — cut 1 inch around", "Parmesan: up to 6 months refrigerated", "Don't store in plastic wrap long-term"]},
    {"name": "Cheese (Soft)", "emoji": "🧀", "category": "Dairy/Eggs", "fridge_days": "7-14", "freezer_days": "60", "pantry": "N/A",
     "tips": ["Use within 1 week of opening", "Ricotta, cottage cheese: 7-10 days", "Cream cheese: 10-14 days after opening", "Visible mold = discard entire container"]},
    {"name": "Butter", "emoji": "🧈", "category": "Dairy/Eggs", "fridge_days": "30", "freezer_days": "365", "pantry": "7-10 days (salted)",
     "tips": ["Salted butter keeps longer than unsalted", "Wrap tightly to prevent absorbing odors", "Freezes excellently for up to 1 year", "Use butter dish at room temp for spreading"]},
    {"name": "Broccoli", "emoji": "🥦", "category": "Vegetables", "fridge_days": "3-5", "freezer_days": "365 (blanched)", "pantry": "1-2 days",
     "tips": ["Store unwashed in loose bag", "Blanch before freezing for best quality", "Yellow = past peak but still OK to eat", "Store stem-side down in water"]},
    {"name": "Spinach", "emoji": "🥬", "category": "Vegetables", "fridge_days": "5-7", "freezer_days": "365 (blanched)", "pantry": "1 day",
     "tips": ["Store in bag with paper towel to absorb moisture", "Baby spinach wilts faster than mature", "Blanch and freeze for smoothies", "Avoid washing until ready to use"]},
    {"name": "Lettuce", "emoji": "🥬", "category": "Vegetables", "fridge_days": "7-10", "freezer_days": "N/A", "pantry": "1 day",
     "tips": ["Wrap in damp paper towel", "Store in crisper drawer", "Romaine lasts longer than butter lettuce", "Keep away from ethylene-producing fruits"]},
    {"name": "Carrots", "emoji": "🥕", "category": "Vegetables", "fridge_days": "21-28", "freezer_days": "365 (blanched)", "pantry": "3-5 days",
     "tips": ["Remove green tops before storing", "Store in water for extra crunch", "Baby carrots last 3-4 weeks in fridge", "One of the longest-lasting vegetables"]},
    {"name": "Tomatoes", "emoji": "🍅", "category": "Vegetables", "fridge_days": "5-7", "freezer_days": "180 (cooked)", "pantry": "5-7 days",
     "tips": ["Don't refrigerate uncut tomatoes — dulls flavor", "Cut tomatoes: refrigerate up to 5 days", "Store stem-side down at room temp", "Freeze whole for cooking use later"]},
    {"name": "Strawberries", "emoji": "🍓", "category": "Fruits", "fridge_days": "5-7", "freezer_days": "365", "pantry": "1-2 days",
     "tips": ["Don't wash until ready to eat", "Store unwashed in original container", "Freeze whole on sheet tray first", "Pick out any moldy ones immediately"]},
    {"name": "Blueberries", "emoji": "🫐", "category": "Fruits", "fridge_days": "10-14", "freezer_days": "365", "pantry": "1-2 days",
     "tips": ["Don't wash until ready to use", "Moisture causes quick molding", "Freeze directly from package", "Frozen blueberries great for smoothies"]},
    {"name": "Bananas", "emoji": "🍌", "category": "Fruits", "fridge_days": "3-5 (ripe)", "freezer_days": "90", "pantry": "2-5 days",
     "tips": ["Refrigerate only when ripe", "Peel and freeze for smoothies and baking", "Wrap stems to slow ripening", "Keep away from other fruits (ethylene)"]},
    {"name": "Avocados", "emoji": "🥑", "category": "Fruits", "fridge_days": "3-5 (ripe)", "freezer_days": "90 (mashed)", "pantry": "2-4 days (unripe)",
     "tips": ["Ripen on counter, then refrigerate", "Add lemon juice to slow browning", "Store cut avocado with pit inside", "Freeze mashed with lime juice for guacamole"]},
    {"name": "Apples", "emoji": "🍎", "category": "Fruits", "fridge_days": "30-45", "freezer_days": "365 (sliced)", "pantry": "5-7 days",
     "tips": ["Refrigerate for maximum freshness", "Separate from other fruits — high ethylene", "One of the longest-lasting fresh fruits", "Slices: dip in lemon juice to prevent browning"]},
    {"name": "Potatoes", "emoji": "🥔", "category": "Vegetables", "fridge_days": "N/A (not recommended)", "freezer_days": "365 (cooked)", "pantry": "28-56 days",
     "tips": ["Store in cool, dark, well-ventilated place", "Don't refrigerate — turns starch to sugar", "Remove sprouts but potato is still safe", "Keep away from onions (both last longer separately)"]},
    {"name": "Onions", "emoji": "🧅", "category": "Vegetables", "fridge_days": "30-60 (cut)", "freezer_days": "365 (diced)", "pantry": "28-60 days",
     "tips": ["Store whole onions in cool, dark, dry place", "Cut onions: refrigerate in airtight container", "Dice and freeze for easy cooking use", "Keep away from potatoes"]},
    {"name": "Garlic", "emoji": "🧄", "category": "Vegetables", "fridge_days": "N/A (whole)", "freezer_days": "180 (minced)", "pantry": "28-60 days (whole)",
     "tips": ["Store whole bulb at room temp with airflow", "Opened bulb: use within 10 days", "Mince and freeze in ice cube trays", "Never store garlic in oil at room temp (botulism risk)"]},
    {"name": "Cooked Rice", "emoji": "🍚", "category": "Grains/Leftovers", "fridge_days": "5-7", "freezer_days": "180", "pantry": "1 hour max",
     "tips": ["Cool FAST — rice harbors Bacillus cereus bacteria", "Spread on sheet to cool quickly", "Reheat thoroughly to 165°F", "Never leave at room temp more than 1 hour"]},
    {"name": "Cooked Pasta", "emoji": "🍝", "category": "Grains/Leftovers", "fridge_days": "5", "freezer_days": "90", "pantry": "1-2 hours max",
     "tips": ["Toss with olive oil to prevent sticking", "Store sauce separately when possible", "Reheat in pan with splash of water", "Freezes better with cream sauce than tomato"]},
    {"name": "Soup/Broth", "emoji": "🍲", "category": "Grains/Leftovers", "fridge_days": "3-4", "freezer_days": "365", "pantry": "2 hours max",
     "tips": ["Cool completely before refrigerating", "Store in shallow containers for faster cooling", "Excellent for batch cooking and freezing", "Label with date — freezes up to 6 months"]},
    {"name": "Leftovers (General)", "emoji": "🫙", "category": "Grains/Leftovers", "fridge_days": "3-4", "freezer_days": "90-180", "pantry": "2 hours max",
     "tips": ["The 2-hour rule: refrigerate within 2 hours", "Smell and visual check before eating", "Reheat to 165°F internal temperature", "When in doubt, throw it out"]},
    {"name": "Bread", "emoji": "🍞", "category": "Bakery", "fridge_days": "7-14", "freezer_days": "90", "pantry": "5-7 days",
     "tips": ["Room temp in bread box or paper bag", "Fridge extends life but makes it stale faster", "Freeze sliced — toast directly from frozen", "Homemade bread has no preservatives: 3-4 days max"]},
    {"name": "Deli Meat", "emoji": "🥓", "category": "Meat", "fridge_days": "3-5 (opened)", "freezer_days": "60", "pantry": "N/A",
     "tips": ["Unopened package: up to 2 weeks", "Opened: consume within 3-5 days", "Pregnancy: heat deli meat before eating", "Watch for slimy texture — sign of spoilage"]},
    {"name": "Bacon", "emoji": "🥓", "category": "Meat", "fridge_days": "7 (opened)", "freezer_days": "30", "pantry": "N/A",
     "tips": ["Unopened: up to 2 weeks in fridge", "Freeze individual slices for easy use", "Cooked bacon: 4-5 days in fridge", "Bacon grease: 1 month fridge, 3 months freezer"]},
    {"name": "Sausage", "emoji": "🌭", "category": "Meat", "fridge_days": "1-2 (fresh raw)", "freezer_days": "60", "pantry": "N/A",
     "tips": ["Fresh raw sausage: 1-2 days", "Cooked sausage: 3-4 days", "Smoked/cured sausage: longer shelf life", "Check packaging for specific guidance"]},
    {"name": "Tofu", "emoji": "🫘", "category": "Plant-Based", "fridge_days": "5-7 (opened)", "freezer_days": "90", "pantry": "N/A",
     "tips": ["Change water daily in fridge", "Freeze for firmer, meatier texture", "Freezing changes color but not nutrition", "Press excess water before cooking"]},
    {"name": "Hummus", "emoji": "🫘", "category": "Condiments", "fridge_days": "7 (opened)", "freezer_days": "90", "pantry": "N/A",
     "tips": ["Use clean utensils to prevent contamination", "Unopened: 7-10 days past sell-by", "Top with olive oil to extend freshness", "Homemade hummus: 4-5 days"]},
    {"name": "Mayo", "emoji": "🫙", "category": "Condiments", "fridge_days": "60 (opened)", "freezer_days": "N/A", "pantry": "N/A",
     "tips": ["Discard if left out over 2 hours", "Commercial mayo: safer than homemade", "Watch for oil separation — sign of spoilage", "Keep on fridge door, not shelf"]},
    {"name": "Salad Dressing", "emoji": "🫙", "category": "Condiments", "fridge_days": "30-90 (opened)", "freezer_days": "N/A", "pantry": "1-3 months (unopened)",
     "tips": ["Oil-based: room temp if consumed within weeks", "Cream dressings: always refrigerate after opening", "Check for separation or off smell", "Homemade dressing: 1-2 weeks max"]},
    {"name": "Olive Oil", "emoji": "🫙", "category": "Condiments", "fridge_days": "N/A (solidifies)", "freezer_days": "N/A", "pantry": "365 (sealed), 60 days (opened)",
     "tips": ["Store in dark, cool cupboard away from stove", "Light and heat cause rancidity", "Buy in dark glass bottles", "If it smells like crayons, it's rancid — toss it"]},
    {"name": "Nuts", "emoji": "🥜", "category": "Pantry", "fridge_days": "180", "freezer_days": "365", "pantry": "90 days (airtight)",
     "tips": ["Oils in nuts go rancid at room temp over time", "Refrigerate for 6 months or freeze for 1 year", "Smell test — rancid nuts smell like paint", "Salted nuts last longer than unsalted"]},
    {"name": "Seeds", "emoji": "🌱", "category": "Pantry", "fridge_days": "180", "freezer_days": "365", "pantry": "90 days",
     "tips": ["High oil content means they go rancid", "Store in airtight containers", "Chia seeds have longer shelf life (2+ years)", "Flaxseeds: refrigerate once ground"]},
    {"name": "Frozen Vegetables", "emoji": "❄️", "category": "Frozen", "fridge_days": "3-4 (thawed)", "freezer_days": "365-540", "pantry": "N/A",
     "tips": ["Never refreeze thawed vegetables", "Best quality within 8-12 months", "Freezer burn doesn't make unsafe — just lower quality", "Cook from frozen for best texture"]},
    {"name": "Ice Cream", "emoji": "🍦", "category": "Frozen", "fridge_days": "N/A", "freezer_days": "60-90", "pantry": "N/A",
     "tips": ["Keep at 0°F or below", "Place plastic wrap directly on surface to prevent ice crystals", "Temperature fluctuations cause crystals — store in back of freezer", "Best quality within 2-3 months"]},
]

# ─── GENERATORS ─────────────────────────────────────────────────────────────

def generate_homepage(out_dir):
    schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "NutriGuide",
        "url": BASE_URL,
        "description": "Nutrition facts, healthy recipes, and food storage guides for a healthier you.",
        "potentialAction": {
            "@type": "SearchAction",
            "target": f"{BASE_URL}/search?q={{search_term_string}}",
            "query-input": "required name=search_term_string"
        }
    }
    featured_recipes = RECIPES[:6]
    featured_nutrition = NUTRITION_DATA[:6]
    
    recipe_cards = ""
    for r in featured_recipes:
        slug = slugify(r['name'])
        recipe_cards += f"""
        <a href="/nutrition-guide/recipes/{slug}.html" class="card-link">
          <div class="card">
            <div class="card-img">{r['emoji']}</div>
            <div class="card-body">
              <div class="card-category">Recipe</div>
              <h3>{r['name']}</h3>
              <p>{r['desc'][:80]}...</p>
              <div class="card-meta">
                <span>⏱ {r['time']} min</span>
                <span>💪 {r['protein']}g protein</span>
                <span>🔥 {r['cals']} cal</span>
              </div>
            </div>
          </div>
        </a>"""

    nutrition_cards = ""
    for n in featured_nutrition:
        slug = slugify(n['name'])
        nutrition_cards += f"""
        <a href="/nutrition-guide/nutrition/{slug}.html" class="card-link">
          <div class="card">
            <div class="card-img" style="background:linear-gradient(135deg,#0F9B8E,#0F3460)">{n['emoji']}</div>
            <div class="card-body">
              <div class="card-category">Nutrition Facts</div>
              <h3>{n['name']}</h3>
              <p>{n['highlight'][:80]}...</p>
              <div class="card-meta">
                <span>🔥 {n['cals']} cal</span>
                <span>💪 {n['protein']}g protein</span>
                <span>📊 per {n['serving']}</span>
              </div>
            </div>
          </div>
        </a>"""

    html = head_html(
        f"NutriGuide — Nutrition Facts, Healthy Recipes & Food Storage Guide",
        "Your complete guide to nutrition facts, healthy recipes, and food storage. Discover 170+ pages of evidence-based nutrition content.",
        BASE_URL,
        schema
    )
    html += header_html()
    html += nav_html("Home")
    html += f"""
<section class="hero">
  <h1>🥗 Your Complete Nutrition & Recipe Guide</h1>
  <p>Evidence-based nutrition facts, delicious healthy recipes, and expert food storage guides — everything you need for a healthier lifestyle.</p>
  <div class="hero-btns">
    <a href="/nutrition-guide/recipes/" class="btn btn-primary">Browse Recipes</a>
    <a href="/nutrition-guide/nutrition/" class="btn btn-outline">Nutrition Facts</a>
    <a href="/nutrition-guide/tools/" class="btn btn-outline">Free Calculators</a>
  </div>
</section>

<main>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;margin:2rem 0;text-align:center;">
    <div style="background:#e8f4fd;border-radius:10px;padding:1.5rem;">
      <div style="font-size:2rem">🍽️</div>
      <div style="font-size:1.8rem;font-weight:800;color:#0F3460">50+</div>
      <div style="color:#718096">Healthy Recipes</div>
    </div>
    <div style="background:#e8f8f4;border-radius:10px;padding:1.5rem;">
      <div style="font-size:2rem">📊</div>
      <div style="font-size:1.8rem;font-weight:800;color:#0F3460">80+</div>
      <div style="color:#718096">Nutrition Facts</div>
    </div>
    <div style="background:#fef3e8;border-radius:10px;padding:1.5rem;">
      <div style="font-size:2rem">❄️</div>
      <div style="font-size:1.8rem;font-weight:800;color:#0F3460">40+</div>
      <div style="color:#718096">Storage Guides</div>
    </div>
    <div style="background:#fde8ec;border-radius:10px;padding:1.5rem;">
      <div style="font-size:2rem">🧮</div>
      <div style="font-size:1.8rem;font-weight:800;color:#0F3460">Free</div>
      <div style="color:#718096">Macro Calculator</div>
    </div>
  </div>

  {ad_unit()}

  <div class="section">
    <div class="section-header">
      <h2 class="section-title">Featured Recipes</h2>
      <a href="/nutrition-guide/recipes/" class="view-all">View all →</a>
    </div>
    <div class="cards-grid">{recipe_cards}</div>
  </div>

  {ad_unit()}

  <div class="section">
    <div class="section-header">
      <h2 class="section-title">Nutrition Facts</h2>
      <a href="/nutrition-guide/nutrition/" class="view-all">View all →</a>
    </div>
    <div class="cards-grid">{nutrition_cards}</div>
  </div>

  <div class="section" style="background:linear-gradient(135deg,#0F3460,#16213E);border-radius:16px;padding:2.5rem;text-align:center;color:white;">
    <h2 style="font-size:1.8rem;margin-bottom:1rem;">🧮 Free TDEE & Macro Calculator</h2>
    <p style="opacity:0.85;margin-bottom:1.5rem;">Find out exactly how many calories and macros you need to reach your goals.</p>
    <a href="/nutrition-guide/tools/" class="btn btn-primary">Calculate My Macros →</a>
  </div>

  {ad_unit()}

  <div class="section">
    <h2 class="section-title">Food Storage Guides</h2>
    <p style="margin:1rem 0;color:#718096;">Stop throwing away food! Learn exactly how long every food lasts in fridge, freezer, and pantry.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:1rem;margin-top:1.5rem;">"""

    for s in STORAGE_DATA[:8]:
        slug = slugify(s['name'])
        html += f"""
      <a href="/nutrition-guide/storage/{slug}.html" style="background:white;border:1px solid #e2e8f0;border-radius:10px;padding:1rem;text-align:center;color:inherit;transition:all .2s;" onmouseover="this.style.transform='translateY(-3px)'" onmouseout="this.style.transform=''">
        <div style="font-size:2rem;margin-bottom:.5rem">{s['emoji']}</div>
        <div style="font-weight:600;font-size:.9rem;color:#0F3460">{s['name']}</div>
        <div style="font-size:.8rem;color:#718096;margin-top:.3rem">Fridge: {s['fridge_days']} days</div>
      </a>"""

    html += f"""
    </div>
    <div style="text-align:center;margin-top:1.5rem;">
      <a href="/nutrition-guide/storage/" class="btn btn-primary">View All Storage Guides →</a>
    </div>
  </div>

  <!-- AMAZON_AFFILIATE_LINK -->
  <div class="section" style="background:#fff8e6;border:1px solid #ffd96b;border-radius:12px;padding:1.5rem;">
    <h3 style="color:#744210;margin-bottom:.5rem;">🛒 Recommended Products</h3>
    <p style="color:#744210;font-size:.9rem;">As an Amazon Associate, we may earn from qualifying purchases. <em>Products we actually recommend for healthy eating.</em></p>
  </div>
</main>
"""
    html += footer_html()
    with open(f"{out_dir}/index.html", "w") as f:
        f.write(html)
    print("✓ index.html")


def generate_recipe_page(recipe, out_dir):
    slug = slugify(recipe['name'])
    url = f"{BASE_URL}/recipes/{slug}.html"
    
    schema = {
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": recipe['name'],
        "description": recipe['desc'],
        "url": url,
        "image": f"{BASE_URL}/assets/og-image.png",
        "author": {"@type": "Organization", "name": "NutriGuide"},
        "datePublished": "2025-01-01",
        "prepTime": f"PT{max(5, recipe['time']//3)}M",
        "cookTime": f"PT{recipe['time'] - max(5, recipe['time']//3)}M",
        "totalTime": f"PT{recipe['time']}M",
        "recipeYield": str(recipe['servings']),
        "recipeCategory": "Main Dish",
        "recipeCuisine": "American",
        "keywords": ", ".join(recipe['tags']),
        "nutrition": {
            "@type": "NutritionInformation",
            "calories": f"{recipe['cals']} calories",
            "proteinContent": f"{recipe['protein']}g",
            "carbohydrateContent": f"{recipe['carbs']}g",
            "fatContent": f"{recipe['fat']}g"
        },
        "recipeIngredient": recipe['ingredients'],
        "recipeInstructions": [
            {"@type": "HowToStep", "text": step} for step in recipe['steps']
        ]
    }

    related = [r for r in RECIPES if r['name'] != recipe['name']][:4]
    related_cards = ""
    for r in related:
        rslug = slugify(r['name'])
        related_cards += f'<li><a href="/nutrition-guide/recipes/{rslug}.html">{r["emoji"]} {r["name"]}</a></li>'

    ingredients_html = "\n".join(f"<li>{ing}</li>" for ing in recipe['ingredients'])
    steps_html = "\n".join(f"<li><span>{step}</span></li>" for step in recipe['steps'])
    tags_html = "".join(f'<a href="/nutrition-guide/recipes/" class="tag">{t}</a>' for t in recipe['tags'])

    html = head_html(
        f"{recipe['name']} Recipe — {recipe['cals']} Calories, {recipe['protein']}g Protein | NutriGuide",
        f"Make {recipe['name']} at home! {recipe['desc']} {recipe['cals']} calories, {recipe['protein']}g protein per serving. Ready in {recipe['time']} minutes.",
        url, schema
    )
    html += header_html()
    html += nav_html("Recipes")
    html += f"""<div class="breadcrumb"><a href="/nutrition-guide/">Home</a> › <a href="/nutrition-guide/recipes/">Recipes</a> › {recipe['name']}</div>"""
    html += f"""
<main>
  <div class="content-with-sidebar">
    <article>
      <div class="article-header">
        <div style="font-size:4rem;margin-bottom:.5rem">{recipe['emoji']}</div>
        <h1>{recipe['name']}</h1>
        <p class="article-intro">{recipe['desc']}</p>
      </div>

      <div class="recipe-info-bar">
        <div class="recipe-info-item">
          <span class="recipe-info-icon">⏱</span>
          <span class="recipe-info-label">Total Time</span>
          <span class="recipe-info-value">{recipe['time']} min</span>
        </div>
        <div class="recipe-info-item">
          <span class="recipe-info-icon">👥</span>
          <span class="recipe-info-label">Servings</span>
          <span class="recipe-info-value">{recipe['servings']}</span>
        </div>
        <div class="recipe-info-item">
          <span class="recipe-info-icon">🔥</span>
          <span class="recipe-info-label">Calories</span>
          <span class="recipe-info-value">{recipe['cals']}</span>
        </div>
        <div class="recipe-info-item">
          <span class="recipe-info-icon">💪</span>
          <span class="recipe-info-label">Protein</span>
          <span class="recipe-info-value">{recipe['protein']}g</span>
        </div>
        <div class="recipe-info-item">
          <span class="recipe-info-icon">🍞</span>
          <span class="recipe-info-label">Carbs</span>
          <span class="recipe-info-value">{recipe['carbs']}g</span>
        </div>
        <div class="recipe-info-item">
          <span class="recipe-info-icon">🥑</span>
          <span class="recipe-info-label">Fat</span>
          <span class="recipe-info-value">{recipe['fat']}g</span>
        </div>
      </div>

      {ad_unit()}

      <h2>🛒 Ingredients</h2>
      <ul class="ingredient-list">{ingredients_html}</ul>

      <!-- AMAZON_AFFILIATE_LINK -->
      <p style="font-size:.85rem;color:#718096;margin:.5rem 0 1.5rem;padding:.75rem;background:#f8f9fa;border-radius:8px;">
        📦 <strong>Tip:</strong> Get ingredients delivered! As an Amazon Associate we may earn a commission.
      </p>

      <h2>👨‍🍳 Instructions</h2>
      <ol class="steps-list">{steps_html}</ol>

      {ad_unit()}

      <h2>📊 Full Nutrition Info (per serving)</h2>
      <table class="nutrition-table">
        <thead><tr><th>Nutrient</th><th>Amount</th><th>% Daily Value</th></tr></thead>
        <tbody>
          <tr><td>Calories</td><td class="nut-high">{recipe['cals']}</td><td>{min(100,int(recipe['cals']/2000*100))}%</td></tr>
          <tr><td>Protein</td><td class="nut-high">{recipe['protein']}g</td><td>{min(100,int(recipe['protein']/50*100))}%</td></tr>
          <tr><td>Carbohydrates</td><td class="nut-medium">{recipe['carbs']}g</td><td>{min(100,int(recipe['carbs']/275*100))}%</td></tr>
          <tr><td>Fat</td><td class="nut-medium">{recipe['fat']}g</td><td>{min(100,int(recipe['fat']/78*100))}%</td></tr>
        </tbody>
      </table>

      <div class="tags">{tags_html}</div>
    </article>

    <aside class="sidebar">
      <div class="sidebar-widget">
        <h3>Related Recipes</h3>
        <ul>{related_cards}</ul>
      </div>
      <div class="sidebar-widget">
        <h3>🧮 Nutrition Tools</h3>
        <p style="font-size:.85rem;color:#718096;margin-bottom:.75rem">Calculate your daily calorie and macro needs.</p>
        <a href="/nutrition-guide/tools/" class="btn btn-primary" style="width:100%;text-align:center;display:block">Free Calculator →</a>
      </div>
      {ad_unit()}
    </aside>
  </div>
</main>
"""
    html += footer_html()
    os.makedirs(f"{out_dir}/recipes", exist_ok=True)
    with open(f"{out_dir}/recipes/{slug}.html", "w") as f:
        f.write(html)


def generate_nutrition_page(food, out_dir):
    slug = slugify(food['name'])
    url = f"{BASE_URL}/nutrition/{slug}.html"
    
    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": f"{food['name']} Nutrition Facts — Calories, Protein, Carbs & More",
        "description": f"Complete nutrition facts for {food['name']}. Learn about calories, protein, carbs, fat, and health benefits.",
        "url": url,
        "author": {"@type": "Organization", "name": "NutriGuide"},
        "publisher": {"@type": "Organization", "name": "NutriGuide"},
        "datePublished": "2025-01-01",
        "mainEntityOfPage": url
    }

    benefits_html = "".join(f"<li>{b}</li>" for b in food['benefits'])
    related_foods = [n for n in NUTRITION_DATA if n['name'] != food['name']][:5]
    related_html = "".join(f'<li><a href="/nutrition-guide/nutrition/{slugify(n["name"])}.html">{n["emoji"]} {n["name"]}</a></li>' for n in related_foods)

    html = head_html(
        f"{food['name']} Nutrition Facts — Calories, Protein & Health Benefits | NutriGuide",
        f"Complete {food['name']} nutrition facts: {food['cals']} calories, {food['protein']}g protein, {food['carbs']}g carbs, {food['fat']}g fat per {food['serving']}. Health benefits and meal ideas.",
        url, schema
    )
    html += header_html()
    html += nav_html("Nutrition")
    html += f"""<div class="breadcrumb"><a href="/nutrition-guide/">Home</a> › <a href="/nutrition-guide/nutrition/">Nutrition</a> › {food['name']}</div>"""
    html += f"""
<main>
  <div class="content-with-sidebar">
    <article>
      <div class="article-header">
        <div style="font-size:4rem;margin-bottom:.5rem">{food['emoji']}</div>
        <h1>{food['name']} Nutrition Facts</h1>
        <p class="article-intro">{food['highlight']}</p>
        <p class="article-meta">Per serving: <strong>{food['serving']}</strong></p>
      </div>

      {ad_unit()}

      <h2>📊 Nutrition Facts Label</h2>
      <div style="max-width:320px;border:2px solid #000;padding:1rem;font-family:Arial,sans-serif;background:#fff;border-radius:4px;margin:1rem 0;">
        <div style="font-size:1.5rem;font-weight:800;border-bottom:8px solid #000;padding-bottom:.5rem">Nutrition Facts</div>
        <div style="font-size:.8rem;margin:.25rem 0">Serving size: {food['serving']}</div>
        <div style="border-top:4px solid #000;border-bottom:1px solid #000;padding:.25rem 0;font-size:.8rem">Amount Per Serving</div>
        <div style="font-size:1.1rem;font-weight:700;border-bottom:4px solid #000;padding:.3rem 0">Calories <span style="float:right">{food['cals']}</span></div>
        <div style="font-size:.75rem;text-align:right;padding:.2rem 0">% Daily Value*</div>
        <div style="border-bottom:1px solid #ccc;padding:.3rem 0;font-size:.9rem"><strong>Total Fat</strong> {food['fat']}g <span style="float:right"><strong>{min(100,int(food['fat']/78*100))}%</strong></span></div>
        <div style="border-bottom:1px solid #ccc;padding:.3rem 0 .3rem 1rem;font-size:.85rem">Saturated Fat ~{round(food['fat']*0.3,1)}g <span style="float:right">{min(100,int(food['fat']*0.3/20*100))}%</span></div>
        <div style="border-bottom:1px solid #ccc;padding:.3rem 0;font-size:.9rem"><strong>Total Carbohydrate</strong> {food['carbs']}g <span style="float:right"><strong>{min(100,int(food['carbs']/275*100))}%</strong></span></div>
        <div style="border-bottom:1px solid #ccc;padding:.3rem 0 .3rem 1rem;font-size:.85rem">Dietary Fiber {food['fiber']}g <span style="float:right">{min(100,int(food['fiber']/28*100))}%</span></div>
        <div style="border-bottom:4px solid #000;padding:.3rem 0;font-size:.9rem"><strong>Protein</strong> {food['protein']}g</div>
        <div style="font-size:.7rem;margin-top:.3rem">*Percent Daily Values based on 2,000 calorie diet</div>
      </div>

      <h2>💊 Key Vitamins & Minerals</h2>
      <p>{food['minerals']}</p>

      <h2>✅ Health Benefits</h2>
      <ul>{benefits_html}</ul>

      {ad_unit()}

      <h2>📈 Full Nutrition Breakdown</h2>
      <table class="nutrition-table">
        <thead><tr><th>Nutrient</th><th>Amount</th><th>% DV</th><th>Rating</th></tr></thead>
        <tbody>
          <tr><td>🔥 Calories</td><td>{food['cals']}</td><td>{min(100,int(food['cals']/2000*100))}%</td><td class="nut-medium">Moderate</td></tr>
          <tr><td>💪 Protein</td><td>{food['protein']}g</td><td>{min(100,int(food['protein']/50*100))}%</td><td class="{'nut-high' if food['protein'] >= 15 else 'nut-medium'}">{'Excellent' if food['protein'] >= 15 else 'Good'}</td></tr>
          <tr><td>🍞 Carbs</td><td>{food['carbs']}g</td><td>{min(100,int(food['carbs']/275*100))}%</td><td class="nut-low">Info</td></tr>
          <tr><td>🥑 Total Fat</td><td>{food['fat']}g</td><td>{min(100,int(food['fat']/78*100))}%</td><td class="nut-low">Info</td></tr>
          <tr><td>🌿 Fiber</td><td>{food['fiber']}g</td><td>{min(100,int(food['fiber']/28*100))}%</td><td class="{'nut-high' if food['fiber'] >= 5 else 'nut-medium'}">{'Excellent' if food['fiber'] >= 5 else 'Good'}</td></tr>
        </tbody>
      </table>

      <!-- AMAZON_AFFILIATE_LINK -->
      <div style="background:#f8f9fa;border-radius:10px;padding:1.2rem;margin:1.5rem 0;border-left:4px solid #E94560;">
        <strong>💡 Pro Tip:</strong> Want to track your {food['name']} intake? A food scale helps you measure exact portions for accurate macro tracking.
      </div>

      <h2>🍽️ How to Include {food['name']} in Your Diet</h2>
      <p>Whether you're tracking macros, building muscle, or simply eating healthier, {food['name']} is a versatile and nutritious choice. Try incorporating it into your meals {2 + (hash(food['name']) % 3)} times per week for optimal health benefits.</p>
      <p>Consider pairing {food['name']} with complementary foods to create a balanced, nutrient-dense meal. The combination of macronutrients in {food['name']} makes it suitable for most dietary patterns including low-carb, Mediterranean, and flexible dieting (IIFYM) approaches.</p>
    </article>

    <aside class="sidebar">
      <div class="sidebar-widget">
        <h3>Quick Facts</h3>
        <ul>
          <li>🔥 <strong>{food['cals']}</strong> calories</li>
          <li>💪 <strong>{food['protein']}g</strong> protein</li>
          <li>🍞 <strong>{food['carbs']}g</strong> carbs</li>
          <li>🥑 <strong>{food['fat']}g</strong> fat</li>
          <li>🌿 <strong>{food['fiber']}g</strong> fiber</li>
        </ul>
      </div>
      <div class="sidebar-widget">
        <h3>Related Foods</h3>
        <ul>{related_html}</ul>
      </div>
      {ad_unit()}
    </aside>
  </div>
</main>
"""
    html += footer_html()
    os.makedirs(f"{out_dir}/nutrition", exist_ok=True)
    with open(f"{out_dir}/nutrition/{slug}.html", "w") as f:
        f.write(html)


def generate_storage_page(item, out_dir):
    slug = slugify(item['name'])
    url = f"{BASE_URL}/storage/{slug}.html"
    
    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": f"How Long Does {item['name']} Last? Storage Guide",
        "description": f"How long does {item['name']} last in the fridge, freezer, and pantry? Complete food safety guide with expert storage tips.",
        "url": url,
        "author": {"@type": "Organization", "name": "NutriGuide"},
        "datePublished": "2025-01-01"
    }

    tips_html = "".join(f"<li>{tip}</li>" for tip in item['tips'])
    related_storage = [s for s in STORAGE_DATA if s['name'] != item['name']][:5]
    related_html = "".join(f'<li><a href="/nutrition-guide/storage/{slugify(s["name"])}.html">{s["emoji"]} {s["name"]}</a></li>' for s in related_storage)

    fridge_class = "safe" if "-" in str(item['fridge_days']) else "moderate"
    
    html = head_html(
        f"How Long Does {item['name']} Last? Fridge, Freezer & Pantry Storage Guide | NutriGuide",
        f"How long does {item['name']} last? Fridge: {item['fridge_days']} days. Freezer: {item['freezer_days']} days. Pantry: {item['pantry']}. Expert food safety tips and storage advice.",
        url, schema
    )
    html += header_html()
    html += nav_html("Storage")
    html += f"""<div class="breadcrumb"><a href="/nutrition-guide/">Home</a> › <a href="/nutrition-guide/storage/">Storage Guides</a> › {item['name']}</div>"""
    html += f"""
<main>
  <div class="content-with-sidebar">
    <article>
      <div class="article-header">
        <div style="font-size:4rem;margin-bottom:.5rem">{item['emoji']}</div>
        <h1>How Long Does {item['name']} Last?</h1>
        <p class="article-intro">Complete food storage guide for {item['name']} — refrigerator, freezer, and pantry shelf life with expert safety tips.</p>
      </div>

      {ad_unit()}

      <h2>⏱ Storage Times at a Glance</h2>
      <div class="storage-grid">
        <div class="storage-card">
          <div class="storage-icon">❄️</div>
          <div class="storage-method">Refrigerator</div>
          <div class="storage-days {fridge_class}">{item['fridge_days']} days</div>
          <div style="font-size:.75rem;color:#718096;margin-top:.3rem">at 40°F (4°C)</div>
        </div>
        <div class="storage-card">
          <div class="storage-icon">🧊</div>
          <div class="storage-method">Freezer</div>
          <div class="storage-days safe">{item['freezer_days']} days</div>
          <div style="font-size:.75rem;color:#718096;margin-top:.3rem">at 0°F (-18°C)</div>
        </div>
        <div class="storage-card">
          <div class="storage-icon">🗄️</div>
          <div class="storage-method">Pantry/Counter</div>
          <div class="storage-days moderate">{item['pantry']}</div>
          <div style="font-size:.75rem;color:#718096;margin-top:.3rem">room temperature</div>
        </div>
      </div>

      <h2>💡 Expert Storage Tips</h2>
      <ul>{tips_html}</ul>

      {ad_unit()}

      <h2>⚠️ Signs {item['name']} Has Gone Bad</h2>
      <div style="background:#fff5f5;border-left:4px solid #E94560;padding:1rem;border-radius:0 8px 8px 0;margin:1rem 0;">
        <strong>Discard immediately if you notice:</strong>
        <ul style="margin-top:.5rem">
          <li>Unusual or off/sour smell</li>
          <li>Visible mold growth (exceptions: hard cheeses)</li>
          <li>Significant color changes</li>
          <li>Slimy or unusual texture</li>
          <li>Any signs of pest activity</li>
        </ul>
        <p style="margin-top:.5rem;font-size:.9rem"><strong>Remember:</strong> When in doubt, throw it out. Food poisoning is never worth the risk.</p>
      </div>

      <h2>🌡️ Temperature Guidelines</h2>
      <table class="nutrition-table">
        <thead><tr><th>Storage Method</th><th>Temperature</th><th>Notes</th></tr></thead>
        <tbody>
          <tr><td>Refrigerator</td><td class="nut-medium">40°F or below (4°C)</td><td>Use a fridge thermometer to verify</td></tr>
          <tr><td>Freezer</td><td class="nut-high">0°F (-18°C)</td><td>Food is safe indefinitely when frozen</td></tr>
          <tr><td>Danger Zone</td><td class="nut-low" style="color:#c53030">40°F – 140°F</td><td>Bacteria double every 20 min</td></tr>
        </tbody>
      </table>

      <!-- AMAZON_AFFILIATE_LINK -->
      <div style="background:#f0fff4;border:1px solid #9ae6b4;border-radius:10px;padding:1.2rem;margin:1.5rem 0;">
        <strong>🛒 Recommended:</strong> A quality airtight food storage container dramatically extends the life of {item['name']} in the fridge.
      </div>
    </article>

    <aside class="sidebar">
      <div class="sidebar-widget">
        <h3>Quick Reference</h3>
        <ul>
          <li>🧊 Fridge: <strong>{item['fridge_days']} days</strong></li>
          <li>❄️ Freezer: <strong>{item['freezer_days']} days</strong></li>
          <li>🗄️ Pantry: <strong>{item['pantry']}</strong></li>
        </ul>
      </div>
      <div class="sidebar-widget">
        <h3>More Storage Guides</h3>
        <ul>{related_html}</ul>
      </div>
      {ad_unit()}
    </aside>
  </div>
</main>
"""
    html += footer_html()
    os.makedirs(f"{out_dir}/storage", exist_ok=True)
    with open(f"{out_dir}/storage/{slug}.html", "w") as f:
        f.write(html)


def generate_index_page(items, section, out_dir, title, emoji, desc):
    url = f"{BASE_URL}/{section}/"
    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": desc,
        "url": url
    }
    html = head_html(f"{title} | NutriGuide", desc, url, schema)
    html += header_html()
    html += nav_html(title.split()[0] if section != "storage" else "Storage")
    html += f"""<div class="breadcrumb"><a href="/nutrition-guide/">Home</a> › {title}</div>"""
    html += f"""
<main>
  <div style="text-align:center;padding:2.5rem 0 1.5rem;">
    <div style="font-size:3rem">{emoji}</div>
    <h1 style="font-size:2rem;color:#0F3460;margin:.5rem 0">{title}</h1>
    <p style="color:#718096;max-width:600px;margin:0 auto">{desc}</p>
  </div>
  {ad_unit()}
  <div class="cards-grid">"""

    for item in items:
        if section == "recipes":
            slug = slugify(item['name'])
            html += f"""
    <a href="/nutrition-guide/recipes/{slug}.html" class="card-link">
      <div class="card">
        <div class="card-img">{item['emoji']}</div>
        <div class="card-body">
          <div class="card-category">Recipe</div>
          <h3>{item['name']}</h3>
          <p>{item['desc'][:90]}...</p>
          <div class="card-meta">
            <span>⏱ {item['time']}m</span>
            <span>💪 {item['protein']}g protein</span>
            <span>🔥 {item['cals']} cal</span>
          </div>
        </div>
      </div>
    </a>"""
        elif section == "nutrition":
            slug = slugify(item['name'])
            html += f"""
    <a href="/nutrition-guide/nutrition/{slug}.html" class="card-link">
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,#0F9B8E,#0F3460)">{item['emoji']}</div>
        <div class="card-body">
          <div class="card-category">Nutrition Facts</div>
          <h3>{item['name']}</h3>
          <p>{item['highlight'][:90]}...</p>
          <div class="card-meta">
            <span>🔥 {item['cals']} cal</span>
            <span>💪 {item['protein']}g</span>
            <span>📊 {item['serving']}</span>
          </div>
        </div>
      </div>
    </a>"""
        else:
            slug = slugify(item['name'])
            html += f"""
    <a href="/nutrition-guide/storage/{slug}.html" class="card-link">
      <div class="card">
        <div class="card-img" style="background:linear-gradient(135deg,#E94560,#0F3460)">{item['emoji']}</div>
        <div class="card-body">
          <div class="card-category">{item['category']}</div>
          <h3>How Long Does {item['name']} Last?</h3>
          <div class="card-meta" style="margin-top:.5rem">
            <span>🧊 Fridge: {item['fridge_days']}d</span>
            <span>❄️ Freezer: {item['freezer_days']}d</span>
          </div>
        </div>
      </div>
    </a>"""

    html += f"""
  </div>
  {ad_unit()}
</main>"""
    html += footer_html()
    os.makedirs(f"{out_dir}/{section}", exist_ok=True)
    with open(f"{out_dir}/{section}/index.html", "w") as f:
        f.write(html)
    print(f"✓ {section}/index.html")


def generate_tools_page(out_dir):
    url = f"{BASE_URL}/tools/"
    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "TDEE & Macro Calculator",
        "description": "Free TDEE calculator and macro calculator to determine your daily calorie needs and optimal macros for your fitness goals.",
        "url": url,
        "applicationCategory": "HealthApplication",
        "operatingSystem": "Any",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
    }
    html = head_html(
        "Free TDEE Calculator & Macro Calculator | NutriGuide",
        "Calculate your Total Daily Energy Expenditure (TDEE) and optimal macros for free. Find out how many calories and macros you need to lose weight, build muscle, or maintain.",
        url, schema
    )
    html += header_html()
    html += nav_html("Tools")
    html += f'<div class="breadcrumb"><a href="/nutrition-guide/">Home</a> › Nutrition Tools</div>'
    html += f"""
<main>
  <div style="text-align:center;padding:2rem 0 1rem;">
    <h1 style="font-size:2rem;color:#0F3460">🧮 Free TDEE & Macro Calculator</h1>
    <p style="color:#718096">Calculate your Total Daily Energy Expenditure and find your ideal macros for your fitness goals.</p>
  </div>

  {ad_unit()}

  <div class="calculator">
    <h2>Step 1: Your Stats</h2>
    <div class="form-group">
      <label>Sex</label>
      <select id="sex">
        <option value="male">Male</option>
        <option value="female">Female</option>
      </select>
    </div>
    <div class="form-group">
      <label>Age (years)</label>
      <input type="number" id="age" placeholder="e.g. 28" min="15" max="80">
    </div>
    <div class="form-group">
      <label>Weight (lbs)</label>
      <input type="number" id="weight" placeholder="e.g. 165">
    </div>
    <div class="form-group">
      <label>Height (inches)</label>
      <input type="number" id="height" placeholder="e.g. 70 (5'10&quot;)">
    </div>
    <div class="form-group">
      <label>Activity Level</label>
      <select id="activity">
        <option value="1.2">Sedentary (desk job, little/no exercise)</option>
        <option value="1.375">Lightly Active (light exercise 1-3x/week)</option>
        <option value="1.55" selected>Moderately Active (moderate exercise 3-5x/week)</option>
        <option value="1.725">Very Active (hard exercise 6-7x/week)</option>
        <option value="1.9">Extra Active (physical job or 2x daily training)</option>
      </select>
    </div>
    <div class="form-group">
      <label>Goal</label>
      <select id="goal">
        <option value="cut">Lose Weight (cut 20% calories)</option>
        <option value="maintain" selected>Maintain Weight</option>
        <option value="bulk">Build Muscle (add 15% calories)</option>
      </select>
    </div>
    <button class="btn btn-primary" onclick="calculate()" style="width:100%;font-size:1.1rem">Calculate My Macros →</button>

    <div id="results" class="result-box">
      <div class="result-label">Your Daily Calorie Target</div>
      <div class="result-main" id="calories">—</div>
      <div class="result-label" style="margin-top:.25rem">calories per day</div>
      <div style="margin-top:1rem;opacity:.8;font-size:.85rem">TDEE: <span id="tdee">—</span> cal/day</div>
      <div class="macro-grid" style="margin-top:1.5rem">
        <div class="macro-item">
          <div class="macro-val" id="protein-g">—g</div>
          <div class="macro-name">Protein</div>
        </div>
        <div class="macro-item">
          <div class="macro-val" id="carbs-g">—g</div>
          <div class="macro-name">Carbs</div>
        </div>
        <div class="macro-item">
          <div class="macro-val" id="fat-g">—g</div>
          <div class="macro-name">Fat</div>
        </div>
      </div>
      <p style="margin-top:1rem;font-size:.8rem;opacity:.7">Based on Mifflin-St Jeor formula. Adjust based on results over 2-4 weeks.</p>
    </div>
  </div>

  {ad_unit()}

  <div class="section" style="max-width:800px;margin:2rem auto;">
    <h2 class="section-title">Understanding Your TDEE</h2>
    <p>Your <strong>Total Daily Energy Expenditure (TDEE)</strong> is the total number of calories your body burns in a day, accounting for your basal metabolic rate (BMR) and activity level.</p>
    
    <h3>What is BMR?</h3>
    <p>Basal Metabolic Rate is the energy your body needs just to stay alive — breathing, circulation, cell production. It accounts for about 60-70% of your TDEE.</p>
    
    <h3>How Are Macros Calculated?</h3>
    <p>Our calculator uses research-backed macro ratios:</p>
    <ul>
      <li><strong>Protein:</strong> 0.8-1.2g per lb of body weight (supports muscle preservation)</li>
      <li><strong>Fat:</strong> 25-30% of total calories (supports hormones and brain health)</li>
      <li><strong>Carbohydrates:</strong> Remaining calories after protein and fat (primary energy source)</li>
    </ul>

    <h3>Tips for Hitting Your Macros</h3>
    <ul>
      <li>Weigh your food with a kitchen scale for accuracy</li>
      <li>Use a tracking app like MyFitnessPal or Cronometer</li>
      <li>Adjust calories based on real-world results every 2 weeks</li>
      <li>Prioritize protein — it's the most important macro</li>
      <li>Don't stress about hitting macros perfectly — within 10% is fine</li>
    </ul>
  </div>

  <!-- AMAZON_AFFILIATE_LINK -->
  <div style="background:#f8f9fa;border-radius:12px;padding:1.5rem;text-align:center;margin:2rem auto;max-width:600px;">
    <strong>🛒 Level Up Your Tracking</strong>
    <p style="margin:.5rem 0;color:#718096;font-size:.9rem">A food scale is the #1 tool for accurate macro tracking. Highly recommended!</p>
  </div>

  <script>
  function calculate() {{
    const sex = document.getElementById('sex').value;
    const age = parseFloat(document.getElementById('age').value);
    const weight = parseFloat(document.getElementById('weight').value);
    const height = parseFloat(document.getElementById('height').value);
    const activity = parseFloat(document.getElementById('activity').value);
    const goal = document.getElementById('goal').value;

    if (!age || !weight || !height) {{
      alert('Please fill in all fields!');
      return;
    }}

    // Convert to metric
    const weightKg = weight * 0.453592;
    const heightCm = height * 2.54;

    // Mifflin-St Jeor BMR
    let bmr;
    if (sex === 'male') {{
      bmr = 10 * weightKg + 6.25 * heightCm - 5 * age + 5;
    }} else {{
      bmr = 10 * weightKg + 6.25 * heightCm - 5 * age - 161;
    }}

    const tdee = Math.round(bmr * activity);
    let targetCals;

    if (goal === 'cut') targetCals = Math.round(tdee * 0.80);
    else if (goal === 'bulk') targetCals = Math.round(tdee * 1.15);
    else targetCals = tdee;

    // Macros
    const proteinG = Math.round(weight * 0.9); // 0.9g per lb
    const fatG = Math.round(targetCals * 0.27 / 9);
    const carbsG = Math.round((targetCals - proteinG * 4 - fatG * 9) / 4);

    document.getElementById('tdee').textContent = tdee;
    document.getElementById('calories').textContent = targetCals;
    document.getElementById('protein-g').textContent = proteinG + 'g';
    document.getElementById('carbs-g').textContent = Math.max(0, carbsG) + 'g';
    document.getElementById('fat-g').textContent = fatG + 'g';

    const results = document.getElementById('results');
    results.classList.add('show');
    results.scrollIntoView({{behavior: 'smooth', block: 'nearest'}});
  }}
  </script>
</main>
"""
    html += footer_html()
    os.makedirs(f"{out_dir}/tools", exist_ok=True)
    with open(f"{out_dir}/tools/index.html", "w") as f:
        f.write(html)
    print("✓ tools/index.html")


def generate_sitemap(out_dir):
    urls = [
        f"{BASE_URL}/",
        f"{BASE_URL}/recipes/",
        f"{BASE_URL}/nutrition/",
        f"{BASE_URL}/storage/",
        f"{BASE_URL}/tools/",
    ]
    for r in RECIPES:
        urls.append(f"{BASE_URL}/recipes/{slugify(r['name'])}.html")
    for n in NUTRITION_DATA:
        urls.append(f"{BASE_URL}/nutrition/{slugify(n['name'])}.html")
    for s in STORAGE_DATA:
        urls.append(f"{BASE_URL}/storage/{slugify(s['name'])}.html")
    
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for url in urls:
        xml += f'  <url>\n    <loc>{url}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n'
    xml += '</urlset>'
    
    with open(f"{out_dir}/sitemap.xml", "w") as f:
        f.write(xml)
    print(f"✓ sitemap.xml ({len(urls)} URLs)")


def generate_robots(out_dir):
    with open(f"{out_dir}/robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")
    print("✓ robots.txt")


def generate_404(out_dir):
    html = head_html("Page Not Found | NutriGuide", "Page not found.", f"{BASE_URL}/404.html")
    html += header_html()
    html += nav_html()
    html += """
<main style="text-align:center;padding:4rem 1rem;">
  <div style="font-size:5rem">🥗</div>
  <h1 style="font-size:3rem;color:#0F3460;margin:1rem 0">404</h1>
  <p style="font-size:1.2rem;color:#718096;margin-bottom:2rem">Oops! This page seems to have gone bad like expired milk.</p>
  <a href="/nutrition-guide/" class="btn btn-primary">Back to Home →</a>
</main>"""
    html += footer_html()
    with open(f"{out_dir}/404.html", "w") as f:
        f.write(html)
    print("✓ 404.html")


# ─── MAIN ────────────────────────────────────────────────────────────────────

def main():
    out_dir = "/tmp/nutrition-site"
    os.makedirs(f"{out_dir}/assets", exist_ok=True)

    # Write CSS
    with open(f"{out_dir}/assets/style.css", "w") as f:
        f.write(GLOBAL_CSS)
    print("✓ assets/style.css")

    # Homepage
    generate_homepage(out_dir)

    # Recipe pages
    for recipe in RECIPES:
        generate_recipe_page(recipe, out_dir)
    print(f"✓ {len(RECIPES)} recipe pages")

    # Nutrition pages
    for food in NUTRITION_DATA:
        generate_nutrition_page(food, out_dir)
    print(f"✓ {len(NUTRITION_DATA)} nutrition pages")

    # Storage pages
    for item in STORAGE_DATA:
        generate_storage_page(item, out_dir)
    print(f"✓ {len(STORAGE_DATA)} storage pages")

    # Index pages
    generate_index_page(RECIPES, "recipes", out_dir, "Healthy Recipes", "🍽️", "Browse 50+ healthy, protein-rich recipes with full nutrition info, step-by-step instructions, and meal prep tips.")
    generate_index_page(NUTRITION_DATA, "nutrition", out_dir, "Nutrition Facts", "📊", "Complete nutrition facts for 80+ foods — calories, protein, carbs, fat, vitamins, minerals, and health benefits.")
    generate_index_page(STORAGE_DATA, "storage", out_dir, "Food Storage Guides", "❄️", "How long does every food last? Complete fridge, freezer, and pantry storage times for 40+ foods.")

    # Tools page
    generate_tools_page(out_dir)

    # SEO files
    generate_sitemap(out_dir)
    generate_robots(out_dir)
    generate_404(out_dir)

    total = 1 + len(RECIPES) + len(NUTRITION_DATA) + len(STORAGE_DATA) + 4 + 3 + 1
    print(f"\n🎉 Done! Generated {total} total files")
    print(f"   Recipes: {len(RECIPES)}")
    print(f"   Nutrition: {len(NUTRITION_DATA)}")
    print(f"   Storage: {len(STORAGE_DATA)}")

if __name__ == "__main__":
    main()
