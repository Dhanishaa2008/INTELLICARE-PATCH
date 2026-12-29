const $ = id => document.getElementById(id);
let running = true;
let samples = [];
const canvas = $("chart"), ctx = canvas.getContext("2d");

function drawSignal(value) {
  samples.push(Number(value));
  if (samples.length > 110) samples.shift();
  const w = canvas.width, h = canvas.height;
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = "#edf1f7"; ctx.lineWidth = 1;
  for (let y=25;y<h;y+=45){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(w,y);ctx.stroke();}
  ctx.beginPath(); ctx.strokeStyle = "#3e78c9"; ctx.lineWidth = 2;
  samples.forEach((v,i)=>{const y=h/2-(v-512)*0.75; if(i===0)ctx.moveTo(i*w/110,y);else ctx.lineTo(i*w/110,y);});
  ctx.stroke();
}
function show(data, indicator) {
  $("hr").textContent = data.heart_rate.toFixed(0);
  $("spo2").textContent = data.spo2.toFixed(1);
  $("temp").textContent = data.temperature.toFixed(1);
  $("ecg").textContent = data.ecg.toFixed(0);
  $("updated").textContent = "Updated " + new Date(data.timestamp).toLocaleTimeString();
  $("connection").textContent = data.source === "demo" ? "Demo data active" : "Device data received";
  $("mode").textContent = data.source === "demo" ? "DEMO SIMULATION" : "DEVICE INPUT";
  drawSignal(data.ecg);
  const status = $("status");
  status.textContent = indicator.status;
  status.className = "status" + (indicator.flags.length ? " warn" : "");
  $("statusText").textContent = indicator.flags.length ? indicator.flags.join(" · ") : indicator.disclaimer;
}
async function tick(){
  if(!running)return;
  try{
    const res=await fetch("/api/demo",{method:"POST"});
    const payload=await res.json();
    show(payload.reading,payload.indicator);
  }catch(e){$("connection").textContent="API unavailable";}
}
$("toggle").addEventListener("click",()=>{
  running=!running;
  $("toggle").textContent=running?"Pause demo":"Resume demo";
  if(running)tick();
});
async function init(){
  const res=await fetch("/api/readings"); const payload=await res.json();
  if(payload.history.length){payload.history.forEach(r=>drawSignal(r.ecg));show(payload.latest,{status:"Previous sample loaded",flags:[],disclaimer:""});}
  tick(); setInterval(tick,2000);
}
init();
