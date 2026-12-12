import os
from flask import Flask,request,redirect

app = Flask(__name__)

# CENTRAL BOARD - Everyone sees same list!
PRODUCTS = []
PRODUCTS.append({"name": "Kamau", "item": "10 bags Maize", "price": "4200", "phone": "0712345678", "location": "Eldoret"})

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form.get('name')
        item = request.form.get('item')
        price = request.form.get('price')
        phone = request.form.get('phone')
        location = request.form.get('location')
        if name and item and price:
            PRODUCTS.insert(0, {"name": name, "item": item, "price": price, "phone": phone, "location": location})
        return redirect('/')

    products_html = ""
    for p in PRODUCTS:
        products_html += f"""
        <div style="background:#fff3e0;padding:12px;border-radius:12px;margin-top:10px">
          <b>📦 {p['item']}</b><br>
          💰 KES {p['price']} | 📍 {p['location']}<br>
          👨‍🌾 Seller: {p['name']}<br>
          <a href="tel:{p['phone']}" style="display:block;background:#2e7d32;color:white;text-align:center;padding:10px;border-radius:10px;text-decoration:none;margin-top:8px;font-weight:bold">📞 Call {p['phone']}</a>
        </div>
        """

    return f"""
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ShambaSmart Marketplace</title>
    <style>
    body{{font-family:Arial;background:#e8f5e9;padding:12px;margin:0}}
    .header{{background:#2e7d32;color:white;padding:22px;border-radius:18px;text-align:center}}
    .card{{background:white;padding:16px;border-radius:18px;margin-top:14px}}
    input{{width:100%;padding:11px;border-radius:10px;border:1px solid #ccc;margin-top:8px;font-size:15px}}
    .btn{{background:#ff9800;color:white;border:none;padding:13px;width:100%;border-radius:12px;font-size:15px;font-weight:bold;cursor:pointer;margin-top:8px}}
    </style></head><body>
    <div style="text-align:center"><b>🌱 ShambaSmart</b></div>
    <div class="header"><h2>🌱 ShambaSmart</h2><p>Marketplace - Buy & Sell Together</p><h1>☀️ 24°C - Sunny</h1></div>
    <div class="card">
      <h3>🛒 Sell Your Product</h3>
      <form method="POST">
        <input name="name" placeholder="Your Name e.g. Dullu" required>
        <input name="item" placeholder="What are you selling? e.g. 10 bags Maize" required>
        <input name="price" placeholder="Price KES e.g. 4200" required>
        <input name="phone" placeholder="Your Phone e.g. 0712..." required>
        <input name="location" placeholder="Your Location e.g. Eldoret" required>
        <button class="btn" type="submit">Post For All Buyers To See</button>
      </form>
    </div>
    <div class="card">
      <h3>🛍️ Products From All Farmers ({len(PRODUCTS)})</h3>
      {products_html}
    </div>
    <div class="card">
      <h3>💰 Market Prices Today</h3>
      <p>🌽 Maize (90kg) - <b>KES 4,200</b></p>
      <p>🥛 Milk (1L) - <b>KES 55</b></p>
      <p>🥬 Sukuma - <b>KES 40</b></p>
    </div>
    <p style="text-align:center;color:#777;font-size:13px">ShambaSmart v4 • Marketplace</p>
    </body></html>
    """

if __name__ == '__main__':
    port = int(os.environ.get("port", 5000))
    app.run(host='0.0.0.0', port=port)
