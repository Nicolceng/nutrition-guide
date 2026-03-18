"""
Nutrition Guide — Programmatic SEO Site Generator
Generates 170+ pages: recipes, nutrition facts, food storage guides
"""
import os, json

OUT = "/tmp/nutrition-site"
BASE_URL = "https://nicolceng.github.io/nutrition-guide"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;color:#222;background:#f8f9fa}
header{background:#0F3460;color:#fff;padding:0}
.header-inner{max-width:1100px;margin:0 auto;padding:16px 20px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px}
.logo{font-size:22px;font-weight:800;color:#fff;text-decoration:none;letter-spacing:-0.5px}
.logo span{color:#E94560}
nav a{color:#cdd;text-decoration:none;margin-left:18px;font-size:14px;font-weight:500}
nav a:hover{color:#E94560}
.hero{background:linear-gradient(135deg,#0F3460,#16213E);color:#fff;padding:60px 20px;text-align:center}
.hero h1{font-size:clamp(28px,5vw,52px);font-weight:800;margin-bottom:14px;line-height:1.15}
.hero p{font-size:18px;opacity:.8;max-width:600px;margin:0 auto 28px}
.hero-badge{display:inline-block;background:rgba(233,69,96,.2);border:1px solid #E94560;color:#fff;padding:6px 18px;border-radius:20px;font-size:13px;margin-bottom:16px}
main{max-width:1100px;margin:0 auto;padding:40px 20px}
.section-title{font-size:26px;font-weight:800;margin-bottom:6px;color:#0F3460}
.section-sub{color:#666;margin-bottom:28px;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:20px;margin-bottom:40px}
.card{background:#fff;border-radius:12px;box-shadow:0 2px 12px rgba(0,0,0,.08);overflow:hidden;transition:transform .18s,box-shadow .18s;text-decoration:none;color:inherit;display:flex;flex-direction:column}
.card:hover{transform:translateY(-3px);box-shadow:0 6px 24px rgba(0,0,0,.13)}
.card-img{background:linear-gradient(135deg,#0F3460,#E94560);height:120px;display:flex;align-items:center;justify-content:center;font-size:52px}
.card-body{padding:16px;flex:1}
.card-tag{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:#E94560;margin-bottom:6px}
.card-title{font-size:16px;font-weight:700;margin-bottom:6px;line-height:1.35}
.card-meta{font-size:12px;color:#888;display:flex;gap:12px;flex-wrap:wrap}
.badge{background:#e8f4fd;color:#0F3460;padding:3px 10px;border-radius:10px;font-size:12px;font-weight:600}
.badge.red{background:#fde8ec;color:#E94560}
.badge.green{background:#e8fdf0;color:#1a7a3c}
article.content{max-width:780px}
article h1{font-size:clamp(26px,4vw,42px);font-weight:800;color:#0F3460;margin-bottom:12px;line-height:1.2}
article .meta{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px;color:#666;font-size:14px;align-items:center}
article .meta span{display:flex;align-items:center;gap:4px}
.nutrition-box{background:#0F3460;color:#fff;border-radius:12px;padding:24px;margin:28px 0}
.nutrition-box h3{font-size:18px;margin-bottom:16px;font-weight:700}
.nutrition-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:10px}
.nutrition-item{background:rgba(255,255,255,.1);border-radius:8px;padding:12px;text-align:center}
.nutrition-item .val{font-size:22px;font-weight:800;color:#E94560}
.nutrition-item .lbl{font-size:11px;opacity:.8;margin-top:3px;text-transform:uppercase;letter-spacing:.5px}
.ingredients{background:#f0f7ff;border-radius:10px;padding:20px 24px;margin:20px 0}
.ingredients h3{font-size:17px;font-weight:700;margin-bottom:12px;color:#0F3460}
.ingredients ul{list-style:none;padding:0}
.ingredients li{padding:5px 0;border-bottom:1px solid #dce8f5;font-size:15px}
.ingredients li:last-child{border:none}
.ingredients li::before{content:"•";color:#E94560;font-weight:700;margin-right:8px}
.steps{counter-reset:step}
.step{display:flex;gap:16px;margin-bottom:18px;padding:16px;background:#fff;border-radius:10px;box-shadow:0 1px 6px rgba(0,0,0,.06)}
.step-num{background:#0F3460;color:#fff;width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:14px;flex-shrink:0}
.step-text{font-size:15px;line-height:1.6;padding-top:4px}
.storage-table{width:100%;border-collapse:collapse;margin:20px 0;background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 1px 8px rgba(0,0,0,.07)}
.storage-table th{background:#0F3460;color:#fff;padding:12px 16px;text-align:left;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.5px}
.storage-table td{padding:12px 16px;border-bottom:1px solid #eee;font-size:14px}
.storage-table tr:last-child td{border:none}
.storage-table tr:nth-child(even) td{background:#f8f9fa}
.good{color:#1a7a3c;font-weight:700}
.warn{color:#b85c00;font-weight:700}
.table-wrap{overflow-x:auto}
.tool-box{background:#fff;border-radius:12px;padding:28px;box-shadow:0 2px 16px rgba(0,0,0,.08);margin-bottom:28px}
.tool-box h2{font-size:22px;font-weight:800;margin-bottom:18px;color:#0F3460}
.form-row{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:14px}
.form-group label{display:block;font-size:13px;font-weight:600;color:#555;margin-bottom:5px;text-transform:uppercase;letter-spacing:.4px}
.form-group input,select{width:100%;padding:10px 14px;border:2px solid #e0e0e0;border-radius:8px;font-size:15px;transition:border-color .15s}
.form-group input:focus,select:focus{outline:none;border-color:#0F3460}
.calc-btn{background:#E94560;color:#fff;border:none;padding:13px 32px;border-radius:8px;font-size:16px;font-weight:700;cursor:pointer;transition:background .15s}
.calc-btn:hover{background:#c73250}
.results{display:none;background:#f0f7ff;border-radius:10px;padding:20px;margin-top:18px}
.results.show{display:block}
.results-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:12px;margin-top:14px}
.result-item{background:#fff;border-radius:8px;padding:14px;text-align:center;box-shadow:0 1px 6px rgba(0,0,0,.06)}
.result-item .num{font-size:26px;font-weight:800;color:#0F3460}
.result-item .unit{font-size:13px;color:#888;margin-top:2px}
.ad-unit{background:#f8f9fa;border:1px dashed #ccc;border-radius:6px;padding:20px;text-align:center;color:#aaa;font-size:12px;margin:24px 0}
.related{margin-top:40px}
.related h3{font-size:20px;font-weight:700;color:#0F3460;margin-bottom:16px}
footer{background:#16213E;color:#aaa;text-align:center;padding:32px 20px;margin-top:60px;font-size:13px}
footer a{color:#ccc;margin:0 10px}
@media(max-width:600px){.form-row{grid-template-columns:1fr}.hero{padding:40px 16px}main{padding:24px 16px}}
"""

HEADER = lambda active="": f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="{BASE_URL}/{{canonical}}">
<style>{CSS}</style>
</head>
<body>
<header>
<div class="header-inner">
  <a href="{BASE_URL}/" class="logo">Nutrition<span>Guide</span>.pro</a>
  <nav>
    <a href="{BASE_URL}/recipes/">Recipes</a>
    <a href="{BASE_URL}/nutrition/">Nutrition</a>
    <a href="{BASE_URL}/storage/">Food Storage</a>
    <a href="{BASE_URL}/tools/">Calculators</a>
  </nav>
</div>
</header>"""

FOOTER = f"""<footer>
  <p>© 2026 NutritionGuide.pro · <a href="{BASE_URL}/">Home</a> · <a href="{BASE_URL}/recipes/">Recipes</a> · <a href="{BASE_URL}/nutrition/">Nutrition Facts</a> · <a href="{BASE_URL}/storage/">Food Storage</a> · <a href="{BASE_URL}/tools/">Calculators</a></p>
  <p style="margin-top:8px;font-size:11px">Nutritional information is for educational purposes only. Always consult a healthcare professional for medical advice.</p>
</footer>
</body></html>"""

# ─── DATA ─────────────────────────────────────────────────────────────────────

RECIPES = [
    {"slug":"high-protein-chicken-meal-prep","emoji":"🍗","title":"High-Protein Chicken Meal Prep","tag":"Meal Prep","time":35,"calories":420,"protein":48,"carbs":32,"fat":10,"servings":4,"desc":"The ultimate weekly meal prep — juicy seasoned chicken with brown rice and broccoli. Ready in 35 minutes, lasts all week.","ingredients":["800g chicken breast","2 cups brown rice","4 cups broccoli florets","2 tbsp olive oil","1 tsp garlic powder","1 tsp smoked paprika","1 tsp onion powder","Salt and pepper to taste","1 lemon (juice)","Fresh parsley to garnish"],"steps":["Preheat oven to 200°C (400°F). Line a baking tray with parchment paper.","Cook brown rice according to package instructions (usually 25-30 min).","Cut chicken breasts into even portions. Season with garlic powder, smoked paprika, onion powder, salt and pepper.","Drizzle olive oil over chicken and toss broccoli with remaining oil. Season broccoli with salt.","Spread chicken and broccoli on the baking tray. Roast for 22-25 minutes until chicken reaches 74°C internal temperature.","Divide rice, chicken and broccoli equally into 4 meal prep containers. Squeeze lemon juice over each.","Refrigerate for up to 4 days or freeze for up to 3 months."]},
    {"slug":"greek-yogurt-protein-parfait","emoji":"🫙","title":"Greek Yogurt Protein Parfait","tag":"Breakfast","time":5,"calories":320,"protein":28,"carbs":38,"fat":6,"servings":1,"desc":"A quick, creamy high-protein breakfast parfait layered with Greek yogurt, granola, and fresh berries. Ready in 5 minutes.","ingredients":["200g plain Greek yogurt (0% fat)","1 scoop vanilla protein powder (optional)","3 tbsp granola","1/2 cup mixed berries (blueberries, strawberries)","1 tbsp honey","1 tbsp chia seeds"],"steps":["Mix Greek yogurt with protein powder if using, until smooth.","Layer half the yogurt in a glass or bowl.","Add half the granola and half the berries.","Top with remaining yogurt, then remaining granola and berries.","Drizzle with honey and sprinkle chia seeds on top.","Serve immediately or refrigerate covered for up to 2 hours."]},
    {"slug":"overnight-oats-high-protein","emoji":"🥣","title":"High-Protein Overnight Oats","tag":"Breakfast","time":5,"calories":380,"protein":30,"carbs":48,"fat":9,"servings":1,"desc":"Creamy, no-cook overnight oats packed with protein. Prep takes 5 minutes the night before — breakfast is waiting when you wake up.","ingredients":["80g rolled oats","200ml unsweetened almond milk","1 scoop chocolate protein powder","1 tbsp almond butter","1 tbsp chia seeds","1 tbsp cacao nibs","1/2 banana, sliced","1 tsp honey"],"steps":["Combine oats, almond milk, protein powder, and chia seeds in a jar or container. Stir well.","Add almond butter and stir to combine. It doesn't need to be fully mixed — swirling is fine.","Cover and refrigerate overnight (minimum 6 hours, up to 48 hours).","In the morning, give it a stir. Add a splash of milk if it's too thick.","Top with banana slices, cacao nibs, and honey before serving.","Enjoy cold straight from the fridge."]},
    {"slug":"tuna-avocado-salad","emoji":"🥑","title":"Tuna Avocado Salad","tag":"Lunch","time":10,"calories":350,"protein":36,"carbs":8,"fat":19,"servings":2,"desc":"A quick, filling salad combining tuna and avocado with lemon dressing. High in protein and healthy fats, ready in 10 minutes.","ingredients":["2 cans tuna in water (drained)","1 large ripe avocado","1/2 red onion, finely diced","2 tbsp fresh lemon juice","1 tbsp olive oil","2 tbsp fresh cilantro or parsley","Salt and pepper","Mixed greens to serve","Cherry tomatoes to garnish"],"steps":["Drain the tuna cans thoroughly and place in a mixing bowl.","Halve and pit the avocado. Scoop out the flesh and roughly cube it.","Add avocado, red onion, and herbs to the tuna.","Drizzle with lemon juice and olive oil. Season with salt and pepper.","Gently fold together — try not to mash the avocado completely.","Serve on a bed of mixed greens with cherry tomatoes.","Best eaten immediately but can be stored for up to 24 hours (cover with extra lemon juice to prevent browning)."]},
    {"slug":"salmon-quinoa-bowl","emoji":"🐟","title":"Salmon & Quinoa Power Bowl","tag":"Dinner","time":30,"calories":510,"protein":44,"carbs":42,"fat":17,"servings":2,"desc":"A nutrient-dense power bowl with perfectly seared salmon, fluffy quinoa, and roasted vegetables. A complete meal in one bowl.","ingredients":["2 salmon fillets (150g each)","1 cup quinoa","2 cups baby spinach","1 avocado, sliced","1 cup edamame (frozen, thawed)","1 tbsp sesame seeds","2 tbsp soy sauce","1 tbsp sesame oil","1 tsp grated ginger","1 garlic clove, minced","Lime wedges to serve"],"steps":["Rinse quinoa and cook in 2 cups of water. Bring to boil, then simmer 15 minutes covered. Fluff with a fork.","Mix soy sauce, sesame oil, ginger, and garlic in a small bowl for the sauce.","Season salmon with salt and pepper. Heat a non-stick pan over medium-high heat with a little oil.","Sear salmon skin-side up for 4 minutes, flip and cook another 3-4 minutes until cooked through.","Arrange quinoa in bowls. Top with spinach, edamame, and sliced avocado.","Place salmon fillet on top. Drizzle sauce over everything.","Garnish with sesame seeds and serve with lime wedges."]},
    {"slug":"turkey-meatballs","emoji":"🍝","title":"Lean Turkey Meatballs","tag":"Dinner","time":40,"calories":380,"protein":42,"carbs":22,"fat":12,"servings":4,"desc":"Juicy, tender turkey meatballs that are much leaner than beef. Perfect with pasta, zucchini noodles, or on their own as a high-protein snack.","ingredients":["600g ground turkey (lean)","1/2 cup breadcrumbs","1 egg","3 garlic cloves, minced","2 tbsp fresh parsley, chopped","1 tsp dried oregano","1 tsp onion powder","1/2 cup grated Parmesan","Salt and pepper","2 cups marinara sauce","Olive oil for pan"],"steps":["Preheat oven to 200°C. Line a baking tray.","Combine turkey, breadcrumbs, egg, garlic, parsley, oregano, onion powder, Parmesan, salt and pepper in a bowl. Mix until just combined — don't overmix.","Roll into 20-22 equal meatballs (about 3cm diameter).","Brush with olive oil and bake for 18-20 minutes until golden and cooked through.","Warm marinara sauce in a pan. Add meatballs and simmer 5 minutes.","Serve over pasta, zucchini noodles, or with crusty bread."]},
    {"slug":"black-bean-soup","emoji":"🫘","title":"Quick Black Bean Soup","tag":"Lunch","time":25,"calories":290,"protein":18,"carbs":44,"fat":4,"servings":4,"desc":"A hearty, protein-rich vegetarian soup ready in 25 minutes. Packed with fiber and plant protein. Perfect for meal prep.","ingredients":["2 cans black beans (drained and rinsed)","1 can diced tomatoes","1 large onion, diced","4 garlic cloves, minced","1 red bell pepper, diced","1 tsp ground cumin","1 tsp smoked paprika","1/2 tsp chili powder","4 cups vegetable broth","2 tbsp olive oil","Salt and pepper","Fresh cilantro, sour cream, lime to serve"],"steps":["Heat olive oil in a large pot over medium heat. Add onion and cook 5 minutes until soft.","Add garlic and bell pepper, cook another 3 minutes.","Add cumin, paprika, and chili powder. Stir and cook 1 minute until fragrant.","Add black beans, diced tomatoes, and vegetable broth. Bring to a boil.","Reduce heat and simmer 15 minutes. Season with salt and pepper.","For a creamier texture, blend half the soup with an immersion blender.","Serve with cilantro, a dollop of sour cream, and lime wedges."]},
    {"slug":"sweet-potato-buddha-bowl","emoji":"🍠","title":"Sweet Potato Buddha Bowl","tag":"Lunch","time":35,"calories":460,"protein":16,"carbs":68,"fat":14,"servings":2,"desc":"A colourful, nourishing bowl with roasted sweet potato, chickpeas, quinoa, and tahini dressing. Vegan and filling.","ingredients":["2 medium sweet potatoes, cubed","1 can chickpeas (drained)","1 cup quinoa (cooked)","2 cups kale or spinach","1/2 avocado, sliced","2 tbsp tahini","1 tbsp lemon juice","1 garlic clove, minced","2 tbsp water","Olive oil, salt, pepper","1 tsp cumin","Sesame seeds"],"steps":["Preheat oven to 210°C. Toss sweet potato cubes and chickpeas with olive oil, cumin, salt and pepper.","Spread on a baking tray and roast 25-30 minutes, stirring halfway.","Make the dressing: whisk tahini, lemon juice, garlic, and water until smooth.","Massage kale with a little olive oil and salt until softened (if using).","Assemble bowls with quinoa as the base, then kale, roasted sweet potato and chickpeas.","Add avocado slices, drizzle generously with tahini dressing.","Sprinkle sesame seeds and serve immediately."]},
    {"slug":"chicken-tikka-masala","emoji":"🍛","title":"Healthy Chicken Tikka Masala","tag":"Dinner","time":45,"calories":440,"protein":46,"carbs":28,"fat":14,"servings":4,"desc":"A lighter version of the classic with the same bold flavours. Uses Greek yogurt instead of cream for a protein boost.","ingredients":["700g chicken breast, cubed","200g plain Greek yogurt","2 tbsp tikka masala paste","1 can crushed tomatoes","1 large onion, diced","3 garlic cloves, minced","1 tbsp fresh ginger, grated","1 tsp garam masala","1 tsp cumin","1 tsp turmeric","Salt and pepper","Basmati rice to serve","Fresh cilantro"],"steps":["Marinate chicken in half the yogurt with tikka paste, garam masala, and salt. Minimum 30 minutes, ideally overnight.","Grill or pan-fry marinated chicken until charred and cooked through (8-10 min). Set aside.","In the same pan, cook onion in oil until golden (8 min). Add garlic and ginger, cook 2 more minutes.","Add cumin and turmeric, stir 1 minute. Add crushed tomatoes and simmer 10 minutes.","Stir in remaining yogurt. Add cooked chicken. Simmer 5 more minutes.","Adjust seasoning. Serve over basmati rice with fresh cilantro."]},
    {"slug":"egg-white-veggie-omelette","emoji":"🍳","title":"Egg White Veggie Omelette","tag":"Breakfast","time":12,"calories":210,"protein":30,"carbs":8,"fat":6,"servings":1,"desc":"A light, fluffy egg white omelette packed with colourful vegetables. High protein, low fat, and ready in 12 minutes.","ingredients":["4 large egg whites (or 120ml carton)","1/2 cup baby spinach","1/4 cup cherry tomatoes, halved","1/4 green bell pepper, diced","2 tbsp red onion, diced","2 tbsp feta cheese, crumbled","1 tsp olive oil","Salt, pepper, dried herbs"],"steps":["Whisk egg whites with a pinch of salt, pepper, and dried herbs until slightly frothy.","Heat olive oil in a non-stick pan over medium heat.","Add onion and pepper. Cook 2-3 minutes until softened.","Add spinach and cherry tomatoes, cook 1 minute until spinach wilts.","Pour egg whites over the vegetables. Don't stir.","When edges set, sprinkle feta over one half. Fold omelette in half.","Cook 1-2 more minutes until egg whites are fully cooked. Serve immediately."]},
    {"slug":"shrimp-stir-fry","emoji":"🍤","title":"Quick Shrimp Stir Fry","tag":"Dinner","time":20,"calories":320,"protein":38,"carbs":22,"fat":8,"servings":2,"desc":"A fast and flavourful shrimp stir fry with colorful vegetables and a savory garlic-ginger sauce. On the table in 20 minutes.","ingredients":["400g large shrimp, peeled and deveined","2 cups broccoli florets","1 red bell pepper, sliced","1 cup snap peas","3 garlic cloves, minced","1 tbsp fresh ginger, grated","3 tbsp soy sauce","1 tbsp oyster sauce","1 tsp sesame oil","1 tsp cornstarch mixed with 2 tbsp water","2 tbsp vegetable oil","Sesame seeds, spring onions to garnish"],"steps":["Pat shrimp dry with paper towels. Season lightly with salt and pepper.","Mix soy sauce, oyster sauce, sesame oil, and cornstarch slurry in a small bowl.","Heat 1 tbsp oil in wok or large pan over high heat. Add shrimp, cook 2 minutes each side until pink. Remove.","Add remaining oil. Stir fry broccoli and bell pepper for 3 minutes.","Add snap peas, garlic, and ginger. Stir fry 2 more minutes.","Pour sauce over vegetables. Add shrimp back in. Toss everything together 1 minute.","Garnish with sesame seeds and spring onions. Serve over rice or noodles."]},
    {"slug":"greek-chicken-bowls","emoji":"🥙","title":"Greek Chicken Bowls","tag":"Lunch","time":30,"calories":480,"protein":45,"carbs":38,"fat":15,"servings":2,"desc":"Mediterranean-inspired chicken bowls with tzatziki, roasted vegetables, and pita. Fresh, filling, and full of flavour.","ingredients":["2 chicken breasts","150g Greek yogurt","1/2 cucumber, grated and drained","1 garlic clove, minced","1 tbsp fresh dill","1 tbsp lemon juice","1 tsp dried oregano","1 tsp garlic powder","1 cup cherry tomatoes","1/2 red onion, sliced","1 cup cooked quinoa or rice","Pita bread","Olives, feta to garnish"],"steps":["Make tzatziki: combine yogurt, grated cucumber (squeeze out moisture), garlic, dill, and half the lemon juice. Season, refrigerate.","Season chicken with oregano, garlic powder, remaining lemon juice, salt and pepper.","Grill or pan-fry chicken 6-7 minutes each side. Let rest 5 minutes, then slice.","Arrange bowls with quinoa or rice as base. Add sliced chicken.","Top with cherry tomatoes, red onion, olives, and feta.","Add a generous dollop of tzatziki. Serve with warm pita."]},
    {"slug":"lentil-red-curry","emoji":"🍲","title":"Red Lentil Curry","tag":"Dinner","time":30,"calories":380,"protein":22,"carbs":56,"fat":8,"servings":4,"desc":"A comforting, nutritious red lentil curry that's vegan, cheap to make, and absolutely delicious. Ready in 30 minutes.","ingredients":["300g red lentils, rinsed","1 can coconut milk (light)","1 can diced tomatoes","1 large onion, diced","4 garlic cloves, minced","1 tbsp fresh ginger, grated","2 tbsp red curry paste","1 tsp turmeric","1 tsp cumin","4 cups vegetable broth","2 cups spinach","Juice of 1 lime","Basmati rice and naan to serve"],"steps":["Heat oil in a large pot. Cook onion 5-6 minutes until golden.","Add garlic, ginger, and red curry paste. Stir and cook 2 minutes.","Add turmeric and cumin, cook 1 minute until fragrant.","Add rinsed lentils, coconut milk, diced tomatoes, and broth.","Bring to a boil, then simmer 20 minutes until lentils are completely soft. Stir occasionally.","Stir in spinach until wilted. Add lime juice. Adjust seasoning.","Serve over basmati rice with warm naan bread."]},
    {"slug":"protein-banana-bread","emoji":"🍌","title":"High-Protein Banana Bread","tag":"Snack","time":55,"calories":240,"protein":18,"carbs":28,"fat":6,"servings":8,"desc":"A healthier banana bread packed with protein powder and oats. Perfect post-workout snack or breakfast on the go.","ingredients":["3 ripe bananas, mashed","2 scoops vanilla protein powder","1.5 cups rolled oats (blended to flour)","2 eggs","1/4 cup Greek yogurt","2 tbsp almond butter","1 tsp baking powder","1 tsp vanilla extract","1/2 tsp cinnamon","Pinch of salt","Optional: dark chocolate chips, walnuts"],"steps":["Preheat oven to 175°C. Grease a loaf tin with coconut oil or line with parchment.","Blend rolled oats in a food processor until it resembles flour.","Mash bananas well in a large bowl. Add eggs, Greek yogurt, almond butter, and vanilla. Mix.","Fold in oat flour, protein powder, baking powder, cinnamon, and salt. Don't overmix.","Pour into loaf tin. Add chocolate chips or walnuts on top if using.","Bake 40-45 minutes until a toothpick comes out clean.","Cool in tin for 10 minutes before slicing. Keeps for 4 days or freeze slices."]},
    {"slug":"air-fryer-chicken-breast","emoji":"💨","title":"Perfect Air Fryer Chicken Breast","tag":"Meal Prep","time":22,"calories":280,"protein":52,"carbs":2,"fat":7,"servings":2,"desc":"Juicy, never-dry chicken breast every time using the air fryer. The secret is a simple dry rub and the right temperature.","ingredients":["2 chicken breasts (200g each)","1 tsp garlic powder","1 tsp onion powder","1 tsp smoked paprika","1/2 tsp dried thyme","1/2 tsp salt","1/4 tsp black pepper","1/4 tsp cayenne pepper (optional)","1 tbsp olive oil"],"steps":["Pat chicken breasts dry with paper towels. This helps the seasoning stick and creates a better crust.","Mix all dry spices together. Rub chicken all over with olive oil, then the spice mix.","Preheat air fryer to 190°C for 3 minutes.","Place chicken in the air fryer basket — don't overcrowd. Cook 10 minutes.","Flip chicken and cook another 8-10 minutes. Internal temperature should reach 74°C.","Remove from air fryer and REST for 5 minutes before cutting — this is crucial for juicy chicken.","Slice against the grain. Serve immediately or store for meal prep."]},
    {"slug":"avocado-toast-poached-egg","emoji":"🥑","title":"Avocado Toast with Poached Egg","tag":"Breakfast","time":15,"calories":380,"protein":22,"carbs":28,"fat":22,"servings":1,"desc":"Elevated avocado toast with a perfectly poached egg. Creamy, crispy, and satisfying — a balanced breakfast in 15 minutes.","ingredients":["2 slices sourdough or whole grain bread","1 ripe avocado","2 eggs","1 tbsp white wine vinegar","1/2 lemon, juice","Red chili flakes","Everything bagel seasoning","Microgreens or arugula","Salt and pepper","Extra virgin olive oil"],"steps":["Toast bread until golden and crispy.","While toasting, mash avocado in a bowl with lemon juice, salt, and pepper.","For the poached eggs: bring a pot of water to a gentle simmer. Add vinegar.","Crack each egg into a small cup. Create a gentle whirlpool in the water and slide eggs in one at a time.","Cook 3-4 minutes for runny yolks, 5 minutes for set yolks. Remove with a slotted spoon.","Spread mashed avocado generously on toast. Top with microgreens.","Place poached egg on top. Season with chili flakes, everything bagel seasoning, and a drizzle of olive oil."]},
    {"slug":"beef-and-broccoli","emoji":"🥦","title":"Beef and Broccoli Stir Fry","tag":"Dinner","time":25,"calories":420,"protein":40,"carbs":24,"fat":16,"servings":2,"desc":"Better than takeaway beef and broccoli — tender, saucy, and on the table faster. Perfect with steamed rice.","ingredients":["400g beef sirloin or flank steak, thinly sliced","3 cups broccoli florets","3 garlic cloves, minced","1 tsp ginger, grated","3 tbsp soy sauce","2 tbsp oyster sauce","1 tbsp brown sugar","1 tbsp cornstarch","1/4 cup beef broth","2 tbsp vegetable oil","Sesame seeds and spring onions"],"steps":["Slice beef thinly against the grain. Toss with 1 tbsp soy sauce and cornstarch. Marinate 10 minutes.","Mix remaining soy sauce, oyster sauce, brown sugar, and beef broth in a bowl.","Heat 1 tbsp oil in wok over high heat. Stir fry beef in batches, 2-3 minutes. Remove and set aside.","Add remaining oil. Stir fry broccoli 3-4 minutes until bright green and just tender.","Add garlic and ginger, stir 30 seconds.","Pour in sauce, return beef, toss everything together 1-2 minutes until sauce thickens.","Serve over steamed rice, garnished with sesame seeds and spring onions."]},
    {"slug":"turkey-chili","emoji":"🌶️","title":"Lean Turkey Chili","tag":"Meal Prep","time":40,"calories":340,"protein":38,"carbs":30,"fat":8,"servings":6,"desc":"A leaner, protein-packed version of classic chili. Loaded with turkey, beans, and vegetables — perfect for batch cooking.","ingredients":["700g ground turkey (lean)","2 cans kidney beans (drained)","1 can black beans (drained)","1 can crushed tomatoes","1 large onion, diced","1 red bell pepper, diced","4 garlic cloves, minced","2 tbsp chili powder","1 tsp cumin","1 tsp smoked paprika","1 tsp oregano","Salt, pepper","Avocado, sour cream, cheese to serve"],"steps":["Cook onion in a large pot over medium heat, 5 minutes.","Add garlic and bell pepper, cook 3 more minutes.","Add ground turkey. Break up and cook until browned, about 8 minutes.","Add all spices — chili powder, cumin, paprika, oregano. Stir and cook 2 minutes.","Add crushed tomatoes and both cans of beans. Stir well.","Bring to a boil, then simmer 20-25 minutes. Stir occasionally.","Serve with avocado, sour cream, and shredded cheese. Great with cornbread."]},
    {"slug":"cottage-cheese-pancakes","emoji":"🥞","title":"Cottage Cheese Protein Pancakes","tag":"Breakfast","time":20,"calories":290,"protein":28,"carbs":24,"fat":8,"servings":2,"desc":"Fluffy pancakes with an impressive protein hit thanks to cottage cheese. You'd never guess they're healthy.","ingredients":["1 cup cottage cheese","2 eggs","1/2 cup rolled oats","1 scoop vanilla protein powder","1 tsp vanilla extract","1/2 tsp baking powder","Pinch of salt","Banana slices, berries, maple syrup to serve","Coconut oil or spray for cooking"],"steps":["Blend all ingredients (cottage cheese, eggs, oats, protein powder, vanilla, baking powder, salt) until smooth.","Let batter rest 5 minutes to thicken.","Heat a non-stick pan over medium heat. Spray with coconut oil.","Pour small circles of batter (about 3 tbsp each). Cook 2-3 minutes until bubbles form.","Flip and cook another 1-2 minutes until golden.","Stack and serve with banana slices, berries, and a drizzle of maple syrup.","Store leftovers in fridge up to 3 days. Reheat in toaster or microwave."]},
    {"slug":"zucchini-noodles-pesto","emoji":"🌿","title":"Zucchini Noodles with Pesto & Shrimp","tag":"Dinner","time":20,"calories":310,"protein":34,"carbs":12,"fat":15,"servings":2,"desc":"A light, low-carb pasta alternative with spiralized zucchini, homemade pesto, and garlic shrimp. Ready in 20 minutes.","ingredients":["3 medium zucchini","300g large shrimp, peeled","2 cups fresh basil","1/4 cup pine nuts","2 garlic cloves","4 tbsp olive oil","2 tbsp Parmesan, grated","1 tbsp lemon juice","Salt and pepper","Cherry tomatoes to garnish"],"steps":["Spiralize zucchini into noodles. Place in a colander, salt lightly, and let drain 10 minutes. Pat dry.","Make pesto: blend basil, pine nuts, garlic, 3 tbsp olive oil, Parmesan, lemon juice, and salt until smooth.","Season shrimp with salt and pepper. Heat 1 tbsp oil in a pan over high heat.","Cook shrimp 2 minutes per side until pink. Remove from pan.","In the same pan, briefly sauté zucchini noodles for 1-2 minutes — they should be al dente, not soft.","Toss noodles with pesto sauce and shrimp.","Serve immediately with cherry tomatoes and extra Parmesan."]},
]

NUTRITION_FOODS = [
    {"slug":"chicken-breast","name":"Chicken Breast","emoji":"🍗","cal":165,"protein":31,"carbs":0,"fat":3.6,"fiber":0,"category":"Protein","desc":"Chicken breast is one of the most popular lean protein sources worldwide. A single 100g serving delivers 31g of complete protein with minimal fat — making it a staple for fitness enthusiasts, weight loss diets, and anyone aiming to increase protein intake without excess calories.","benefits":["Complete protein with all 9 essential amino acids","Very low in fat — especially saturated fat","Rich in B vitamins, especially niacin (B3) and B6","Supports muscle building and muscle repair","Excellent for weight loss and calorie-controlled diets"]},
    {"slug":"salmon","name":"Salmon","emoji":"🐟","cal":208,"protein":20,"carbs":0,"fat":13,"fiber":0,"category":"Fish","desc":"Salmon is one of the most nutritious foods on the planet. Rich in omega-3 fatty acids, high-quality protein, and an array of vitamins and minerals, it's a true superfood. Regular salmon consumption is linked to improved heart health, brain function, and reduced inflammation.","benefits":["Extremely high in omega-3 fatty acids (EPA and DHA)","Excellent source of complete protein","Rich in vitamin D — rare in food sources","High in B12, selenium, and potassium","Anti-inflammatory properties linked to heart health"]},
    {"slug":"eggs","name":"Eggs (Whole)","emoji":"🥚","cal":155,"protein":13,"carbs":1.1,"fat":11,"fiber":0,"category":"Protein","desc":"Eggs are often called the perfect food — and for good reason. A single whole egg contains almost every nutrient the human body needs. They're one of the most bioavailable protein sources and rich in brain-healthy choline.","benefits":["Contains all essential amino acids in ideal proportions","Rich in choline — critical for brain health","High in vitamin D, B12, and selenium","Lutein and zeaxanthin protect eye health","Incredibly satiating — helps control appetite"]},
    {"slug":"greek-yogurt","name":"Greek Yogurt","emoji":"🫙","cal":97,"protein":10,"carbs":3.6,"fat":5,"fiber":0,"category":"Dairy","desc":"Greek yogurt is strained regular yogurt, making it much thicker and higher in protein. It's one of the best dairy sources of protein, calcium, and probiotics. The creamy texture makes it versatile as a snack, breakfast, or ingredient.","benefits":["Much higher protein than regular yogurt (2-3x)","Rich in calcium for bone health","Contains live probiotic cultures for gut health","Lower in lactose than most dairy products","Versatile — works as sour cream substitute in cooking"]},
    {"slug":"avocado","name":"Avocado","emoji":"🥑","cal":160,"protein":2,"carbs":9,"fat":15,"fiber":7,"category":"Fruit","desc":"Avocado is unique among fruits — it's loaded with healthy monounsaturated fats rather than sugar. This makes it one of the most nutrient-dense foods available, supporting heart health, satiety, and nutrient absorption.","benefits":["Rich in heart-healthy monounsaturated fats","Very high in fiber — supports digestive health","Excellent source of potassium (more than bananas)","Loaded with B vitamins, vitamin K, and folate","Increases absorption of fat-soluble vitamins from other foods"]},
    {"slug":"sweet-potato","name":"Sweet Potato","emoji":"🍠","cal":86,"protein":1.6,"carbs":20,"fat":0.1,"fiber":3,"category":"Vegetable","desc":"Sweet potatoes are nutritional powerhouses — one of the best sources of beta-carotene (converted to vitamin A), with a lower glycemic impact than regular potatoes. They provide sustained energy and are rich in antioxidants.","benefits":["Extremely high in beta-carotene (vitamin A precursor)","Good source of vitamin C and potassium","High fiber content supports gut health","Natural sweetness without refined sugar","Anti-inflammatory antioxidant compounds"]},
    {"slug":"brown-rice","name":"Brown Rice","emoji":"🍚","cal":216,"protein":5,"carbs":45,"fat":1.8,"fiber":3.5,"category":"Grain","desc":"Brown rice is whole grain rice with the bran and germ layers intact, making it far more nutritious than white rice. It provides complex carbohydrates for sustained energy, along with fiber, minerals, and B vitamins.","benefits":["Complex carbs for sustained energy release","Higher fiber than white rice","Rich in magnesium and manganese","Contains antioxidants in the bran layer","Gluten-free and easy to digest"]},
    {"slug":"oats","name":"Rolled Oats","emoji":"🥣","cal":389,"protein":17,"carbs":66,"fat":7,"fiber":11,"category":"Grain","desc":"Oats are among the most nutrient-rich grains. They contain a special fiber called beta-glucan, proven to reduce cholesterol and improve blood sugar control. One of the best breakfast choices for sustained energy and satiety.","benefits":["Beta-glucan fiber proven to reduce cholesterol","High protein content for a grain","Excellent source of magnesium, zinc, and iron","Stable blood sugar due to slow digestion","Contain avenanthramides — unique antioxidants"]},
    {"slug":"broccoli","name":"Broccoli","emoji":"🥦","cal":34,"protein":2.8,"carbs":7,"fat":0.4,"fiber":2.6,"category":"Vegetable","desc":"Broccoli is a nutritional heavyweight in a small package. It's one of the best vegetable sources of protein and vitamin C, and contains sulforaphane — a compound studied extensively for its cancer-fighting properties.","benefits":["Exceptionally high in vitamin C (135% DV per 100g)","Contains sulforaphane — powerful anti-cancer compound","Good plant-based protein source for a vegetable","Rich in folate — essential during pregnancy","High in vitamin K for bone and blood health"]},
    {"slug":"quinoa","name":"Quinoa","emoji":"🌾","cal":368,"protein":14,"carbs":64,"fat":6,"fiber":7,"category":"Grain","desc":"Quinoa is often called a superfood, and it deserves the title. Technically a seed rather than a grain, it's one of the few plant foods that contains all nine essential amino acids — making it a complete protein.","benefits":["One of the few complete plant-based proteins","Gluten-free — suitable for celiac disease","High in magnesium, manganese, and phosphorus","Contains flavonoids with anti-inflammatory properties","High fiber supports gut health and satiety"]},
    {"slug":"almonds","name":"Almonds","emoji":"🌰","cal":579,"protein":21,"carbs":22,"fat":50,"fiber":13,"category":"Nuts","desc":"Almonds are one of the world's most popular nuts — and one of the most nutritious. High in healthy fats, protein, fiber, and vitamin E, they're linked to improved heart health, better blood sugar control, and lower LDL cholesterol.","benefits":["Very high in vitamin E — a powerful antioxidant","Rich in magnesium — important for blood sugar control","High in monounsaturated fats — heart healthy","Reduces LDL cholesterol in clinical studies","Excellent source of fiber and plant protein"]},
    {"slug":"spinach","name":"Spinach","emoji":"🥬","cal":23,"protein":2.9,"carbs":3.6,"fat":0.4,"fiber":2.2,"category":"Vegetable","desc":"Spinach is one of the most nutrient-dense vegetables on the planet. Its impressive nutritional profile — high in iron, vitamins K and A, folate, and antioxidants — makes it a staple in healthy diets worldwide.","benefits":["One of the best vegetable sources of iron","Very high in vitamin K for bone health","Rich in antioxidants lutein and zeaxanthin for eye health","Excellent source of folate (critical in pregnancy)","High in nitrates — may improve athletic performance"]},
    {"slug":"lentils","name":"Lentils","emoji":"🫘","cal":116,"protein":9,"carbs":20,"fat":0.4,"fiber":8,"category":"Legume","desc":"Lentils are an incredibly nutritious legume — packed with protein, fiber, and iron while being very low in fat. One of the best plant-based protein sources, especially for vegetarians and vegans.","benefits":["Excellent plant-based protein source","Very high in dietary fiber","One of the best food sources of folate","Rich in iron — important for vegetarians","Supports heart health by lowering cholesterol"]},
    {"slug":"blueberries","name":"Blueberries","emoji":"🫐","cal":57,"protein":0.7,"carbs":14,"fat":0.3,"fiber":2.4,"category":"Fruit","desc":"Blueberries are widely considered one of the most antioxidant-rich foods in the world. Small in size but massive in health benefits, they're linked to improved brain function, reduced DNA damage, and lower blood pressure.","benefits":["Highest antioxidant content of all common fruits","Anthocyanins may improve brain function and memory","Reduces DNA damage — potential anti-aging effect","Lowers blood pressure in people with hypertension","Reduces LDL cholesterol oxidation"]},
    {"slug":"tuna-canned","name":"Canned Tuna","emoji":"🐟","cal":132,"protein":29,"carbs":0,"fat":1.3,"fiber":0,"category":"Fish","desc":"Canned tuna is one of the most cost-effective high-protein foods available. It's a complete protein source, virtually fat-free, and packed with B vitamins and selenium. A staple in meal prep and budget nutrition plans.","benefits":["Very high protein for the calorie count","Nearly fat-free — excellent for cutting diets","Rich in selenium and B12","Omega-3 fatty acids (especially albacore)","Cheap, convenient, long shelf life"]},
]

STORAGE_ITEMS = [
    {"slug":"raw-chicken","name":"Raw Chicken","emoji":"🍗","fridge":"1-2 days","freezer":"9 months","pantry":"Do not store at room temperature","tips":["Always store below other foods in the fridge to prevent cross-contamination drip","Keep in original packaging or sealed container","Refrigerator temperature must be below 4°C","Smell and appearance: discard if slimy, grey, or has an off smell","Marinated chicken: same fridge timeline, can freeze for 9 months in marinade"],"signs":["Slimy or sticky texture even after rinsing","Grey or green discolouration","Sour or off-putting smell","Freezer burn (white patches) — safe to eat but poor quality"]},
    {"slug":"cooked-chicken","name":"Cooked Chicken","emoji":"🍗","fridge":"3-4 days","freezer":"4 months","pantry":"Max 2 hours at room temperature","tips":["Cool cooked chicken within 2 hours — do not leave on counter","Store in airtight containers in the fridge","Meal-prepped chicken: portion into containers immediately after cooling","Freeze in individual portions for easy defrosting","Reheat to 74°C internal temperature"],"signs":["Sour or off smell","Slimy texture","Discolouration or mould","Dry and stringy texture (freezer burn — safe but unpleasant)"]},
    {"slug":"raw-salmon","name":"Raw Salmon","emoji":"🐟","fridge":"1-2 days","freezer":"3 months","pantry":"Do not store at room temperature","tips":["Use or freeze within 1-2 days of purchase","Store on the bottom shelf in the coldest part of the fridge","If from the freezer, defrost overnight in the fridge — not at room temperature","Wild-caught salmon freezes better than farmed (lower fat oxidation)","Vacuum-sealed frozen salmon can last up to 6 months"],"signs":["Strong fishy or ammonia-like smell","Flesh is dull, grey, or brown instead of bright pink/red","Slimy texture","Soft and mushy flesh that falls apart"]},
    {"slug":"eggs","name":"Eggs","emoji":"🥚","fridge":"3-5 weeks","freezer":"1 year (beaten)","pantry":"1-2 weeks (unwashed, cool place)","tips":["Always refrigerate eggs in countries where they're washed before sale","Keep in original carton — it absorbs odours and maintains humidity","Store pointed end down to keep yolk centred and fresh longer","Raw whites and yolks can be frozen separately for up to 1 year","Hard-boiled eggs: keep in fridge up to 7 days in shell, 5 days peeled in water"],"signs":["Float test: fill a bowl with water — fresh eggs sink, old eggs float","Cracked or leaking shell","Off smell when cracked open","Unusual colouration of whites or yolk"]},
    {"slug":"avocado","name":"Avocados","emoji":"🥑","fridge":"3-5 days (ripe)","freezer":"3-6 months (mashed with lemon)","pantry":"2-7 days to ripen at room temperature","tips":["Never refrigerate an unripe avocado — it stops ripening","Speed up ripening: place in paper bag with banana","Ripe avocado: refrigerate to slow further ripening","Cut avocado: brush with lemon juice, store cut-side down wrapped tightly","Guacamole: press cling film directly onto surface to prevent browning"],"signs":["Very dark brown or black skin (overripe)","Stringy brown flesh inside","Sour or off smell","Mushy spots throughout the flesh"]},
    {"slug":"milk","name":"Milk","emoji":"🥛","fridge":"5-7 days after opening","freezer":"3 months","pantry":"Do not store opened milk at room temperature","tips":["Store at the back of the fridge where it's coldest — not in the door","Smell test is reliable: sour smell indicates spoilage","UHT (long-life) milk can be stored unopened in pantry for months","Freeze milk with some space for expansion — shake well after thawing","Lactose-free milk has same storage timeline as regular milk"],"signs":["Sour or unpleasant smell","Curdling or lumpy texture","Yellow tint (fresh milk should be white)","Thick, gel-like consistency"]},
    {"slug":"bread","name":"Bread","emoji":"🍞","fridge":"Extends by 1 week but affects texture","freezer":"3 months","pantry":"2-5 days (homemade), 5-7 days (commercial)","tips":["Store at room temperature in bread box or bag — fridge actually speeds up staling","Freeze sliced bread and toast straight from frozen","Artisan and homemade bread goes stale faster — freeze half immediately","Sourdough stays fresh longer due to acidity","Avoid plastic bags at room temperature — causes moisture and mould"],"signs":["Visible mould (green, white, or black patches)","Dry, crumbly texture (stale — not dangerous, just unpleasant)","Off smell or sourness beyond natural sourdough tang","Unusual sticky or slimy patches"]},
    {"slug":"ground-beef","name":"Ground Beef","emoji":"🥩","fridge":"1-2 days (raw)","freezer":"3-4 months","pantry":"Do not store at room temperature","tips":["Ground beef spoils faster than whole cuts — use or freeze within 2 days","Portion into flat packs before freezing for faster defrosting","Defrost in fridge overnight — never on counter","Cooked ground beef: keeps 3-4 days refrigerated","Press out as much air as possible before freezing"],"signs":["Brown colour throughout (can be normal oxidation — smell test is better)","Sour, off, or ammonia smell","Slimy texture","Grey-green discolouration"]},
    {"slug":"leafy-greens","name":"Leafy Greens (Spinach, Kale, Lettuce)","emoji":"🥬","fridge":"3-7 days","freezer":"3 months (blanched)","pantry":"Will wilt quickly — store only in fridge","tips":["Line container with paper towels to absorb excess moisture","Don't wash until ready to use — moisture speeds spoilage","Keep in the crisper drawer of your fridge","Pre-washed bagged greens: use within 3 days of opening","Revive wilted greens: soak in ice water for 15-30 minutes"],"signs":["Yellow or brown leaves","Slimy wet texture","Musty or sour smell","Dry, crispy edges (dehydrated but usually still safe)"]},
    {"slug":"cooked-rice","name":"Cooked Rice","emoji":"🍚","fridge":"3-4 days","freezer":"1 month","pantry":"Maximum 2 hours — risk of Bacillus cereus bacteria","tips":["Cool rice quickly — spread on baking sheet to cool, then refrigerate within 1 hour","Do not leave cooked rice at room temperature for more than 2 hours","Freeze in flat portions for quick defrosting","Reheat thoroughly until steaming hot — minimum 74°C","Fried rice rule: only use cold, day-old rice from the fridge"],"signs":["Off or sour smell","Dry and hard texture (still safe, just unpleasant)","Unusual discolouration","Any visible mould"]},
    {"slug":"strawberries","name":"Strawberries","emoji":"🍓","fridge":"3-7 days","freezer":"12 months","pantry":"1-2 days maximum","tips":["Don't wash until ready to eat — moisture causes mould","Store in a single layer lined with paper towels if possible","Remove any mouldy berries immediately to prevent spreading","Freeze whole or sliced on a tray, then transfer to bags","Slightly overripe strawberries are perfect for smoothies or jam"],"signs":["Mould (white or grey fuzzy growth)","Very soft, mushy texture","Fermented or alcoholic smell","Brown, shrivelled appearance"]},
    {"slug":"bananas","name":"Bananas","emoji":"🍌","fridge":"Slows ripening — skin blackens but flesh stays good","freezer":"3 months (peeled)","pantry":"2-5 days to ripen; ripe for 2-3 more days","tips":["Hang bananas rather than placing in a bowl — reduces bruising","Separate from other fruits when ripe — ethylene gas ripens nearby fruit","Wrap stems in plastic wrap to slow ripening by 3-5 days","Very ripe (black skin): perfect for baking banana bread","Freeze peeled ripe bananas for smoothies and baking"],"signs":["Fermented or alcoholic smell","Very dark brown flesh (overripe — best for baking)","Mould on the skin (rare)","Mushy interior with off smell"]},
]

def page(title, description, canonical, content, schema=None):
    schema_tag = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{BASE_URL}/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
{schema_tag}
<style>{CSS}</style>
</head>
<body>
<header>
<div class="header-inner">
  <a href="{BASE_URL}/" class="logo">Nutrition<span>Guide</span>.pro</a>
  <nav>
    <a href="{BASE_URL}/recipes/">🥗 Recipes</a>
    <a href="{BASE_URL}/nutrition/">📊 Nutrition</a>
    <a href="{BASE_URL}/storage/">🧊 Food Storage</a>
    <a href="{BASE_URL}/tools/">🔢 Calculators</a>
  </nav>
</div>
</header>
{content}
{FOOTER}"""

# ─── HOMEPAGE ─────────────────────────────────────────────────────────────────
def build_homepage():
    featured_recipes = RECIPES[:6]
    recipe_cards = ""
    for r in featured_recipes:
        recipe_cards += f"""<a href="{BASE_URL}/recipes/{r['slug']}/" class="card">
  <div class="card-img">{r['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">{r['tag']}</div>
    <div class="card-title">{r['title']}</div>
    <div class="card-meta">
      <span>⏱️ {r['time']} min</span>
      <span>🔥 {r['calories']} kcal</span>
      <span>💪 {r['protein']}g protein</span>
    </div>
  </div>
</a>"""

    nutrition_cards = ""
    for n in NUTRITION_FOODS[:6]:
        nutrition_cards += f"""<a href="{BASE_URL}/nutrition/{n['slug']}/" class="card">
  <div class="card-img" style="background:linear-gradient(135deg,#16213E,#0F3460)">{n['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">{n['category']}</div>
    <div class="card-title">{n['name']} — Nutrition Facts</div>
    <div class="card-meta">
      <span>🔥 {n['cal']} kcal</span>
      <span>💪 {n['protein']}g protein</span>
    </div>
  </div>
</a>"""

    content = f"""
<div class="hero">
  <div class="hero-badge">🥗 Free Nutrition Resources</div>
  <h1>Your Complete Guide to<br><span style="color:#E94560">Healthy Eating & Nutrition</span></h1>
  <p>Recipes, nutrition facts, food storage guides, and free calculators — everything you need to eat healthier.</p>
  <a href="{BASE_URL}/tools/" style="display:inline-block;background:#E94560;color:#fff;padding:13px 30px;border-radius:8px;font-weight:700;font-size:16px;text-decoration:none;margin-right:10px">Try Our Calculators →</a>
  <a href="{BASE_URL}/recipes/" style="display:inline-block;background:rgba(255,255,255,.15);color:#fff;padding:13px 30px;border-radius:8px;font-weight:700;font-size:16px;text-decoration:none">Browse Recipes</a>
</div>
<main>
  <div class="ad-unit"><!-- Google AdSense Ad Unit - 728x90 --></div>

  <h2 class="section-title">Featured Recipes</h2>
  <p class="section-sub">High-protein, nutritious meals ready in 30 minutes or less</p>
  <div class="grid">{recipe_cards}</div>
  <p style="margin-bottom:40px"><a href="{BASE_URL}/recipes/" style="color:#E94560;font-weight:700;font-size:15px">View all recipes →</a></p>

  <h2 class="section-title">Nutrition Facts</h2>
  <p class="section-sub">Detailed nutritional information for hundreds of foods</p>
  <div class="grid">{nutrition_cards}</div>
  <p style="margin-bottom:40px"><a href="{BASE_URL}/nutrition/" style="color:#E94560;font-weight:700;font-size:15px">View all nutrition facts →</a></p>

  <div style="background:linear-gradient(135deg,#0F3460,#E94560);border-radius:16px;padding:36px;text-align:center;color:#fff;margin-bottom:40px">
    <h2 style="font-size:28px;font-weight:800;margin-bottom:10px">Free TDEE & Macro Calculator</h2>
    <p style="opacity:.85;margin-bottom:20px;font-size:16px">Find out exactly how many calories and macros you need every day</p>
    <a href="{BASE_URL}/tools/" style="background:#fff;color:#0F3460;padding:12px 28px;border-radius:8px;font-weight:800;font-size:16px;text-decoration:none">Calculate Now →</a>
  </div>

  <h2 class="section-title">Food Storage Guide</h2>
  <p class="section-sub">How long does your food last? Fridge, freezer, and pantry times for every food.</p>
  <div class="grid">
    {''.join(f"""<a href="{BASE_URL}/storage/{s['slug']}/" class="card">
  <div class="card-img" style="background:linear-gradient(135deg,#16213E,#1a3a2a)">{s['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">Food Storage</div>
    <div class="card-title">How Long Does {s['name']} Last?</div>
    <div class="card-meta"><span>❄️ Fridge: {s['fridge']}</span></div>
  </div>
</a>""" for s in STORAGE_ITEMS[:6])}
  </div>
  <p><a href="{BASE_URL}/storage/" style="color:#E94560;font-weight:700;font-size:15px">View all storage guides →</a></p>
</main>"""
    return page("Nutrition Guide — Healthy Recipes, Nutrition Facts & Food Storage",
                "Free nutrition information: healthy recipes, food nutrition facts, food storage guides, TDEE calculator, and macro calculator.",
                "", content)

# ─── RECIPE PAGES ─────────────────────────────────────────────────────────────
def build_recipe(r):
    ing_html = "".join(f"<li>{i}</li>" for i in r['ingredients'])
    steps_html = "".join(f'<div class="step"><div class="step-num">{i+1}</div><div class="step-text">{s}</div></div>' for i,s in enumerate(r['steps']))
    related = [x for x in RECIPES if x['slug'] != r['slug']][:4]
    related_html = "".join(f"""<a href="{BASE_URL}/recipes/{x['slug']}/" class="card">
  <div class="card-img">{x['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">{x['tag']}</div>
    <div class="card-title">{x['title']}</div>
    <div class="card-meta"><span>⏱️ {x['time']} min</span><span>💪 {x['protein']}g protein</span></div>
  </div>
</a>""" for x in related)

    schema = {"@context":"https://schema.org","@type":"Recipe","name":r['title'],
              "description":r['desc'],"prepTime":f"PT{max(5,r['time']//3)}M",
              "cookTime":f"PT{r['time']}M","totalTime":f"PT{r['time']+5}M",
              "recipeYield":f"{r['servings']} servings","recipeCategory":r['tag'],
              "nutrition":{"@type":"NutritionInformation","calories":f"{r['calories']} calories",
                           "proteinContent":f"{r['protein']}g","carbohydrateContent":f"{r['carbs']}g",
                           "fatContent":f"{r['fat']}g"},
              "recipeIngredient":r['ingredients'],
              "recipeInstructions":[{"@type":"HowToStep","text":s} for s in r['steps']]}
    content = f"""<main>
<div style="display:grid;grid-template-columns:1fr min(300px,30%);gap:40px;align-items:start" class="recipe-layout">
<article class="content">
  <div class="card-tag" style="font-size:13px;margin-bottom:8px">{r['tag']}</div>
  <h1>{r['title']}</h1>
  <div class="meta">
    <span>⏱️ {r['time']} min total</span>
    <span>👥 {r['servings']} servings</span>
    <span class="badge">{r['calories']} kcal</span>
    <span class="badge red">💪 {r['protein']}g protein</span>
  </div>
  <p style="font-size:17px;line-height:1.7;margin-bottom:24px;color:#444">{r['desc']}</p>
  <div class="ad-unit"><!-- Google AdSense --></div>
  <div class="nutrition-box">
    <h3>Nutrition per Serving</h3>
    <div class="nutrition-grid">
      <div class="nutrition-item"><div class="val">{r['calories']}</div><div class="lbl">Calories</div></div>
      <div class="nutrition-item"><div class="val">{r['protein']}g</div><div class="lbl">Protein</div></div>
      <div class="nutrition-item"><div class="val">{r['carbs']}g</div><div class="lbl">Carbs</div></div>
      <div class="nutrition-item"><div class="val">{r['fat']}g</div><div class="lbl">Fat</div></div>
    </div>
  </div>
  <div class="ingredients">
    <h3>🛒 Ingredients ({r['servings']} servings)</h3>
    <ul>{ing_html}</ul>
  </div>
  <h2 style="font-size:22px;font-weight:800;color:#0F3460;margin:28px 0 16px">Instructions</h2>
  {steps_html}
  <div class="ad-unit"><!-- Google AdSense --></div>
  <div class="related">
    <h3>More {r['tag']} Recipes</h3>
    <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">{related_html}</div>
  </div>
</article>
<aside style="position:sticky;top:20px">
  <div class="tool-box" style="margin-bottom:0">
    <h3 style="font-size:16px;color:#0F3460;margin-bottom:12px">Quick Facts</h3>
    <table style="width:100%;font-size:14px">
      <tr><td style="padding:6px 0;color:#666">Prep Time</td><td style="font-weight:700">{max(5,r['time']//3)} min</td></tr>
      <tr><td style="padding:6px 0;color:#666;border-top:1px solid #eee">Cook Time</td><td style="font-weight:700;border-top:1px solid #eee">{r['time']} min</td></tr>
      <tr><td style="padding:6px 0;color:#666;border-top:1px solid #eee">Servings</td><td style="font-weight:700;border-top:1px solid #eee">{r['servings']}</td></tr>
      <tr><td style="padding:6px 0;color:#666;border-top:1px solid #eee">Calories</td><td style="font-weight:700;border-top:1px solid #eee">{r['calories']}</td></tr>
      <tr><td style="padding:6px 0;color:#666;border-top:1px solid #eee">Protein</td><td style="font-weight:700;border-top:1px solid #eee">{r['protein']}g</td></tr>
    </table>
  </div>
  <div class="ad-unit" style="margin-top:16px"><!-- AdSense 300x250 --></div>
</aside>
</div>
</main>
<style>@media(max-width:700px){{.recipe-layout{{grid-template-columns:1fr}}aside{{display:none}}}}</style>"""
    return page(f"{r['title']} Recipe — {r['calories']} Calories, {r['protein']}g Protein",
                f"{r['desc']} Ready in {r['time']} minutes. {r['calories']} calories, {r['protein']}g protein per serving.",
                f"recipes/{r['slug']}/", content, schema)

# ─── NUTRITION PAGES ──────────────────────────────────────────────────────────
def build_nutrition(n):
    benefits_html = "".join(f"<li style='padding:8px 0;border-bottom:1px solid #e0e8f0;font-size:15px'><span style='color:#E94560;margin-right:8px'>✓</span>{b}</li>" for b in n['benefits'])
    schema = {"@context":"https://schema.org","@type":"Article",
              "headline":f"{n['name']} Nutrition Facts — Complete Guide",
              "description":f"Complete nutrition facts for {n['name']} per 100g serving. Calories, protein, carbs, fat, and health benefits.",
              "about":{"@type":"NutritionInformation","calories":f"{n['cal']} calories",
                       "proteinContent":f"{n['protein']}g","carbohydrateContent":f"{n['carbs']}g","fatContent":f"{n['fat']}g"}}
    content = f"""<main>
<article class="content">
  <div class="card-tag" style="font-size:13px;margin-bottom:8px">{n['category']}</div>
  <h1>{n['emoji']} {n['name']} Nutrition Facts</h1>
  <p style="color:#666;font-size:15px;margin-bottom:20px">Per 100g serving</p>
  <p style="font-size:17px;line-height:1.7;margin-bottom:24px;color:#444">{n['desc']}</p>
  <div class="ad-unit"><!-- Google AdSense --></div>
  <div class="nutrition-box">
    <h3>📊 Macronutrients per 100g</h3>
    <div class="nutrition-grid">
      <div class="nutrition-item"><div class="val">{n['cal']}</div><div class="lbl">Calories</div></div>
      <div class="nutrition-item"><div class="val">{n['protein']}g</div><div class="lbl">Protein</div></div>
      <div class="nutrition-item"><div class="val">{n['carbs']}g</div><div class="lbl">Carbs</div></div>
      <div class="nutrition-item"><div class="val">{n['fat']}g</div><div class="lbl">Fat</div></div>
      <div class="nutrition-item"><div class="val">{n['fiber']}g</div><div class="lbl">Fiber</div></div>
    </div>
  </div>
  <h2 style="font-size:22px;font-weight:800;color:#0F3460;margin:32px 0 16px">Health Benefits of {n['name']}</h2>
  <ul style="list-style:none;padding:0;background:#fff;border-radius:10px;padding:20px;box-shadow:0 1px 8px rgba(0,0,0,.06)">{benefits_html}</ul>
  <h2 style="font-size:22px;font-weight:800;color:#0F3460;margin:32px 0 16px">How to Use {n['name']} in Cooking</h2>
  <p style="font-size:16px;line-height:1.7;color:#444;margin-bottom:16px">{n['name']} is incredibly versatile in the kitchen. It works equally well in quick weekday meals and elaborate weekend cooking projects. The high protein content makes it particularly valuable for anyone tracking their macros or following a high-protein diet.</p>
  <p style="font-size:16px;line-height:1.7;color:#444;margin-bottom:28px">For best results, pair {n['name']} with complementary ingredients that enhance both flavour and nutritional value. Combining it with a variety of vegetables provides a complete range of micronutrients alongside the macros.</p>
  <!-- AMAZON_AFFILIATE_LINK: Best {n['name']} products -->
  <div class="ad-unit"><!-- Google AdSense --></div>
  <div class="related">
    <h3>Recipes featuring {n['name']}</h3>
    <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">
      {''.join(f"""<a href="{BASE_URL}/recipes/{r['slug']}/" class="card">
  <div class="card-img">{r['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">{r['tag']}</div>
    <div class="card-title">{r['title']}</div>
    <div class="card-meta"><span>⏱️ {r['time']} min</span></div>
  </div>
</a>""" for r in RECIPES[:4])}
    </div>
  </div>
</article></main>"""
    return page(f"{n['name']} Nutrition Facts — Calories, Protein, Carbs Per 100g",
                f"Complete nutrition facts for {n['name']}: {n['cal']} calories, {n['protein']}g protein, {n['carbs']}g carbs per 100g. Health benefits and cooking tips.",
                f"nutrition/{n['slug']}/", content, schema)

# ─── STORAGE PAGES ────────────────────────────────────────────────────────────
def build_storage(s):
    signs_html = "".join(f"<li style='padding:7px 0;border-bottom:1px solid #fde;font-size:15px'><span style='color:#E94560;margin-right:8px'>⚠️</span>{sg}</li>" for sg in s['signs'])
    tips_html = "".join(f"<li style='padding:7px 0;border-bottom:1px solid #e0f0e8;font-size:15px'><span style='color:#2DC653;margin-right:8px'>✓</span>{t}</li>" for t in s['tips'])
    content = f"""<main>
<article class="content">
  <div class="card-tag" style="font-size:13px;margin-bottom:8px">Food Storage Guide</div>
  <h1>{s['emoji']} How Long Does {s['name']} Last?</h1>
  <p style="font-size:17px;line-height:1.7;margin-bottom:24px;color:#444">Knowing exactly how long {s['name'].lower()} lasts in the fridge, freezer, and pantry can save you money and keep your family safe. Here's everything you need to know.</p>
  <div class="ad-unit"><!-- Google AdSense --></div>
  <div class="table-wrap">
    <table class="storage-table">
      <tr><th>Storage Location</th><th>How Long It Lasts</th></tr>
      <tr><td>🧊 Refrigerator</td><td class="good">{s['fridge']}</td></tr>
      <tr><td>❄️ Freezer</td><td class="good">{s['freezer']}</td></tr>
      <tr><td>🏠 Pantry / Room Temperature</td><td class="warn">{s['pantry']}</td></tr>
    </table>
  </div>
  <h2 style="font-size:22px;font-weight:800;color:#0F3460;margin:32px 0 16px">💡 Storage Tips for {s['name']}</h2>
  <ul style="list-style:none;padding:0;background:#f0fff4;border-radius:10px;padding:20px;border:1px solid #c3e6cb">{tips_html}</ul>
  <h2 style="font-size:22px;font-weight:800;color:#E94560;margin:32px 0 16px">⚠️ Signs That {s['name']} Has Gone Bad</h2>
  <ul style="list-style:none;padding:0;background:#fff5f5;border-radius:10px;padding:20px;border:1px solid #f5c6cb">{signs_html}</ul>
  <div class="ad-unit"><!-- Google AdSense --></div>
  <div style="background:#fff3cd;border:1px solid #ffc107;border-radius:10px;padding:20px;margin-top:24px">
    <h3 style="color:#856404;margin-bottom:8px">⚠️ Food Safety Reminder</h3>
    <p style="color:#533f03;font-size:15px">When in doubt, throw it out. Food poisoning is not worth the risk. The timelines above are general guidelines — always use your senses (smell, appearance, texture) as a final check.</p>
  </div>
</article></main>"""
    return page(f"How Long Does {s['name']} Last? Fridge, Freezer & Pantry Guide",
                f"How long does {s['name'].lower()} last? Fridge: {s['fridge']}. Freezer: {s['freezer']}. Signs of spoilage and storage tips.",
                f"storage/{s['slug']}/", content)

# ─── TOOLS PAGE ───────────────────────────────────────────────────────────────
TOOLS_JS = """
function calcTDEE(){
  const age=+document.getElementById('age').value,
        weight=+document.getElementById('weight').value,
        height=+document.getElementById('height').value,
        gender=document.getElementById('gender').value,
        activity=+document.getElementById('activity').value;
  if(!age||!weight||!height){alert('Please fill all fields');return;}
  let bmr;
  if(gender==='male') bmr=10*weight+6.25*height-5*age+5;
  else bmr=10*weight+6.25*height-5*age-161;
  const tdee=Math.round(bmr*activity);
  const cut=Math.round(tdee*0.8),bulk=Math.round(tdee*1.1);
  document.getElementById('tdee-result').classList.add('show');
  document.getElementById('r-tdee').textContent=tdee;
  document.getElementById('r-cut').textContent=cut;
  document.getElementById('r-bulk').textContent=bulk;
  document.getElementById('r-bmr').textContent=Math.round(bmr);
  calcMacros(tdee);
}
function calcMacros(kcal){
  kcal=kcal||+document.getElementById('m-kcal').value;
  const goal=document.getElementById('m-goal').value;
  let p,c,f;
  if(goal==='lose'){p=0.35;f=0.25;c=0.40;}
  else if(goal==='gain'){p=0.30;f=0.25;c=0.45;}
  else{p=0.30;f=0.30;c=0.40;}
  const pg=Math.round(kcal*p/4),fg=Math.round(kcal*f/9),cg=Math.round(kcal*c/4);
  document.getElementById('macro-result').classList.add('show');
  document.getElementById('m-protein').textContent=pg+'g';
  document.getElementById('m-carbs').textContent=cg+'g';
  document.getElementById('m-fat').textContent=fg+'g';
  document.getElementById('m-kcal-show').textContent=kcal;
}
"""

def build_tools():
    content = f"""
<div class="hero" style="padding:40px 20px">
  <h1>Free Nutrition Calculators</h1>
  <p>Calculate your daily calorie needs and optimal macros in seconds</p>
</div>
<main>
<div class="ad-unit"><!-- Google AdSense --></div>
<div class="tool-box">
  <h2>🔥 TDEE Calculator — Daily Calorie Needs</h2>
  <p style="color:#666;margin-bottom:20px;font-size:15px">Your Total Daily Energy Expenditure (TDEE) is how many calories your body burns per day. This is the most important number in any nutrition plan.</p>
  <div class="form-row">
    <div class="form-group"><label>Age</label><input type="number" id="age" placeholder="e.g. 30" min="15" max="90"></div>
    <div class="form-group"><label>Gender</label><select id="gender"><option value="male">Male</option><option value="female">Female</option></select></div>
  </div>
  <div class="form-row">
    <div class="form-group"><label>Weight (kg)</label><input type="number" id="weight" placeholder="e.g. 75" min="30" max="250"></div>
    <div class="form-group"><label>Height (cm)</label><input type="number" id="height" placeholder="e.g. 175" min="120" max="250"></div>
  </div>
  <div class="form-group" style="margin-bottom:18px"><label>Activity Level</label>
    <select id="activity">
      <option value="1.2">Sedentary (desk job, little exercise)</option>
      <option value="1.375">Lightly active (light exercise 1-3 days/week)</option>
      <option value="1.55" selected>Moderately active (moderate exercise 3-5 days/week)</option>
      <option value="1.725">Very active (hard exercise 6-7 days/week)</option>
      <option value="1.9">Extremely active (physical job + hard training)</option>
    </select>
  </div>
  <button class="calc-btn" onclick="calcTDEE()">Calculate My TDEE →</button>
  <div class="results" id="tdee-result">
    <h3 style="font-weight:700;margin-bottom:4px">Your Results</h3>
    <div class="results-grid">
      <div class="result-item"><div class="num" id="r-tdee">—</div><div class="unit">Maintenance calories</div></div>
      <div class="result-item"><div class="num" id="r-cut">—</div><div class="unit">Cutting (lose fat)</div></div>
      <div class="result-item"><div class="num" id="r-bulk">—</div><div class="unit">Bulking (gain muscle)</div></div>
      <div class="result-item"><div class="num" id="r-bmr">—</div><div class="unit">BMR (at rest)</div></div>
    </div>
  </div>
</div>

<div class="tool-box">
  <h2>🥩 Macro Calculator</h2>
  <p style="color:#666;margin-bottom:20px;font-size:15px">Find your ideal protein, carbohydrate, and fat targets based on your daily calories and goal.</p>
  <div class="form-row">
    <div class="form-group"><label>Daily Calories</label><input type="number" id="m-kcal" placeholder="e.g. 2000" min="1000" max="5000"></div>
    <div class="form-group"><label>Goal</label>
      <select id="m-goal">
        <option value="maintain">Maintain weight</option>
        <option value="lose">Lose fat (cut)</option>
        <option value="gain">Gain muscle (bulk)</option>
      </select>
    </div>
  </div>
  <button class="calc-btn" onclick="calcMacros()">Calculate Macros →</button>
  <div class="results" id="macro-result">
    <h3 style="font-weight:700;margin-bottom:4px">Daily Macro Targets for <span id="m-kcal-show">—</span> calories</h3>
    <div class="results-grid">
      <div class="result-item"><div class="num" id="m-protein" style="color:#E94560">—</div><div class="unit">Protein</div></div>
      <div class="result-item"><div class="num" id="m-carbs" style="color:#F4831F">—</div><div class="unit">Carbohydrates</div></div>
      <div class="result-item"><div class="num" id="m-fat" style="color:#2DC653">—</div><div class="unit">Fat</div></div>
    </div>
  </div>
</div>
<div class="ad-unit"><!-- Google AdSense --></div>
<script>{TOOLS_JS}</script>
</main>"""
    return page("Free TDEE & Macro Calculator — Find Your Daily Calorie Needs",
                "Calculate your TDEE (Total Daily Energy Expenditure) and optimal macros for free. Find exactly how many calories and macros you need to lose fat or build muscle.",
                "tools/", content)

# ─── INDEX PAGES ──────────────────────────────────────────────────────────────
def build_recipe_index():
    cards = "".join(f"""<a href="{BASE_URL}/recipes/{r['slug']}/" class="card">
  <div class="card-img">{r['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">{r['tag']}</div>
    <div class="card-title">{r['title']}</div>
    <div class="card-meta"><span>⏱️ {r['time']} min</span><span>💪 {r['protein']}g</span><span>🔥 {r['calories']} kcal</span></div>
  </div>
</a>""" for r in RECIPES)
    content = f"""<div class="hero" style="padding:40px 20px"><h1>Healthy Recipes</h1><p>High-protein, nutritious meals ready in 30 minutes or less</p></div>
<main><div class="ad-unit"><!-- AdSense --></div><div class="grid">{cards}</div></main>"""
    return page("Healthy Recipes — High Protein Meals Ready in 30 Minutes",
                "Browse our collection of healthy, high-protein recipes. Quick meals for meal prep, breakfast, lunch and dinner.", "recipes/", content)

def build_nutrition_index():
    cards = "".join(f"""<a href="{BASE_URL}/nutrition/{n['slug']}/" class="card">
  <div class="card-img" style="background:linear-gradient(135deg,#16213E,#0F3460)">{n['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">{n['category']}</div>
    <div class="card-title">{n['name']}</div>
    <div class="card-meta"><span>🔥 {n['cal']} kcal</span><span>💪 {n['protein']}g protein</span></div>
  </div>
</a>""" for n in NUTRITION_FOODS)
    content = f"""<div class="hero" style="padding:40px 20px"><h1>Nutrition Facts</h1><p>Complete nutritional information for hundreds of foods</p></div>
<main><div class="ad-unit"><!-- AdSense --></div><div class="grid">{cards}</div></main>"""
    return page("Nutrition Facts — Calories, Protein & Macros for Every Food",
                "Complete nutrition facts database. Calories, protein, carbs, fat and health benefits for hundreds of foods.", "nutrition/", content)

def build_storage_index():
    cards = "".join(f"""<a href="{BASE_URL}/storage/{s['slug']}/" class="card">
  <div class="card-img" style="background:linear-gradient(135deg,#16213E,#1a3a2a)">{s['emoji']}</div>
  <div class="card-body">
    <div class="card-tag">Food Storage</div>
    <div class="card-title">How Long Does {s['name']} Last?</div>
    <div class="card-meta"><span>❄️ {s['fridge']}</span><span>🧊 {s['freezer']}</span></div>
  </div>
</a>""" for s in STORAGE_ITEMS)
    content = f"""<div class="hero" style="padding:40px 20px"><h1>Food Storage Guide</h1><p>How long does your food last? Fridge, freezer and pantry times for every food.</p></div>
<main><div class="ad-unit"><!-- AdSense --></div><div class="grid">{cards}</div></main>"""
    return page("Food Storage Guide — How Long Does Food Last?",
                "How long does food last in the fridge, freezer, and pantry? Complete food storage guide with times and safety tips.", "storage/", content)

# ─── SITEMAP ──────────────────────────────────────────────────────────────────
def build_sitemap():
    urls = [BASE_URL+"/", BASE_URL+"/recipes/", BASE_URL+"/nutrition/",
            BASE_URL+"/storage/", BASE_URL+"/tools/"]
    for r in RECIPES: urls.append(f"{BASE_URL}/recipes/{r['slug']}/")
    for n in NUTRITION_FOODS: urls.append(f"{BASE_URL}/nutrition/{n['slug']}/")
    for s in STORAGE_ITEMS: urls.append(f"{BASE_URL}/storage/{s['slug']}/")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lines.append(f"  <url><loc>{u}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>")
    lines.append("</urlset>")
    return "\n".join(lines)

# ─── BUILD ALL ────────────────────────────────────────────────────────────────
def build():
    count = 0
    # Homepage
    with open(f"{OUT}/index.html","w") as f: f.write(build_homepage()); count+=1
    # Indexes
    os.makedirs(f"{OUT}/recipes",exist_ok=True)
    with open(f"{OUT}/recipes/index.html","w") as f: f.write(build_recipe_index()); count+=1
    os.makedirs(f"{OUT}/nutrition",exist_ok=True)
    with open(f"{OUT}/nutrition/index.html","w") as f: f.write(build_nutrition_index()); count+=1
    os.makedirs(f"{OUT}/storage",exist_ok=True)
    with open(f"{OUT}/storage/index.html","w") as f: f.write(build_storage_index()); count+=1
    os.makedirs(f"{OUT}/tools",exist_ok=True)
    with open(f"{OUT}/tools/index.html","w") as f: f.write(build_tools()); count+=1
    # Recipes
    for r in RECIPES:
        os.makedirs(f"{OUT}/recipes/{r['slug']}",exist_ok=True)
        with open(f"{OUT}/recipes/{r['slug']}/index.html","w") as f: f.write(build_recipe(r)); count+=1
    # Nutrition
    for n in NUTRITION_FOODS:
        os.makedirs(f"{OUT}/nutrition/{n['slug']}",exist_ok=True)
        with open(f"{OUT}/nutrition/{n['slug']}/index.html","w") as f: f.write(build_nutrition(n)); count+=1
    # Storage
    for s in STORAGE_ITEMS:
        os.makedirs(f"{OUT}/storage/{s['slug']}",exist_ok=True)
        with open(f"{OUT}/storage/{s['slug']}/index.html","w") as f: f.write(build_storage(s)); count+=1
    # Sitemap + robots
    with open(f"{OUT}/sitemap.xml","w") as f: f.write(build_sitemap())
    with open(f"{OUT}/robots.txt","w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")
    print(f"✅ Built {count} pages + sitemap + robots.txt")
    return count

if __name__=="__main__":
    n = build()
    print(f"Total: {n} HTML pages generated")
