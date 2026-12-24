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
const IMGS={"1": "https://krblrice.com/wp-content/uploads/2024/08/636x714px_0066_ponni_raw_rice30kg_frnt.jpg", "2": "https://m.media-amazon.com/images/I/71u0X6BXMXS._SL1500_.jpg", "3": "https://www.gavyamart.in/cdn/shop/files/obgcdnsvuyoplmyzylhb.webp?v=1781125404&width=420", "4": "https://5.imimg.com/data5/SELLER/Default/2023/6/319020379/BB/QI/NQ/150069097/5gm-sugar-sachets-500x500.jpg", "5": "https://shahiorganicfarms.com/cdn/shop/files/4_large.webp?v=1785736861", "6": "https://grocery.akslearning.in/public/grocery/product/image_752X600/11655116693.png", "7": "https://5.imimg.com/data5/SELLER/Default/2025/4/504461662/NV/YJ/LI/238656957/turmeric-pouch-jpg-500x500.jpg", "8": "https://i.etsystatic.com/34802843/r/il/965fdf/4912265295/il_600x600.4912265295_146e.jpg", "9": "https://cf-images.assettype.com/newindianexpress%2F2026-06-11%2F4xo1k6h4%2FAavin-cuts.jpg?w=1024&auto=format%2Ccompress&fit=max", "10": "https://cdn3.take.app/media/cmtwc6xce00040agm5lhygrcb.png?width=640", "11": "https://www.fresh-il.net/wp-content/uploads/2024/10/3-1.webp", "12": "https://magical-panda-041db5.netlify.app/tomato.jpg", "13": "https://media.fruitonix.com/2026/05/banana-bunch-monocot-6a15b8c50ebfb.webp", "14": "https://www.tirakita.com/food3/Photos/fd_snk_246b.jpg", "15": "https://www.thesundelight.com/_next/image?url=%2FBiscuits%2520images%2Fsundelight%2520image%2FBourbon-new-images%2F2.png&w=828&q=75", "16": "https://i1.zopping.com/zopsmart-media/5693/images/originals/20260508/3805ea79-3c97-4bbe-8940-5b9b15835e3f-Mango.webp", "17": "https://www.takoramart.com/_next/image?url=https%3A%2F%2Fimages.takoramart.com%2Fproducts%2F1789809373876-WellRootsWayanadanDustTeaPowderForStrongTeamainimage.webp&w=1080&q=75", "18": "https://image.made-in-china.com/226f3j00qdvHkoOFcIcn/Bath-Soap-with-Beautiful-Perfume-for-Daily-Using.webp", "19": "https://storage.strackit.com/products/feature/10368.webp", "20": "https://www.sandhai.ae/image/product/100403/WEBPCLAYOUT1/1797/0/3?t=1686656960", "21": "https://m.media-amazon.com/images/I/A1MKGKdLfiL.jpg", "22": "https://pub-5f647ea376f74670919ea5cd0467d30a.r2.dev/2025/colombo-mall-new/1757935313913-81bj7i-sr-l._sl1500_-1.jpg", "23": "https://www.grd-food.com/media/6e/4d/d9/1787760351/PHOTO-2026-08-26-18-01-35.jpeg?ts=1787760351", "24": "https://m.media-amazon.com/images/I/91KEsC9gr6L.jpg", "25": "http://thanimafresh.nl/cdn/shop/files/Aashirvaad_Atta_1kg_1200x1200.webp?v=1737760439", "26": "https://spicecheck24.com/cdn/shop/files/aashirvaad_atta_flour_5kg_bd61d677-c33d-4557-9584-d1a800a3772a.png?v=1742469810&width=1066", "27": "https://cdn.zeptonow.com/production/ik-seo/tr:w-470,ar-1100-1100,pr-true,f-auto,,q-40,dpr-2/cms/product_variant/f5aa93c6-ec7b-4f75-817f-525016ef6ad3/3-Roses-Dust-Tea-Combo.jpeg", "28": "https://www.takoramart.com/_next/image?url=https%3A%2F%2Fimages.takoramart.com%2Fproducts%2F1784358661956-BROOKEBOND3ROSESTEA250GM1.webp&w=3840&q=75", "29": "https://www.mambha.co.za/wp-content/uploads/2024/10/5starIndividual-min.png", "30": "https://img.cdn4dd.com/cdn-cgi/image/fit=cover,width=550,height=550,format=auto,quality=50/https://doordash-static.s3.amazonaws.com/media/photos/393d8e9f-6f5c-4b9f-806f-2de26529151d-retina-large-jpeg", "31": "https://talabat.dhmedia.io/image/darkstores-qatar/Products/QR_907212.jpg", "32": "https://test.arkanj.tech/static/products/GRB026.png", "33": "https://www.rosencakes.com/product_photo/43~1.jpg", "34": "https://purityharvest.in/cdn/shop/articles/choose-ghee-jar-size-2544421.jpg?v=1795984451&width=1200", "35": "https://46.bpos.cloud/kenko1st/images/product/KENKO1ST_ALMOND_PACK_100G155725-img.png", "36": "https://shopmustafa.sg/cdn/shop/files/259654-aachi-puliothatai-rice-paste-300g-01-mustafa.png?v=1759093963&width=533"};const grid=document.getElementById('grid');let cat='All';
const cats=['All',...new Set(PRODUCTS.map(p=>p.cat))];
document.getElementById('chips').innerHTML=cats.map(c=>`<button class="chip ${c=='All'?'on':''}" onclick="setCat('${c}',this)">${c}</button>`).join('');
function setCat(c,el){cat=c;document.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));el.classList.add('on');render()}
function btn(p){const n=cart[p.id]||0;return n?`<span class="step"><button onclick="remove(${p.id})">−</button><b>${n}</b><button onclick="add(${p.id})">+</button></span>`:`<button onclick="add(${p.id})">ADD</button>`}
function render(){const q=document.getElementById('q').value.toLowerCase();grid.innerHTML='';
PRODUCTS.filter(p=>(cat=='All'||p.cat==cat)&&(p.name.toLowerCase().includes(q)||p.tamil.includes(q))).forEach(p=>{
grid.innerHTML+=`<div class="card"><div class="pic"><img src="${IMGS[p.id]}" alt="${p.name}" onerror="this.outerHTML='${p.img}'"></div><div class="row"><span>${p.unit}</span><span id="b${p.id}">${btn(p)}</span></div><div class="price">₹${p.price}</div><div class="tamil">${p.tamil}</div><b>${p.name}</b></div>`})}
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
