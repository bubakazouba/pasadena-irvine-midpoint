#!/usr/bin/env python3
"""Build the Pasadena<->Irvine midpoint date-night guide (static index.html).

Merges real Google Directions duration_in_traffic times (Fri Jul 10 2026, 5pm)
with verified restaurant + escape-room data. No fabricated venues.
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
TIMES = json.load(open(r"C:\Users\bubakazouba\chat-assistant\state\_midpoint_jul10.json", encoding="utf-8"))

# Verified venues (from a real web-research pass; closed venues excluded).
VENUES = {
 "Rowland Heights": {"scene":"Dense Colima Rd Asian-food corridor - Cantonese dim sum, Korean BBQ, ramen, Cajun seafood.",
   "escape":[("Escape Duck","19271 Colima Rd"),("Legend X","Puente Hills Mall, 1600 S Azusa Ave")],
   "food":[("New Capital Seafood","Cantonese / dim sum"),("Baekjeong","Korean BBQ"),("Sun Nong Dan","Korean soups / galbi"),("The Boiling Crab","Cajun seafood boil")]},
 "Diamond Bar": {"scene":"Suburban dining along Diamond Bar Blvd - sushi, Cantonese seafood, Thai.",
   "escape":[], "near_escape":"Rowland Heights cluster (Escape Duck / Legend X, ~10 min)",
   "food":[("Makomae","Japanese / sushi"),("Diamond Palace","Cantonese seafood"),("Basil And Co","Thai"),("Jasmine","Mediterranean / Persian")]},
 "Hacienda Heights": {"scene":"Hacienda Blvd / Clark Ave strip, heavy on ramen + sushi.",
   "escape":[], "near_escape":"Legend X at adjacent Puente Hills Mall (~5-10 min)",
   "food":[("Foo Foo Tei","Japanese ramen"),("Sushi Umi","Japanese sushi"),("Akasaka","Japanese sushi"),("Earthen","Chinese")]},
 "Uptown Whittier": {"scene":"Walkable Greenleaf Ave strip - Italian bistros, New American, Japanese cocktail bars.",
   "escape":[("The Nixon Escape","13015 Bailey St")],
   "food":[("Four Bricks by La Crosta","Italian steakhouse / pasta"),("Blackbird Abbey","New American bistro"),("Azabu","Japanese / craft cocktails")]},
 "Downtown Covina": {"scene":"Citrus Ave pedestrian strip - gastropubs, Italian, Japanese, Cuban.",
   "escape":[], "near_escape":"nearest verified rooms are ~20 min south (Fullerton / Brea)",
   "food":[("Bread & Barley","Gastropub / craft beer"),("Bishamon","Japanese / sushi"),("Giovanni's","Italian"),("3 Vino's","Cuban")]},
 "Downtown Brea": {"scene":"Walkable Birch St / Brea Blvd block - steakhouse, Italian, Latin.",
   "escape":[("Red Lantern","471 W Lambert Rd"),("Scenario Escape Room","131 S Kraemer Blvd")],
   "food":[("Old Brea Chop House","Steakhouse"),("Brunos Italian Kitchen","Italian"),("Cha Cha's Latin Kitchen","Latin American"),("Reunion Kitchen + Drink","Contemporary American")]},
 "Downtown Fullerton": {"scene":"Lively Harbor Blvd corridor - underground wine-cellar dining, live-mariachi Mexican, wood-fired pizza.",
   "escape":[("Wild Goose","123 W Amerige Ave"),("Infinity Escape","108 E Amerige Ave"),("Escapade Games","1111 E Commonwealth Ave")],
   "food":[("The Cellar","French fine dining (underground)"),("Corazon","Mexican / margaritas"),("Fuoco","Neapolitan pizza")]},
 "Old Towne Orange": {"scene":"Historic Orange Circle plaza ringed with antique shops; Glassell St dining row.",
   "escape":[], "near_escape":"The Escape Game at Outlets of Orange (~5 min from the plaza)",
   "food":[("Citrus City Grille","Mediterranean / New American"),("Haven Craft Kitchen + Bar","New American / craft beer")]},
 "La Habra": {"scene":"Harbor Blvd strip - Japanese-Peruvian fusion, Italian, Mexican.",
   "escape":[], "near_escape":"Red Lantern in Brea is ~10 min away",
   "food":[("Higo Sushi Peruvian Fusion","Japanese-Peruvian"),("Vinny's","Italian / pizza"),("Cafe El Cholo","Mexican")]},
 "Chino Hills": {"scene":"Upscale outdoor Shoppes at Chino Hills - American BBQ, Cajun seafood, Italian.",
   "escape":[], "near_escape":"Rowland Heights cluster (~15 min)",
   "food":[("Wood Ranch BBQ & Grill","American BBQ"),("Violet Rooster","American"),("The Boiler","Cajun seafood")]},
}

# merge
data = []
for t in TIMES:
    v = VENUES.get(t["name"], {})
    data.append({**t, **v, "both": bool(v.get("escape"))})

PAYLOAD = json.dumps(data)

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pasadena &harr; Irvine - Midpoint Date-Night Guide</title>
<style>
 :root{--bg:#0e1116;--panel:#171c24;--panel2:#1e2530;--border:#2a323e;--text:#e8edf3;--dim:#94a1b2;--acc:#5fb0ff;--good:#3ecf8e;--warn:#ffb454;--star:#ffd44d;}
 *{box-sizing:border-box}
 body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;line-height:1.5}
 .wrap{max-width:1080px;margin:0 auto;padding:22px 18px 60px}
 h1{font-size:24px;margin:0 0 4px}
 .sub{color:var(--dim);font-size:14px;margin-bottom:6px}
 .meta{color:var(--dim);font-size:12.5px;margin-bottom:18px}
 .meta b{color:var(--text)}
 .controls{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}
 .btn{background:var(--panel2);border:1px solid var(--border);color:var(--text);border-radius:20px;padding:7px 15px;font-size:13px;cursor:pointer}
 .btn:hover{border-color:var(--acc)}
 .btn.active{background:var(--acc);color:#0e1116;border-color:var(--acc);font-weight:700}
 .card{background:var(--panel);border:1px solid var(--border);border-radius:14px;padding:16px 18px;margin-bottom:14px}
 .card.top{border-color:var(--good);box-shadow:0 0 0 1px var(--good) inset}
 .chead{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap}
 .cname{font-size:19px;font-weight:700;margin:0}
 .cname .rank{color:var(--dim);font-weight:600;font-size:14px;margin-right:6px}
 .badges{display:flex;gap:6px;flex-wrap:wrap}
 .badge{font-size:11px;font-weight:700;border-radius:6px;padding:3px 8px}
 .b-both{background:rgba(62,207,142,.16);color:var(--good)}
 .b-food{background:rgba(255,180,84,.16);color:var(--warn)}
 .b-star{background:rgba(255,212,77,.16);color:var(--star)}
 .scene{color:var(--dim);font-size:13.5px;margin:8px 0 12px}
 .times{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
 .tbox{background:var(--panel2);border:1px solid var(--border);border-radius:10px;padding:9px 12px}
 .tbox .l{color:var(--dim);font-size:11.5px}
 .tbox .n{font-size:17px;font-weight:700}
 .tbox.you .n{color:var(--acc)} .tbox.irv .n{color:var(--warn)}
 .bal{font-size:12.5px;margin-bottom:12px}
 .bal .g{color:var(--good)} .bal .w{color:var(--warn)}
 .cols{display:grid;grid-template-columns:1fr 1fr;gap:14px}
 @media(max-width:620px){.cols{grid-template-columns:1fr}.times{grid-template-columns:1fr 1fr}}
 .col h4{margin:0 0 6px;font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:var(--dim)}
 .v{font-size:13.5px;margin-bottom:3px}
 .v .cu{color:var(--dim);font-size:12px}
 .v .wh{color:var(--dim);font-size:11.5px}
 .none{color:var(--dim);font-size:12.5px;font-style:italic}
 .foot{color:var(--dim);font-size:12px;margin-top:22px;line-height:1.7}
 a{color:var(--acc)}
</style></head>
<body><div class="wrap">
 <h1>Pasadena &harr; Irvine &mdash; Midpoint Date-Night Guide</h1>
 <div class="sub">Good restaurants + escape rooms roughly in the middle, ranked by drive-time fairness.</div>
 <div class="meta">Drive times are <b>real Google traffic estimates</b> for <b>Friday July 10, 2026, 5:00pm</b> departure (typical &ndash; worst case). <b>You</b> = from 1299 Cordova St, Pasadena. <b>Irvine</b> = the drive up from Irvine. Positive balance = the Irvine side drives more (favors you).</div>
 <div class="controls" id="controls">
   <button class="btn active" data-sort="balance">Most balanced (favors you)</button>
   <button class="btn" data-sort="you">Least driving for you</button>
   <button class="btn" data-sort="both">Escape room on-site first</button>
 </div>
 <div id="cards"></div>
 <div class="foot">
  Notes: times pulled live from Google's Directions API (duration_in_traffic). July 10 is a normal Friday - if you go Jul 3 (holiday weekend) everything runs ~20-30 min lighter. Venues verified via web search; closed rooms excluded. "Nearest escape room" shown for food-first towns without one in the walkable district.
 </div>
</div>
<script>
const DATA=/*__DATA__*/null;
let sortKey='balance';
const star='Rowland Heights';
function rank(arr){
  if(sortKey==='balance') arr.sort((a,b)=>b.balance-a.balance);
  else if(sortKey==='you') arr.sort((a,b)=>a.you_bg-b.you_bg);
  else if(sortKey==='both') arr.sort((a,b)=>(b.both-a.both)|| (b.balance-a.balance));
  return arr;
}
function vrow(v){ // restaurant [name,cuisine] or escape [name,where]
  return `<div class="v">${v[0]} <span class="cu">${v[1]||''}</span></div>`;
}
function erow(e){ return `<div class="v">${e[0]} <span class="wh">${e[1]||''}</span></div>`; }
function render(){
  const arr=rank([...DATA]);
  document.getElementById('cards').innerHTML=arr.map((d,i)=>{
    const favors=d.balance>0, even=Math.abs(d.balance)<=3;
    const badges=[];
    if(d.name===star) badges.push('<span class="badge b-star">&#9733; best all-round</span>');
    if(d.both) badges.push('<span class="badge b-both">food + escape on-site</span>');
    else badges.push('<span class="badge b-food">food destination</span>');
    const balTxt = d.balance>0 ? `<span class="g">Irvine drives ${d.balance} min more</span>`
                 : d.balance===0 ? `<span class="g">dead even</span>`
                 : `<span class="w">you drive ${-d.balance} min more</span>`;
    const esc = (d.escape&&d.escape.length) ? d.escape.map(erow).join('')
              : `<div class="none">No room in the district. ${d.near_escape?('Nearest: '+d.near_escape):''}</div>`;
    return `<div class="card ${d.name===star?'top':''}">
      <div class="chead">
        <div><h3 class="cname"><span class="rank">#${i+1}</span>${d.name}</h3></div>
        <div class="badges">${badges.join('')}</div>
      </div>
      <div class="scene">${d.scene||''}</div>
      <div class="times">
        <div class="tbox you"><div class="l">You (from Pasadena)</div><div class="n">${d.you_bg}&ndash;${d.you_pess} min</div></div>
        <div class="tbox irv"><div class="l">Them (from Irvine)</div><div class="n">${d.irv_bg}&ndash;${d.irv_pess} min</div></div>
      </div>
      <div class="bal">Balance: ${balTxt}${even?' &middot; basically even':''}</div>
      <div class="cols">
        <div class="col"><h4>Eat</h4>${(d.food||[]).map(vrow).join('')||'<div class="none">-</div>'}</div>
        <div class="col"><h4>Escape rooms</h4>${esc}</div>
      </div>
    </div>`;
  }).join('');
}
document.getElementById('controls').addEventListener('click',e=>{
  if(!e.target.dataset.sort) return;
  sortKey=e.target.dataset.sort;
  [...document.querySelectorAll('.btn')].forEach(b=>b.classList.toggle('active',b===e.target));
  render();
});
render();
</script></body></html>"""

open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(HTML.replace("/*__DATA__*/null", PAYLOAD))
print("wrote index.html with", len(data), "towns")
