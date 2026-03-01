from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="UTF-8">
<title>DrinkAPI</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
body { margin:0; font-family:'Inter',sans-serif; background:#0f172a; color:white; }
.navbar { display:flex; justify-content:space-between; padding:20px 60px; background:#111827; }
.logo { font-weight:700; font-size:20px; }
.nav-links a { color:white; margin-left:20px; text-decoration:none; opacity:0.8; }
.nav-links a:hover { opacity:1; }
.hero { text-align:center; padding:100px 20px; }
.hero h1 { font-size:48px; margin-bottom:20px; }
.hero p { font-size:18px; opacity:0.8; }
.btn { display:inline-block; margin-top:30px; padding:14px 28px; background:#3b82f6; color:white; text-decoration:none; border-radius:8px; font-weight:600; }
.features { display:flex; justify-content:center; gap:30px; padding:60px 20px; }
.card { background:#1f2937; padding:30px; border-radius:12px; width:250px; text-align:center; }
footer { text-align:center; padding:20px; background:#111827; opacity:0.6; }
</style>
</head>
<body>

<nav class="navbar">
    <div class="logo">DrinkAPI</div>
    <div class="nav-links">
        <a href="/docs">Docs</a>
        <a href="/pricing">Pricing</a>
        <a href="/github">GitHub</a>
    </div>
</nav>

<section class="hero">
    <h1>Modern REST API for Drinks</h1>
    <p>Access thousands of cocktails and ingredients instantly.</p>
    <a href="/docs" class="btn">Get Started</a>
</section>

<section class="features">
    <div class="card">
        <h3>Fast</h3>
        <p>Optimized API responses with low latency.</p>
    </div>
    <div class="card">
        <h3>Simple</h3>
        <p>Easy-to-use endpoints and clear documentation.</p>
    </div>
    <div class="card">
        <h3>Reliable</h3>
        <p>Stable infrastructure and 99.9% uptime.</p>
    </div>
</section>

<footer>© 2026 DrinkAPI</footer>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/docs')
def docs():
    return "<h1>API Dokumentácia</h1><p>Tu bude dokumentácia API.</p><a href='/'>Späť</a>"

@app.route('/pricing')
def pricing():
    return "<h1>Cenník</h1><p>Free plan a Premium plan.</p><a href='/'>Späť</a>"

@app.route('/github')
def github():
    return "<h1>GitHub</h1><p>Tu môže byť odkaz na repozitár.</p><a href='/'>Späť</a>"

if __name__ == '__main__':
    app.run(debug=True)