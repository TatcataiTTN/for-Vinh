// Kiểm thử trang đề cuối kỳ: mọi mã đề làm đúng → 10/10, làm sai → thấp, làm lại, không lỗi. node finalexam_test.js [URL]
const puppeteer=require('puppeteer-core');
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--no-sandbox']});
const p=await b.newPage();await p.setViewport({width:1100,height:900});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console '+m.text())});
await p.goto(process.argv[2]||'http://localhost:18435/probstat/vi/de-cuoi-ky-that/index.html',{waitUntil:'networkidle0'});
const D=await p.evaluate(()=>JSON.parse(document.getElementById('finalexam-data').textContent));
console.log('mã đề',D.length,'| katex-error',await p.$$eval('.katex-error',e=>e.length));
const raw=await p.evaluate(()=>/[Ut]_\{?α|[Ut]_\{/.test(document.getElementById('finalexam').innerText));console.log('chữ thô U_α:',raw);
let bad=raw?1:0;const fill=async(h,v)=>{await h.evaluate(e=>{e.focus();e.select()});await h.press('Backspace');await h.type(String(v))};
for(let i=0;i<D.length;i++){await p.select('#finalexam select',String(i));const d=D[i];
  for(let q=0;q<8;q++){const it=await p.$$('#finalexam .qitem');const ops=await it[q].$$('.opt');await ops[d.mcq[q].ans].click()}
  for(let j=0;j<d.ess.length;j++)for(const f of d.ess[j].fields){const h=await p.$('#fe'+j+f.k);if(f.t==='sel')await h.select(f.a);else await fill(h,String(f.a).replace('.',','))}
  await p.evaluate(()=>[...document.querySelectorAll('#finalexam button')].find(x=>x.textContent==='Chấm bài').click());
  const t=await p.$eval('#fres',x=>x.textContent);if(!/→ 10\/10 điểm/.test(t)){bad++;console.log('KHÔNG đủ điểm',d.code,t)}
  await p.evaluate(()=>[...document.querySelectorAll('#finalexam button')].find(x=>x.textContent.startsWith('↺')).click());
  const empty=await p.$eval('#fe0'+d.ess[0].fields[0].k,x=>x.value==='');if(!empty){bad++;console.log('reset lỗi',d.code)}}
// sai hết
await p.select('#finalexam select','0');for(let q=0;q<8;q++){const it=await p.$$('#finalexam .qitem');const ops=await it[q].$$('.opt');await ops[(D[0].mcq[q].ans+1)%4].click()}
await p.evaluate(()=>[...document.querySelectorAll('#finalexam button')].find(x=>x.textContent==='Chấm bài').click());const t=await p.$eval('#fres',x=>x.textContent);console.log('sai hết →',t);if(!/trắc nghiệm 0\.0\/4/.test(t))bad++;
const ov=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);console.log('tràn ngang:',ov,'| lỗi js:',errs,'| lỗi:',bad);
await b.close();process.exit(bad||errs.length||ov?1:0)})();
