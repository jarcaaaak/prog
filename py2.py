from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

BASE = "https://www.thecocktaildb.com/api/json/v1/1"

def valid_name(name):
    if not name:
        return False
    name = name.strip()
    if len(name) < 3:
        return False
    if all(c.isupper() or c.isdigit() for c in name):
        return False
    return True

@app.route('/')
def home():
    r = requests.get(f"{BASE}/search.php?f=a")
    data = r.json()
    drinks = data.get("drinks", [])
    drinks = [d for d in drinks if d.get("strDrinkThumb") and valid_name(d.get("strDrink"))]

    return render_template_string("""
<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="UTF-8">
<title>Tomášov bar</title>
<style>
body{
    margin:0;
    font-family:sans-serif;
    background:#2a2a2a; /* tmavo sivé */
    color:white;
}
h1{text-align:center;padding:20px;}
.grid{
    display:flex;
    flex-wrap:wrap;
    justify-content:center;
}
.card{
    width:200px;
    margin:10px;
    background:#a0e0a0; /* svetlo zelené */
    border-radius:10px;
    text-align:center;
    transition:transform .2s;
}
.card:hover{transform:scale(1.05);}
.card img{width:100%;border-radius:10px;}
.card a{text-decoration:none;color:black;font-weight:600;display:block;padding:10px 0;}
</style>
</head>
<body>

<h1>Tomášov bar</h1>
<div class="grid">
    {% for d in drinks %}
        <div class="card">
            <a href="/drink/{{ d.idDrink }}">
                <img src="{{ d.strDrinkThumb }}" alt="{{ d.strDrink }}">
                {{ d.strDrink }}
            </a>
        </div>
    {% endfor %}
</div>

</body>
</html>
""", drinks=drinks)

@app.route('/drink/<id>')
def drink_detail(id):
    r = requests.get(f"{BASE}/lookup.php?i={id}")
    data = r.json().get("drinks", [])
    if not data:
        return "Drink nenájdený", 404

    d = data[0]
    ingredients = []
    for i in range(1, 16):
        ing = d.get(f"strIngredient{i}")
        measure = d.get(f"strMeasure{i}")
        if ing:
            ingredients.append(f"{measure.strip() if measure else ''} {ing}".strip())

    return render_template_string("""
<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="UTF-8">
<title>{{ d.strDrink }}</title>
<style>
body{
    margin:0;
    font-family:sans-serif;
    background:#2a2a2a;
    color:white;
    display:flex;
    flex-direction:column;
    align-items:center;
    justify-content:center;
    padding:40px;
    position:relative;
}
img{
    width:300px;
    border-radius:15px;
    animation:fadeIn 0.6s ease-out;
}
@keyframes fadeIn{
    from{opacity:0;transform:translateY(-20px);}
    to{opacity:1;transform:translateY(0);}
}
.content{max-width:600px;text-align:center;}
h1{margin-bottom:10px;}
ul{list-style:none;padding:0;}
li{margin:5px 0;}
p{margin-top:20px;line-height:1.5;}
.back-arrow{
    position:absolute;
    top:20px;
    left:20px; /* ľavý roh */
    color:white;
    font-size:24px;
    text-decoration:none;
    padding:8px 12px;
    border:2px solid white; /* rámček */
    border-radius:6px;
    transition:background .2s, color .2s;
}
.back-arrow:hover{
    background:white;
    color:#2a2a2a;
}
</style>
</head>
<body>

<a href="/" class="back-arrow">&larr; Späť</a>

<img src="{{ d.strDrinkThumb }}" alt="{{ d.strDrink }}">
<div class="content">
    <h1>{{ d.strDrink }}</h1>

    {% if ingredients %}
        <h2>Ingrediencie:</h2>
        <ul>
        {% for ing in ingredients %}
            <li>{{ ing }}</li>
        {% endfor %}
        </ul>
    {% endif %}

    {% if d.strInstructions %}
        <h2>Postup:</h2>
        <p>{{ d.strInstructions }}</p>
    {% endif %}
</div>

</body>
</html>
""", d=d, ingredients=ingredients)

if __name__ == "__main__":
    app.run(debug=True)