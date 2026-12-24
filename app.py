# Nila Supermarket - Kalpaganur, Attur (Tk), Salem (Dt)
# Run:  python app.py
# Then open in browser:  http://127.0.0.1:8000
# Store orders page:     http://127.0.0.1:8000/store
# No pip install needed - only Python built-in libraries.

import json, os, random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

ORDERS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "orders.json")

PRODUCTS = [
    {"id":1,"img":"🍚","tamil":"பொன்னி அரிசி","name":"Ponni Rice 5kg","cat":"Grocery","price":349,"unit":"5 kg"},
    {"id":2,"img":"🫘","tamil":"துவரம் பருப்பு","name":"Toor Dal","cat":"Grocery","price":145,"unit":"1 kg"},
    {"id":3,"img":"🫗","tamil":"கடலை எண்ணெய்","name":"Groundnut Oil","cat":"Grocery","price":185,"unit":"1 L"},
    {"id":4,"img":"🍬","tamil":"சர்க்கரை","name":"Sugar","cat":"Grocery","price":46,"unit":"1 kg"},
    {"id":5,"img":"🌾","tamil":"கோதுமை மாவு","name":"Wheat Flour (Atta)","cat":"Grocery","price":52,"unit":"1 kg"},
    {"id":6,"img":"🧂","tamil":"உப்பு","name":"Salt","cat":"Grocery","price":28,"unit":"1 kg"},
    {"id":7,"img":"🟡","tamil":"மஞ்சள் தூள்","name":"Turmeric Powder","cat":"Grocery","price":35,"unit":"100 g"},
    {"id":8,"img":"🌶️","tamil":"மிளகாய் தூள்","name":"Chilli Powder","cat":"Grocery","price":55,"unit":"100 g"},
    {"id":9,"img":"🥛","tamil":"பால்","name":"Milk","cat":"Daily","price":27,"unit":"500 ml"},
    {"id":10,"img":"🥚","tamil":"முட்டை","name":"Eggs (12)","cat":"Daily","price":84,"unit":"12 pcs"},
    {"id":11,"img":"🧅","tamil":"வெங்காயம்","name":"Onion","cat":"Vegetables","price":38,"unit":"1 kg"},
    {"id":12,"img":"🍅","tamil":"தக்காளி","name":"Tomato","cat":"Vegetables","price":42,"unit":"1 kg"},
    {"id":13,"img":"🍌","tamil":"வாழைப்பழம்","name":"Banana","cat":"Vegetables","price":60,"unit":"1 dozen"},
    {"id":14,"img":"🥨","tamil":"மிக்சர்","name":"Mixture","cat":"Snacks","price":55,"unit":"200 g"},
    {"id":15,"img":"🍪","tamil":"பிஸ்கட்","name":"Biscuits","cat":"Snacks","price":30,"unit":"1 pack"},
    {"id":16,"img":"🥭","tamil":"மாம்பழ ஜூஸ்","name":"Mango Juice","cat":"Drinks","price":99,"unit":"1 L"},
    {"id":17,"img":"🍵","tamil":"டீ தூள்","name":"Tea Powder","cat":"Grocery","price":120,"unit":"250 g"},
    {"id":18,"img":"🧼","tamil":"சோப்பு","name":"Soap","cat":"Daily","price":36,"unit":"1 pc"},
    {"id":19,"img":"🌶️","tamil":"ஆச்சி மிளகாய் தூள்","name":"Aachi Chilli Powder","cat":"Grocery","price":28,"unit":"50 g"},
    {"id":20,"img":"🟡","tamil":"ஆச்சி மஞ்சள் தூள்","name":"Aachi Turmeric Powder","cat":"Grocery","price":25,"unit":"50 g"},
    {"id":21,"img":"🍛","tamil":"ஆச்சி சாம்பார் பொடி","name":"Aachi Sambar Powder","cat":"Grocery","price":45,"unit":"100 g"},
    {"id":22,"img":"🍗","tamil":"ஆச்சி சிக்கன் மசாலா","name":"Aachi Chicken Masala","cat":"Grocery","price":35,"unit":"50 g"},
    {"id":23,"img":"🥭","tamil":"ஆச்சி மாங்காய் ஊறுகாய்","name":"Aachi Mango Pickle","cat":"Grocery","price":55,"unit":"200 g"},
    {"id":24,"img":"🍋","tamil":"ஆச்சி எலுமிச்சை ஊறுகாய்","name":"Aachi Lime Pickle","cat":"Grocery","price":55,"unit":"200 g"},
    {"id":25,"img":"🌾","tamil":"ஆசிர்வாத் ஆட்டா","name":"Aashirvaad Atta","cat":"Grocery","price":55,"unit":"1 kg"},
    {"id":26,"img":"🌾","tamil":"ஆசிர்வாத் ஆட்டா 5கிலோ","name":"Aashirvaad Atta 5kg","cat":"Grocery","price":260,"unit":"5 kg"},
    {"id":27,"img":"🍵","tamil":"3 ரோஸஸ் டீ","name":"3 Roses Tea","cat":"Grocery","price":55,"unit":"100 g"},
    {"id":28,"img":"🍵","tamil":"3 ரோஸஸ் டீ 250கி","name":"3 Roses Tea 250g","cat":"Grocery","price":135,"unit":"250 g"},
    {"id":29,"img":"🍫","tamil":"5 ஸ்டார்","name":"5 Star Chocolate","cat":"Snacks","price":10,"unit":"1 pc"},
    {"id":30,"img":"🥤","tamil":"7அப்","name":"7UP","cat":"Drinks","price":40,"unit":"600 ml"},
    {"id":31,"img":"🥤","tamil":"7அப் 2.25லி","name":"7UP 2.25L","cat":"Drinks","price":95,"unit":"2.25 L"},
    {"id":32,"img":"🥨","tamil":"A2B மெட்ராஸ் மிக்ஸ்","name":"A2B Madras Mix","cat":"Snacks","price":55,"unit":"200 g"},
    {"id":33,"img":"🍬","tamil":"A2B ரசகுல்லா","name":"A2B Rasgulla","cat":"Snacks","price":120,"unit":"500 g"},
    {"id":34,"img":"🧈","tamil":"நெய்","name":"Ghee","cat":"Grocery","price":65,"unit":"100 ml"},
    {"id":35,"img":"🌰","tamil":"பாதாம்","name":"Badam","cat":"Grocery","price":110,"unit":"100 g"},
    {"id":36,"img":"🍚","tamil":"ஆச்சி புளியோதரை பேஸ்ட்","name":"Aachi Puli Rice Paste","cat":"Grocery","price":45,"unit":"100 g"},
]

PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Nila Supermarket</title>
<style>
body{font-family:Arial,sans-serif;margin:0;background:#f6f6f6}
header{background:#f8cb46;padding:14px 16px;position:sticky;top:0}
h1{margin:0;font-size:22px}.sub{font-size:13px;color:#444}
main{max-width:900px;margin:auto;padding:14px 14px 130px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}
.card{background:#fff;border-radius:12px;padding:12px;box-shadow:0 1px 4px #0001;text-align:center}
.pic img{width:100%;height:110px;object-fit:cover;border-radius:10px}.pic{font-size:64px;line-height:1.2;background:#fff8e1;border-radius:10px;padding:10px 0;margin-bottom:8px}
.tamil{font-size:17px;font-weight:bold}
button{background:#0c831f;color:#fff;border:0;border-radius:8px;padding:9px 14px;font-size:15px;cursor:pointer}
.bar{position:fixed;left:12px;right:12px;bottom:76px;z-index:50;max-width:876px;margin:auto;background:#0c831f;color:#fff;padding:14px;border-radius:12px;display:flex;justify-content:space-between;margin-top:14px}
input,select{width:100%;padding:11px;margin:6px 0;border:1px solid #ccc;border-radius:8px;box-sizing:border-box;font-size:15px}
.hide{display:none}.price{font-weight:bold}
.search{width:100%;padding:13px;border:0;border-radius:12px;font-size:16px;margin-top:10px;box-sizing:border-box}
.chips{display:flex;gap:8px;overflow-x:auto;padding:4px 0 12px}.chip{background:#fff;color:#111;border:1px solid #ddd;white-space:nowrap}.chip.on{background:#0c831f;color:#fff}
.card{text-align:left}.row{display:flex;justify-content:space-between;align-items:center;margin-top:8px}
.step{background:#0c831f;color:#fff;border-radius:8px;display:flex;align-items:center;gap:10px;padding:2px 8px}.step button{padding:6px 8px}
</style></head><body>
<header><h1>🛒 Nila Supermarket</h1><div class="sub">Kalpaganur, Attur (Tk), Salem (Dt) • Delivery: Kalpaganur &amp; Attur area</div><input class="search" id="q" placeholder="Search for rice, dal, oil and more" oninput="render()"></header>
<main>
<div id="shop"><div style="background:#0c831f;color:#fff;padding:12px;border-radius:12px;margin-bottom:12px"><b>Delivery in 30 mins</b> • ₹499 mela FREE delivery</div><div class="chips" id="chips"></div><div class="grid" id="grid"></div>
<div class="bar"><span id="cartinfo">Cart empty</span><button onclick="showCheckout()">Checkout →</button></div></div>
<div id="checkout" class="hide"><h2>Checkout</h2><div id="bill"></div>
<input id="name" placeholder="Your name"><input id="mobile" placeholder="Mobile number">
<input id="address" placeholder="Address"><input id="landmark" placeholder="Landmark">
<select id="pay"><option>Cash on Delivery</option><option>UPI (GPay / PhonePe)</option><option>Card</option></select>
<p>Cash on Delivery, UPI (GPay/PhonePe), Card ellaame irukku.</p>
<button onclick="placeOrder()">Place Order</button> <button onclick="back()" style="background:#666">Back</button></div>
<div id="done" class="hide"><h2>✅ Order placed!</h2><p id="orderinfo"></p>
<p>1. Order kadai-ku vandhuruchu<br>2. Pack pannuvanga<br>3. Delivery kelambum<br>4. Veetukku vandhurum</p>
<p>Delivery partner: +91 98XXX XX210 (number maraichu kaattum)</p></div>
</main><div style="position:fixed;left:0;right:0;bottom:0;background:#fff;display:flex;justify-content:space-around;padding:10px;border-top:1px solid #ddd;z-index:60"><button style="background:#fff;color:#111" onclick="goHome()">🏠<br>Home</button><button style="background:#fff;color:#111" onclick="showCheckout()">🛒<br>Cart</button><button style="background:#fff;color:#111" onclick="showOrders()">📦<br>Orders</button></div><script>
const PRODUCTS=__PRODUCTS__;let cart={};
const IMGS={"1": "1586201375761-83865001e31c", "2": "1610725664285-7c57e6eeac3f", "3": "1474979266404-7eaacbcd87c5", "4": "1581441363689-1790c1c02d0c", "5": "1509440159596-0249088772ff", "6": "1626200419199-391ae4be7a41", "7": "1615485500834-bc10199bc727", "8": "1596040033229-a9821ebd058d", "9": "1550583724-b2692b85b150", "10": "1582722872445-44dc5f7e3c8f", "11": "1518977956812-cd3dbadaaf31", "12": "1592924357228-91a4daadcfea", "13": "1571771894821-ce9b6c11b08e", "14": "1566478989037-eec170784d0b", "15": "1499636136210-6f4ee915583e", "16": "1600271886742-f049cd451bba", "17": "1544787219-7f47ccb76574", "18": "1600857544200-b2f666a9a2ec", "19": "1596040033229-a9821ebd058d", "20": "1615485500834-bc10199bc727", "21": "1565557623262-b51c2513a641", "22": "1565557623262-b51c2513a641", "23": "1553279768-865429fa0078", "24": "1587496679742-bad502958fbf", "25": "1509440159596-0249088772ff", "26": "1509440159596-0249088772ff", "27": "1544787219-7f47ccb76574", "28": "1544787219-7f47ccb76574", "29": "1511381939415-e44015466834", "30": "1554866585-cd94860890b7", "31": "1554866585-cd94860890b7", "32": "1566478989037-eec170784d0b", "33": "1488477181946-6428a0291777", "34": "1589985270826-4b7bb135bc9d", "35": "1508061253366-f7da158b6d46", "36": "1589302168068-964664d93dc0"};const grid=document.getElementById('grid');let cat='All';
const cats=['All',...new Set(PRODUCTS.map(p=>p.cat))];
document.getElementById('chips').innerHTML=cats.map(c=>`<button class="chip ${c=='All'?'on':''}" onclick="setCat('${c}',this)">${c}</button>`).join('');
function setCat(c,el){cat=c;document.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));el.classList.add('on');render()}
function btn(p){const n=cart[p.id]||0;return n?`<span class="step"><button onclick="remove(${p.id})">−</button><b>${n}</b><button onclick="add(${p.id})">+</button></span>`:`<button onclick="add(${p.id})">ADD</button>`}
function render(){const q=document.getElementById('q').value.toLowerCase();grid.innerHTML='';
PRODUCTS.filter(p=>(cat=='All'||p.cat==cat)&&(p.name.toLowerCase().includes(q)||p.tamil.includes(q))).forEach(p=>{
grid.innerHTML+=`<div class="card"><div class="pic"><img src="https://images.unsplash.com/photo-${IMGS[p.id]||'1542838132-92c53300491e'}?w=400&h=300&fit=crop" alt="${p.name}" onerror="this.outerHTML='${p.img}'"></div><div class="row"><span>${p.unit}</span><span id="b${p.id}">${btn(p)}</span></div><div class="price">₹${p.price}</div><div class="tamil">${p.tamil}</div><b>${p.name}</b></div>`})}
render();
function total(){let n=0,t=0;for(const id in cart){n+=cart[id];t+=cart[id]*PRODUCTS.find(p=>p.id==id).price}return[n,t]}
function update(id){const p=PRODUCTS.find(x=>x.id==id);const b=document.getElementById('b'+id);if(b)b.innerHTML=btn(p);
const[n,t]=total();document.getElementById('cartinfo').textContent=n?n+' items • ₹'+t:'Cart empty'}
function add(id){cart[id]=(cart[id]||0)+1;update(id)}
function remove(id){if(!cart[id])return;cart[id]--;if(!cart[id])delete cart[id];update(id)}
function showCheckout(){const[n,t]=total();if(!n){alert('Mudhalla porul add pannu');return}
const d=t>=499?0:30;document.getElementById('bill').innerHTML=`Items ₹${t} + Delivery ₹${d} = <b>₹${t+d}</b>`+(d?'':' (FREE delivery)');
shop.classList.add('hide');checkout.classList.remove('hide')}
function goHome(){checkout.classList.add('hide');done.classList.add('hide');shop.classList.remove('hide');window.scrollTo(0,0)}
function showOrders(){const o=localStorage.getItem('lastOrder');alert(o?o:'Innum order illa')}
function back(){checkout.classList.add('hide');shop.classList.remove('hide')}
async function placeOrder(){const[n,t]=total();const d=t>=499?0:30;
const items=Object.keys(cart).map(id=>{const p=PRODUCTS.find(x=>x.id==id);return{name:p.name,qty:cart[id],price:p.price}});
const body={name:name.value,mobile:mobile.value,address:address.value,landmark:landmark.value,payment:pay.value,items,total:t+d};
const r=await fetch('/api/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
const j=await r.json();checkout.classList.add('hide');done.classList.remove('hide');
localStorage.setItem('lastOrder','Order ID: '+j.order_id+' Total ₹'+j.total);orderinfo.innerHTML='Order Confirmed ✅<br>Order ID: '+j.order_id+'<br>'+items.map(i=>i.name+' x '+i.qty+' = ₹'+(i.qty*i.price)).join('<br>')+'<br><b>Total Bill: ₹'+j.total+'</b> • '+j.payment+'<br>Delivery person: Delivery Anna unga porula eduthuttu varanga.'}
</script></body></html>"""

def load_orders():
    if os.path.exists(ORDERS_FILE):
        try:
            return json.load(open(ORDERS_FILE, encoding="utf-8"))
        except Exception:
            return []
    return []

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_body(self, body, ctype="text/html; charset=utf-8", code=200):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            self.send_body(PAGE.replace("__PRODUCTS__", json.dumps(PRODUCTS)))
        elif path == "/store":
            orders = load_orders()
            rows = "".join(
                f"<tr><td>{o['order_id']}</td><td>{o.get('name','')}</td><td>{o.get('mobile','')}</td>"
                f"<td>{o.get('address','')}</td><td>{', '.join(i['name']+' x'+str(i['qty']) for i in o['items'])}</td>"
                f"<td>₹{o['total']}</td><td>{o.get('payment','')}</td></tr>" for o in orders)
            self.send_body(f"<h1>Nila Supermarket - Orders</h1><table border=1 cellpadding=8>"
                           f"<tr><th>ID</th><th>Name</th><th>Mobile</th><th>Address</th><th>Items</th><th>Total</th><th>Payment</th></tr>{rows}</table>"
                           f"<p>Total orders: {len(orders)}</p>")
        else:
            self.send_body("Not found", code=404)

    def do_POST(self):
        if urlparse(self.path).path != "/api/order":
            self.send_body("Not found", code=404); return
        length = int(self.headers.get("Content-Length", 0))
        order = json.loads(self.rfile.read(length) or b"{}")
        order["order_id"] = "NILA" + str(random.randint(1000, 9999))
        orders = load_orders(); orders.append(order)
        json.dump(orders, open(ORDERS_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("New order:", order["order_id"], "₹", order.get("total"))
        self.send_body(json.dumps({"order_id": order["order_id"], "total": order.get("total"),
                                   "payment": order.get("payment")}), "application/json")

if __name__ == "__main__":
    print("Nila Supermarket running. Browser-la open pannu: http://127.0.0.1:8000")
    print("Orders paakka: http://127.0.0.1:8000/store   (Stop: Ctrl+C)")
    port = int(os.environ.get("PORT", "8000"))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
