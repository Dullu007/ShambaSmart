from flask import Flask, request, redirect
import base64, urllib.request, json

app = Flask(__name__)
PRODUCTS = [{"id":1,"name":"Kamau","item":"10 bags Maize","price":"4200","phone":"0712345678","location":"Eldoret","photo":""}]
next_id = 2

def get_weather():
    try:
        url="https://api.open-meteo.com/v1/forecast?latitude=0.28&longitude=34.75&current=temperature_2m,weather_code"
        data=json.loads(urllib.request.urlopen(url,timeout=3).read())
        return f"{round(data['current']['temperature_2m'])}°C"
    except:
        return "24°C"

@app.route('/', methods=['GET','POST'])
def home():
    global next_id
    lang = request.args.get('lang','en')
    q = request.args.get('q','').lower()
    pred = ""
    if request.method=='POST':
        if request.form.get('predict'):
            crop=request.form.get('crop'); county=request.form.get('county')
            prices={"Maize":4200,"Beans":8500,"Milk":55,"Sukuma":40,"Potatoes":3200}
            base=prices.get(crop,3000)
            pred=f"<div class='card' style='background:#fff3e0'><b>🔮 {crop} in {county}:</b> Predicted KES {base:,} - {int(base*1.15):,} next week 📈</div>"
        else:
            photo=""
            f=request.files.get('photo')
            if f and f.filename:
                photo="data:image/jpeg;base64,"+base64.b64encode(f.read()).decode()
            PRODUCTS.insert(0,{"id":next_id,"name":request.form.get('name'),"item":request.form.get('item'),"price":request.form.get('price'),"phone":request.form.get('phone'),"location":request.form.get('location'),"photo":photo})
            next_id+=1
            return redirect('/?lang='+lang)
    t = {"hello":"Hello, Farmer 👋","sell":"Sell Your Product","market":"Market Prices"} if lang=='en' else {"hello":"Jambo, Mkulima 👋","sell":"Uza Bidhaa Yako","market":"Bei za Soko"}
    items=""
    for p in PRODUCTS:
        if q and q not in (p['item']+p['location']).lower(): continue
        img=f"<img src='{p['photo']}' style='width:100%;border-radius:12px'>" if p['photo'] else ""
        wa=p['phone'][1:] if p['phone'].startswith('0') else p['phone']
        items+=f"""<div style="background:#fff3e0;padding:12px;border-radius:12px;margin-top:10px">{img}<b>📦 {p['item']}</b><br>💰 KES {p['price']} | 📍 {p['location']}<br>👨‍🌾 {p['name']}
        <a href="tel:{p['phone']}" style="display:block;background:#2e7d32;color:white;text-align:center;padding:10px;border-radius:10px;text-decoration:none;margin-top:8px;font-weight:bold">📞 Call {p['phone']}</a>
        <a href="https://wa.me/254{wa}?text=Hello, I saw your {p['item']} on AgriNova" target="_blank" style="display:block;background:#25D366;color:white;text-align:center;padding:10px;border-radius:10px;text-decoration:none;margin-top:8px;font-weight:bold">💬 WhatsApp Seller</a>
        <a href="/delete/{p['id']}?lang={lang}" style="display:block;color:red;text-align:center;margin-top:8px">🗑️ Delete / Sold</a></div>"""
    return f"""<html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>AgriNova</title>
    <style>body{{font-family:Arial;background:#f4f8f4;padding:12px;margin:0;padding-bottom:80px}}.card{{background:white;padding:16px;border-radius:18px;margin-top:14px;box-shadow:0 2px 8px #0001}}input,select{{width:100%;padding:11px;border-radius:10px;border:1px solid #ccc;margin-top:8px;box-sizing:border-box}}.btn{{background:#ff9800;color:white;border:none;padding:13px;width:100%;border-radius:12px;font-weight:bold;margin-top:8px}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.box{{background:#e8f5e9;padding:14px;border-radius:14px;text-align:center}}.nav{{position:fixed;bottom:0;left:0;right:0;background:white;display:flex;justify-content:space-around;padding:12px;border-top:1px solid #ddd;font-size:12px;text-align:center}}</style></head><body>
    <div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:22px">🌿 Agri<span style="color:#7cb342">Nova</span></b><a href="/?lang={'sw' if lang=='en' else 'en'}" style="background:#2e7d32;color:white;padding:8px 14px;border-radius:20px;text-decoration:none;font-weight:bold">SW / EN</a></div>
    <h2>{t['hello']}</h2><p style="color:#666">Here's what's happening on your farm today.</p>
    <div class="card" style="background:linear-gradient(135deg,#a5d6a7,#fff9c4)"><b>📍 Kakamega, Kenya</b><h1>{get_weather()} ☀️</h1><p>Sunny • Good day for farming</p></div>
    <div class="card"><h3>Your Farm Overview</h3><div class="grid"><div class="box">🌽<br><b>4</b><br>Crops</div><div class="box">🐄<br><b>12</b><br>Livestock</div><div class="box">✅<br><b>3</b><br>Tasks Today</div><div class="box">💸<br><b>KSh 8,450</b><br>Expenses</div></div></div>
    <div class="card"><h3>🌱 Crop Health</h3><p>Maize - Field A</p><div style="background:#ddd;border-radius:10px"><div style="width:78%;background:#43a047;color:white;padding:6px;border-radius:10px">78% Healthy</div></div><p>🐛 Pest & Disease Check: No major risk</p></div>
    <div class="card"><h3>📈 {t['market']}</h3><p>🌽 Maize (90kg) <b style="float:right">KSh 4,200 <span style="color:green">▲</span></b></p><p>🫘 Beans (90kg) <b style="float:right">KSh 8,500 <span style="color:green">▲</span></b></p><p>🥛 Milk (1L) <b style="float:right">KSh 55 <span style="color:red">▼</span></b></p></div>
    <div class="card"><h3>🔮 Price Predictor</h3><form method="POST"><select name="crop"><option>Maize</option><option>Beans</option><option>Milk</option><option>Sukuma</option><option>Potatoes</option></select><select name="county"><option>Kakamega</option><option>Eldoret</option><option>Nakuru</option><option>Nairobi</option><option>Kisumu</option></select><button class="btn" name="predict" value="1">Predict Price</button></form></div>
    {pred}
    <div class="card"><h3>💰 Finance</h3><h2>KSh 24,560</h2><p>🟢 Maize Sale +KSh 12,000</p><p>🔴 Fertilizer -KSh 3,500</p></div>
    <div class="card"><h3>🛒 {t['sell']}</h3><form method="POST" enctype="multipart/form-data"><input name="name" placeholder="Your Name" required><input name="item" placeholder="e.g. 10 bags Maize" required><input name="price" placeholder="Price KES" required><input name="phone" placeholder="0712..." required><input name="location" placeholder="Location e.g. Kakamega" required><input type="file" name="photo" accept="image/*"><button class="btn">Post For All Buyers</button></form></div>
    <div class="card"><h3>🛍️ Marketplace ({len(PRODUCTS)})</h3><form><input type="hidden" name="lang" value="{lang}"><input name="q" placeholder="🔍 Search maize, Kakamega..."><button class="btn">Search</button></form>{items}</div>
    <div class="nav"><div>🏠<br>Home</div><div>🌱<br>Crops</div><div style="background:#43a047;color:white;width:44px;height:44px;border-radius:50%;font-size:24px;line-height:44px">+</div><div>📈<br>Market</div><div>👤<br>Profile</div></div>
    </body></html>"""

@app.route('/delete/<int:pid>')
def delete(pid):
    global PRODUCTS
    PRODUCTS=[p for p in PRODUCTS if p['id']!=pid]
    return redirect('/?lang='+request.args.get('lang','en'))

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000)
