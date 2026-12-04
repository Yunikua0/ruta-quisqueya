const {chromium}=require('playwright');const fs=require('fs');
const seal=process.argv[2]?fs.readFileSync(process.argv[2],"utf8"):"";
(async()=>{const b=await chromium.launch();const out=process.argv[3];
for(const [name,size,tile] of [['icon-192.png',192,.72],['icon-512.png',512,.72],['maskable-512.png',512,.58],['apple-touch-icon.png',180,.72]]){
 const p=await b.newPage({viewport:{width:size,height:size},deviceScaleFactor:1});
 await p.setContent(`<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&display=block" rel="stylesheet"><style>html,body{margin:0;background:#2a1d12;display:grid;place-items:center;width:${size}px;height:${size}px}svg{width:${size*tile}px;height:${size*tile}px}</style>${seal}`);
 await p.waitForTimeout(800);await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:out+name});await p.close()}
await b.close()})();
