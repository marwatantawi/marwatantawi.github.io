/* Refreshes the big view numbers from counts.json (updated every 2 days by
   .github/workflows/update-counts.yml). If anything is missing, the numbers
   typed in the page stay as they are. */
(async()=>{
 let c;try{c=await (await fetch("counts.json",{cache:"no-cache"})).json()}catch(e){return}
 const v=c.views||{};
 const fmt=n=>n>=1e6?(Math.floor(n/1e5)/10).toFixed(1).replace(/\.0$/,"")+"M":n>=1e5?Math.floor(n/1e3)+"K":n>=1e3?(Math.floor(n/100)/10).toFixed(1).replace(/\.0$/,"")+"K":String(n);
 document.querySelectorAll("[data-a]").forEach(el=>{
  let d;try{d=JSON.parse(decodeURIComponent(el.dataset.a))}catch(e){return}
  const parts=d.a.map(x=>typeof x==="number"?x:v[x]);
  if(!parts.length||parts.some(p=>typeof p!=="number"))return;
  const met=el.querySelector(".met"),sm=met&&met.querySelector("small");if(!met||!sm)return;
  met.firstChild.textContent=fmt(parts.reduce((a,b)=>a+b,0));
  if(d.f)sm.textContent=d.f.replace(/\{(\d)\}/g,(_,i)=>fmt(parts[i]));
 });
})();
