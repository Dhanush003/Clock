from flask import Flask, render_template_string
app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Joyboy Clock</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { box-sizing:border-box; font-family:'Segoe UI', Arial; margin:0; padding:0; }
body { min-height:100vh; background:#0f0f1a; color:white; overflow:hidden; display:flex; flex-direction:column; align-items:center; }
.blob { position:fixed; width:400px; height:400px; border-radius:50%; filter:blur(90px); opacity:0.6; z-index:-1; }
.b1 { background:#ff00cc; top:-100px; left:-100px; }
.b2 { background:#00e5ff; bottom:-100px; right:-100px; }
.top { text-align:center; margin:18px 0 10px; }
.top h1 { font-size:32px; letter-spacing:4px; background:linear-gradient(90deg,#ff00cc,#00e5ff,#ffcc00); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.top p { color:#aaa; font-size:12px; letter-spacing:2px; }
.tabs { display:flex; background:rgba(255,255,255,0.1); border-radius:30px; padding:5px; margin-bottom:15px; }
.tabs button { border:none; padding:10px 28px; border-radius:25px; font-weight:bold; cursor:pointer; background:transparent; color:#ccc; font-size:14px; }
.tabs button.active { background:white; color:black; }
.slider-wrap { width:100%; max-width:520px; overflow:hidden; }
.slider { display:flex; transition:transform 0.4s ease; width:200%; }
.page { width:50%; flex-shrink:0; padding:0 15px; }
.card { background:rgba(255,255,255,0.08); backdrop-filter:blur(15px); border:1px solid rgba(255,255,255,0.15); border-radius:24px; padding:25px; box-shadow:0 20px 40px rgba(0,0,0,0.4); text-align:center; }
.clock-face { width:200px; height:200px; border-radius:50%; background:radial-gradient(circle at 30% 30%, #2a2a4a, #111122); border:8px solid rgba(255,255,255,0.1); position:relative; margin:10px auto 15px; box-shadow:0 0 30px rgba(0,229,255,0.3); }
.num { position:absolute; font-size:13px; font-weight:bold; color:#aaa; transform:translate(-50%,-50%); }
.hand { position:absolute; left:50%; bottom:50%; transform-origin:bottom; border-radius:10px; }
#hour { width:6px; height:55px; background:white; }
#min { width:4px; height:80px; background:#00e5ff; }
#sec { width:2px; height:90px; background:#ff00cc; }
.dot { position:absolute; left:50%; top:50%; width:14px; height:14px; background:#ffcc00; border-radius:50%; transform:translate(-50%,-50%); }
.digital { font-size:44px; font-weight:800; }
.digital span { color:#00e5ff; font-size:24px; }
.date-big { color:#ffcc00; margin-top:5px; font-weight:600; }
.greet { background:linear-gradient(90deg,#ff00cc,#764ba2); padding:8px 18px; border-radius:20px; font-size:13px; margin-top:12px; display:inline-block; }
.hint { margin-top:12px; color:#aaa; font-size:13px; animation:bounce 1.5s infinite; }
@keyframes bounce { 50% { transform:translateX(8px); } }
.cal-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:15px; }
.cal-head h2 { font-size:22px; }
.cal-head button { width:38px; height:38px; border:none; border-radius:50%; background:white; color:black; font-size:18px; cursor:pointer; font-weight:bold; }
.week { display:grid; grid-template-columns:repeat(7,1fr); color:#00e5ff; font-size:12px; font-weight:bold; margin-bottom:8px; }
.days { display:grid; grid-template-columns:repeat(7,1fr); gap:6px; }
.day { aspect-ratio:1; display:flex; align-items:center; justify-content:center; border-radius:12px; background:rgba(255,255,255,0.05); cursor:pointer; }
.day.today { background:linear-gradient(135deg,#ff00cc,#00e5ff); font-weight:bold; }
.day.empty { background:transparent; }
.day.selected { border:2px solid #ffcc00; }
.info { margin-top:15px; background:rgba(255,255,255,0.08); padding:12px; border-radius:12px; font-size:14px; }
.dots { display:flex; gap:8px; justify-content:center; margin-top:15px; }
.dot2 { width:10px; height:10px; border-radius:50%; background:#555; }
.dot2.active { background:#00e5ff; width:25px; border-radius:10px; }
</style>
</head>
<body>
<div class="blob b1"></div><div class="blob b2"></div>
<div class="top"><h1>Joyboy Time</h1><p>SWIPE TO EXPLORE</p></div>
<div class="tabs">
<button id="btnClock" class="active" onclick="goTo(0)">🕐 CLOCK</button>
<button id="btnCal" onclick="goTo(1)">📅 CALENDAR</button>
</div>
<div class="slider-wrap" id="wrap">
<div class="slider" id="slider">
<div class="page">
<div class="card">
<div class="clock-face">
<div class="num" style="top:8%;left:50%">12</div><div class="num" style="top:50%;left:92%">3</div><div class="num" style="top:92%;left:50%">6</div><div class="num" style="top:50%;left:8%">9</div>
<div class="hand" id="hour"></div><div class="hand" id="min"></div><div class="hand" id="sec"></div><div class="dot"></div>
</div>
<div class="digital" id="digital">00:00:00 <span>PM</span></div>
<div class="date-big" id="dateBig">Loading...</div>
<div class="greet" id="greet">Good Evening</div>
<div class="hint">Swipe Left 👈 or Click Calendar</div>
</div>
</div>
<div class="page">
<div class="card">
<div class="cal-head"><button onclick="changeMonth(-1)">‹</button><h2 id="monthYear"></h2><button onclick="changeMonth(1)">›</button></div>
<div class="week"><div>SUN</div><div>MON</div><div>TUE</div><div>WED</div><div>THU</div><div>FRI</div><div>SAT</div></div>
<div class="days" id="days"></div>
<div class="info" id="info">Click any date 👆</div>
<div class="hint">Swipe Right 👉 to go back to Clock</div>
</div>
</div>
</div>
</div>
<div class="dots"><div class="dot2 active" id="d0"></div><div class="dot2" id="d1"></div></div>
<script>
let cur = 0;
let startX = 0;
function goTo(n){
  cur = n;
  document.getElementById('slider').style.transform = `translateX(-${n*50}%)`;
  document.getElementById('btnClock').classList.toggle('active', n===0);
  document.getElementById('btnCal').classList.toggle('active', n===1);
  document.getElementById('d0').classList.toggle('active', n===0);
  document.getElementById('d1').classList.toggle('active', n===1);
}
let wrap = document.getElementById('wrap');
wrap.addEventListener('touchstart', e=>{ startX = e.touches[0].clientX; });
wrap.addEventListener('touchend', e=>{
  let endX = e.changedTouches[0].clientX;
  if(startX - endX > 50) goTo(1);
  if(endX - startX > 50) goTo(0);
});
wrap.addEventListener('mousedown', e=>{ startX = e.clientX; });
wrap.addEventListener('mouseup', e=>{
  let endX = e.clientX;
  if(startX - endX > 50) goTo(1);
  if(endX - startX > 50) goTo(0);
});
let viewYear = new Date().getFullYear();
let viewMonth = new Date().getMonth();
const months = ["January","February","March","April","May","June","July","August","September","October","November","December"];
const weekDays = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
function updateClock(){
  let now = new Date(); let h=now.getHours(); let m=now.getMinutes(); let s=now.getSeconds();
  let ampm = h>=12?"PM":"AM"; let h12=h%12||12;
  document.getElementById('digital').innerHTML = String(h12).padStart(2,'0')+":"+String(m).padStart(2,'0')+":"+String(s).padStart(2,'0')+' <span>'+ampm+'</span>';
  document.getElementById('dateBig').innerText = weekDays[now.getDay()]+", "+now.getDate()+" "+months[now.getMonth()]+" "+now.getFullYear();
  document.getElementById('greet').innerText = h<12?"Good Morning ☀️":h<17?"Good Afternoon 🌤️":h<21?"Good Evening 🌇":"Good Night 🌙";
  document.getElementById('hour').style.transform=`translateX(-50%) rotate(${h%12*30+m*0.5}deg)`;
  document.getElementById('min').style.transform=`translateX(-50%) rotate(${m*6+s*0.1}deg)`;
  document.getElementById('sec').style.transform=`translateX(-50%) rotate(${s*6}deg)`;
}
function renderCalendar(){
  document.getElementById('monthYear').innerText = months[viewMonth]+" "+viewYear;
  let firstDay = new Date(viewYear, viewMonth, 1).getDay();
  let daysInMonth = new Date(viewYear, viewMonth+1, 0).getDate();
  let html=""; for(let i=0;i<firstDay;i++) html+=`<div class="day empty"></div>`;
  let today=new Date();
  for(let d=1; d<=daysInMonth; d++){
    let isToday = d===today.getDate() && viewMonth===today.getMonth() && viewYear===today.getFullYear();
    html+=`<div class="day ${isToday?'today':''}" onclick="selectDate(${d},this)">${d}</div>`;
  }
  document.getElementById('days').innerHTML=html;
}
function changeMonth(n){ viewMonth+=n; if(viewMonth<0){viewMonth=11;viewYear--;} if(viewMonth>11){viewMonth=0;viewYear++;} renderCalendar(); }
function selectDate(d,el){ document.querySelectorAll('.day').forEach(e=>e.classList.remove('selected')); el.classList.add('selected'); let dt=new Date(viewYear,viewMonth,d); document.getElementById('info').innerText="📅 You selected: "+weekDays[dt.getDay()]+", "+d+" "+months[viewMonth]+" "+viewYear; }
setInterval(updateClock,1000); updateClock(); renderCalendar();
</script>
</body>
</html>
"""
@app.route("/")
def home():
    return render_template_string(HTML)

import webbrowser, threading

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1.5, open_browser).start()
    app.run(debug=False)