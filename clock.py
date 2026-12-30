import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="JOYBOY TIME", layout="centered")
st.markdown("<h1 style='text-align:center; color:#ff00cc;'>JOYBOY TIME</h1>", unsafe_allow_html=True)
html_code = """
<style>
body{background:#0f0f1a;color:white;text-align:center;font-family:Arial}
.card{background:rgba(255,255,255,0.08);border-radius:24px;padding:25px;max-width:480px;margin:auto}
.face{width:200px;height:200px;border-radius:50%;background:#111122;border:8px solid rgba(255,255,255,0.1);position:relative;margin:10px auto}
.hand{position:absolute;left:50%;bottom:50%;transform-origin:bottom;border-radius:10px}
#h{width:6px;height:55px;background:white}
#m{width:4px;height:80px;background:#00e5ff}
#s{width:2px;height:90px;background:#ff00cc}
.dot{position:absolute;left:50%;top:50%;width:14px;height:14px;background:#ffcc00;border-radius:50%;transform:translate(-50%,-50%)}
.big{font-size:42px;font-weight:800}
.date{color:#ffcc00;margin-top:5px;font-weight:600}
.greet{background:linear-gradient(90deg,#ff00cc,#764ba2);padding:8px 18px;border-radius:20px;display:inline-block;margin-top:10px}
button{border:none;padding:10px 22px;border-radius:25px;font-weight:bold;cursor:pointer;margin:5px}
.days{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}
.day{aspect-ratio:1;display:flex;align-items:center;justify-content:center;border-radius:12px;background:rgba(255,255,255,0.08)}
.today{background:linear-gradient(135deg,#ff00cc,#00e5ff);font-weight:bold}
</style>
<div><button onclick="go(0)">CLOCK</button><button onclick="go(1)">CALENDAR</button></div>
<div id="p1" class="card"><div class="face"><div class="hand" id="h"></div><div class="hand" id="m"></div><div class="hand" id="s"></div><div class="dot"></div></div><div class="big" id="digital">00:00:00</div><div class="date" id="dateBig">Loading...</div><div class="greet" id="greet">Good Evening</div></div>
<div id="p2" class="card" style="display:none"><h2 id="my"></h2><button onclick="ch(-1)">PREV</button><button onclick="ch(1)">NEXT</button><div class="days" id="days"></div></div>
<script>
function go(n){document.getElementById('p1').style.display=n==0?'block':'none';document.getElementById('p2').style.display=n==1?'block':'none';}
var vy=new Date().getFullYear(); var vm=new Date().getMonth();
var months=['January','February','March','April','May','June','July','August','September','October','November','December'];
var wd=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function tick(){
var n=new Date(); var h=n.getHours(); var mi=n.getMinutes(); var se=n.getSeconds();
var ap='PM'; if(h<12){ap='AM';}
var h12=h%12; if(h12==0){h12=12;}
var hh=''+h12; if(hh.length==1){hh='0'+hh;}
var mm=''+mi; if(mm.length==1){mm='0'+mm;}
var ss=''+se; if(ss.length==1){ss='0'+ss;}
document.getElementById('digital').textContent=hh+':'+mm+':'+ss+' '+ap;
document.getElementById('dateBig').textContent=wd[n.getDay()]+', '+n.getDate()+' '+months[n.getMonth()]+' '+n.getFullYear();
var g='Good Night'; if(h<12){g='Good Morning';} else if(h<17){g='Good Afternoon';} else if(h<21){g='Good Evening';}
document.getElementById('greet').textContent=g;
document.getElementById('h').style.transform='translateX(-50%) rotate('+(h%12*30+mi*0.5)+'deg)';
document.getElementById('m').style.transform='translateX(-50%) rotate('+(mi*6)+'deg)';
document.getElementById('s').style.transform='translateX(-50%) rotate('+(se*6)+'deg)';
}
function cal(){
document.getElementById('my').textContent=months[vm]+' '+vy;
var f=new Date(vy,vm,1).getDay(); var dm=new Date(vy,vm+1,0).getDate();
var html=''; for(var i=0;i<f;i++){html+='<div></div>';}
var t=new Date(); for(var d=1;d<=dm;d++){var isToday=(d==t.getDate() && vm==t.getMonth() && vy==t.getFullYear()); if(isToday){html+='<div class="day today">'+d+'</div>';} else {html+='<div class="day">'+d+'</div>';}}
document.getElementById('days').innerHTML=html;
}
function ch(n){vm+=n; if(vm<0){vm=11;vy--;} if(vm>11){vm=0;vy++;} cal();}
setInterval(tick,1000); tick(); cal();
</script>
"""
components.html(html_code, height=620)
