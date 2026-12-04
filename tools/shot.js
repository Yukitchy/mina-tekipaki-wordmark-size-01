// 本番コックピットを開き、ロゴ画像だけ lockup/N.png に差し替えてヘッダーを撮る（スマホ390=Chromeモバイル模擬 / PC1280）。本番ファイルは触らない
// 実測: ロゴ右端〜更新日時の左端の間・更新日時の行数・頭の高さ・横はみ出し・検索欄を開いた時ロゴに被るか → data.json
const pw=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const fs=require('fs');
const U=`http://100.108.194.70:4320/t-${fs.readFileSync(process.env.HOME+'/mina-task-cockpit-01/live/token.txt','utf8').trim()}/`;
(async()=>{const b=await pw.chromium.launch({channel:'chrome'});const out=[];
for(let n=1;n<=5;n++){const row={n};
 for(const [tag,w,h,dsf] of [['sp',390,844,3],['pc',1280,900,2]]){const sp=tag==='sp';
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:dsf,...(sp?{isMobile:true,hasTouch:true}:{})});
  await p.route('**/tekipaki-lockup-en-1204.png',r=>r.fulfill({path:`lockup/${n}.png`,contentType:'image/png'}));
  await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForSelector(sp?'#ls .it':'#tb tr[id]',{timeout:20000});
  await p.evaluate(()=>Promise.all([...document.images].filter(i=>i.classList.contains('logo')).map(i=>i.decode())));
  const H=sp?'#hd':'.top';
  const m=await p.evaluate(([H,sp])=>{const q=s=>document.querySelector(H+' '+s).getBoundingClientRect();const lg=q('.logo'),up=q('.upd'),bt=q('.sbtn');
   const lh=parseFloat(getComputedStyle(document.querySelector(H+' .upd')).lineHeight);
   document.querySelector(H+' .sbtn').click();const sb=q('.sbox');
   return{logoW:Math.round(lg.width),logoH:Math.round(lg.height),gap:Math.round(up.left-lg.right),updLines:Math.round(up.height/lh),
    hdH:Math.round(document.querySelector(sp?'#hd .r1':H).getBoundingClientRect().height),overflow:document.documentElement.scrollWidth>innerWidth,
    searchOverLogo:Math.max(0,Math.round(lg.right-sb.left)),btnRight:Math.round(innerWidth-bt.right)}},[H,sp]);
  await p.waitForTimeout(400);await p.locator(H).screenshot({path:`shots/${n}-${tag}-open.png`});
  await p.locator(H+' .sbtn').click();await p.waitForTimeout(400);await p.locator(H).screenshot({path:`shots/${n}-${tag}.png`});
  row[tag]=m;await p.close()}
 out.push(row);console.log(JSON.stringify(row))}
fs.writeFileSync('data.json',JSON.stringify(out,null,1));await b.close()})();
