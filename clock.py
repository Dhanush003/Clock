import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Joyboy TIME", layout="centered")
st.markdown("<h1 style='text-align:center; color:#ff00cc;'>JOYBOY TIME</h1>", unsafe_allow_html=True)
html_code = """
<style>
body{background:#0f0f1a;color:white;text-align:center;font-family:Arial}
.card{background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.2);border-radius:24px;padding:25px;max-width:480px;margin:auto}
.clock-face{width:200px;height:200px;border-radius:50%;background:#111122;border:8px solid rgba(255,255,255,0.1);position:relative;margin:10px auto}
.hand{position:absolute;left:50%;bottom:50%;transform-origin:bottom;border-radius:10px}
#hour{width:6px;height:55px;background:white}
#min{width:4px;height:80px;background:#00e5ff}
#sec{width:2px;height:90px;background:#ff00cc}
.dot{position:absolute;left:50%;top:50%;width:14px;height:14px;background:#ffcc00;border-radius:50%;transform:translate(-50%,-50%)}
.digital{font-size:42px;font-weight:800}
.date-big{color:#ffcc00;margin-top:5px;font-weight:600}
.greet{background:linear-gradient(90deg,#ff00cc,#764ba2);padding:8px 18px;border-radius:20px;display:inline-block;margin-top:10px}
button{border:none;padding:10px 22px;border-radius:25px;font-weight:bold;cursor:pointer;margin:5px}
.active{background:white;color:black}
.days{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
.day{aspect-ratio:1;display:flex;align-items:center;justify-content:center;border-radius:12px;background:rgba(255,255,255,0.08);cursor:pointer}
.today{background:linear-gradient(135deg,#ff00cc,#00e5ff);font-weight:bold}
</style>
<div>
<button id="b1" class="active" onclick="go(0)">CLOCK</button>
<button id="b2" onclick="go(1)">CALENDAR</button>
</div>
<div id="p1" class="card">
<div class="clock-face"><div class="hand" id="hour"></div><div class="hand" id="min"></div><div class="hand" id="sec"></div><div class="dot"></div></div>
<div class="digital" id="digital">00:00:00</div>
<div class="date-big" id="dateBig">Loading...</div>
<div class="greet" id="greet">Good Evening</div>
</div>
<div id="p2" class="card" style="display:none;">
<h2 id="my"></h2>
<button onclick="ch(-1)">&lt;</button>
<button onclick="ch(1)">&gt;</button>
<div class="days" id="days"></div>
<p id="info">Click any date</p>
</div>
<script>
function go(n){document.getElementById('p1').style.display=n==0?'block':'none';document.getElementById('p2').style.display=n==1?'block':'none';document.getElementById('b1').classList.toggle('active',n==0);document.getElementById('b2').classList.toggle('active',n==1);}
let vy=new Date().getFullYear(), vm=new Date().getMonth();
let months=["January","February","March","April","May","June","July","August","September","October","November","December"];
let wd=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
function tick(){let n=new Date();let h=n.getHours(),m=n.getMinutes(),s=n.getSeconds();let ap=h>=12?"PM":"AM";let h12=h%12||12;document.getElementById('digital').innerText=String(h12).padStart(2,'0')+":"+String(m).padStart(2,'0')+":"+String(s).padStart(2,'0')+" "+ap;document.getElementById('dateBig').innerText=wd[n.getDay()]+", "+n.getDate()+" "+months[n.getMonth()]+" "+n.getFullYear();document.getElementById('greet').innerText=h<12?"Good Morning":h<17?"Good Afternoon":h<21?"Good Evening":"Good Night";document.getElementById('hour').style.transform="translateX(-50%) rotate("+(h%12*30+m*0.5)+"deg)";document.getElementById('min').style.transform="translateX(-50%) rotate("+(m*6)+"deg)";document.getElementById('sec').style.transform="translateX(-50%) rotate("+(s*6)+"deg)";}
function cal(){document.getElementById('my').innerText=months[vm]+" "+vy;let f=new Date(vy,vm,1).getDay();let dm=new Date(vy,vm+1,0).getDate();let h="";for(let i=0;i<f;i++)h+="<div></div>";let t=new Date();for(let d=1;d<=dm;d++){let is=d==t.getDate()&&vm==t.getMonth()&&vy==t.getFullYear();h+="<div class='day "+(is?"today":"")+"' onclick='document.getElementById(\"info\").innerText=\"Selected: \"+d+\" \"+months[vm]+\" \"+vy+"'>"+d+"</div>";}document.getElementById('days').innerHTML=h;}
function ch(n){vm+=n;if(vm<0){vm=11;vy--;}if(vm>11){vm=0;vy++;}cal();}
setInterval(tick,1000);tick();cal();
</script>
"""
components.html(html_code, height=600)
