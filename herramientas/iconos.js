const {chromium}=require('playwright');
const svg=(tile)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="#2a1d12"/><g transform="translate(${50-tile/2} ${50-tile/2}) scale(${tile/34})"><rect width="34" height="34" rx="8" fill="#fff"/><rect x="3" y="3" width="12" height="12" rx="2" fill="#002d62"/><rect x="19" y="3" width="12" height="12" rx="2" fill="#ce1126"/><rect x="3" y="19" width="12" height="12" rx="2" fill="#ce1126"/><rect x="19" y="19" width="12" height="12" rx="2" fill="#002d62"/></g></svg>`;
(async()=>{const b=await chromium.launch();const out=process.argv[2];
for(const [name,size,tile] of [['icon-192.png',192,62],['icon-512.png',512,62],['maskable-512.png',512,52],['apple-touch-icon.png',180,62]]){
 const p=await b.newPage({viewport:{width:size,height:size},deviceScaleFactor:1});
 await p.setContent(`<style>html,body{margin:0}svg{display:block;width:${size}px;height:${size}px}</style>${svg(tile)}`);
 await p.screenshot({path:out+name,omitBackground:false});await p.close()}
await b.close()})();
