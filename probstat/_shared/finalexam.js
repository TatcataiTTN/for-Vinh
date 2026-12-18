/* Đề cuối kỳ: Câu 1 trắc nghiệm (chọn A–D), Câu 2–4 tự luận có ô nhập số + lời giải từng bước, đồng hồ 90 phút, làm lại. Chạy 100% trong trình duyệt. */
(function(){
var root=document.getElementById('finalexam');if(!root)return;
var D=JSON.parse(document.getElementById('finalexam-data').textContent);
var KEY='probstat-finalexam-best',best={};try{best=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(best))}catch(e){}}
var cur=0,left=5400,timer=null,graded=false,pick={};
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!==undefined)e.innerHTML=h;return e}
function subs(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/&lt;(\/?)(sub|sup|b|i|br)&gt;/g,'<$1$2>').replace(/([UtΦ])_\{([^}]+)\}/g,'$1<sub>$2</sub>').replace(/([Ut])_α/g,'$1<sub>α</sub>')}
function fmt(s){return Math.floor(s/60)+':'+('0'+(s%60)).slice(-2)}
function num(s){if(s==null)return NaN;s=String(s).trim().replace(/\s+/g,'').replace('−','-');if(!s)return NaN;s=s.replace(',','.');return /^[-+]?\d*\.?\d+(e[-+]?\d+)?$/i.test(s)?parseFloat(s):NaN}
function show(x){return String(parseFloat(Number(x).toFixed(4)))}
var GL={real_hk12:'Đề cuối kỳ thật HK1.2 2026–2027',real_v2:'Đề mẫu cuối kỳ V2',new:'Mã đề mới (cùng khung)'};
function sel(){var s=el('select');s.setAttribute('aria-label','Chọn mã đề');var gs={};
  D.forEach(function(d,i){var g=gs[d.group];if(!g){g=el('optgroup');g.label=GL[d.group];gs[d.group]=g;s.appendChild(g)}var o=el('option');o.textContent=d.code+(best[d.code]!=null?'  ✓ '+best[d.code]:'');o.value=i;if(i===cur)o.selected=true;g.appendChild(o)});
  s.onchange=function(){go(+s.value)};return s}
function go(i){cur=i;left=5400;graded=false;pick={};render()}
function render(){
  clearInterval(timer);timer=null;root.innerHTML='';var d=D[cur];
  var bar=el('div','sim','<div class="simh">'+d.code+' · '+d.src+' · Câu 1 trắc nghiệm 4đ + Câu 2–4 tự luận 6đ · 90 phút</div>');
  var row=el('div','row');row.appendChild(sel());
  var pv=el('button','btn alt','◀');pv.onclick=function(){go((cur+D.length-1)%D.length)};var nx=el('button','btn alt','▶');nx.onclick=function(){go((cur+1)%D.length)};var rd=el('button','btn alt','🎲 Ngẫu nhiên');rd.onclick=function(){go(Math.floor(Math.random()*D.length))};
  [pv,nx,rd].forEach(function(b){b.style.marginLeft='6px';row.appendChild(b)});bar.appendChild(row);
  var tm=el('span','quiz-score','Đồng hồ: '+fmt(left));tm.style.marginRight='10px';var st=el('button','btn alt','⏱ Bắt đầu tính giờ');
  st.onclick=function(){if(timer){clearInterval(timer);timer=null;st.textContent='⏱ Tiếp tục';return}timer=setInterval(function(){left--;tm.textContent='Đồng hồ: '+fmt(left);if(left<=0){clearInterval(timer);grade()}},1000);st.textContent='⏸ Tạm dừng'};
  var gb=el('button','btn','Chấm bài');gb.style.marginLeft='6px';gb.onclick=grade;var rb=el('button','btn alt','↺ Làm lại mã đề này');rb.style.marginLeft='6px';rb.onclick=function(){go(cur)};
  var ln=el('div');ln.style.marginTop='8px';[tm,st,gb,rb].forEach(function(b){ln.appendChild(b)});bar.appendChild(ln);root.appendChild(bar);
  root.appendChild(el('h3',null,'Câu 1 (4 điểm). Chọn một phương án đúng (mỗi ý 0,5 điểm)'));
  d.mcq.forEach(function(q,i){var box=el('div','qitem');box.appendChild(el('div','qtxt','<b>('+(i+1)+')</b> '+subs(q.stem)));
    q.opts.forEach(function(o,oi){var b=el('button','opt','<b>'+'ABCD'[oi]+'.</b> '+subs(o));b.type='button';b.onclick=function(){if(graded)return;pick[i]=oi;[].forEach.call(box.querySelectorAll('.opt'),function(x){x.style.outline=''});b.style.outline='2px solid var(--accent)'};box.appendChild(b)});
    var ex=el('div','explain');ex.id='fx'+i;box.appendChild(ex);root.appendChild(box)});
  d.ess.forEach(function(e,j){var box=el('div','qitem');box.appendChild(el('div','qtxt','<b>'+e.title+'.</b> '+subs(e.text)));
    var g=el('div','rx-grid');e.fields.forEach(function(f){var l=el('label',null,f.lab+' ');var inp;
      if(f.t==='sel'){inp=el('select');inp.innerHTML='<option value="">— chọn —</option>'+f.opts.map(function(o){return '<option>'+o+'</option>'}).join('')}else{inp=el('input');inp.type='text';inp.inputMode='decimal';inp.className='rx-in';inp.autocomplete='off'}
      inp.id='fe'+j+f.k;inp.setAttribute('aria-label',f.lab);l.appendChild(inp);g.appendChild(l)});box.appendChild(g);
    var fb=el('div','explain');fb.id='ff'+j;box.appendChild(fb);var sol=el('details');sol.id='fs'+j;sol.appendChild(el('summary',null,'📖 Lời giải từng bước (làm xong hãy mở)'));sol.appendChild(el('div',null,e.sol));box.appendChild(sol);root.appendChild(box)});
  var res=el('div','quiz-score');res.id='fres';root.appendChild(res);
}
function grade(){
  if(graded)return;graded=true;clearInterval(timer);timer=null;var d=D[cur],sc=0,ps=0;
  d.mcq.forEach(function(q,i){var box=root.querySelectorAll('.qitem')[i],ops=box.querySelectorAll('.opt');[].forEach.call(ops,function(o){o.style.outline=''});var ok=pick[i]===q.ans;if(ok)sc+=0.5;ops[q.ans].classList.add('correct');if(pick[i]!==undefined&&!ok)ops[pick[i]].classList.add('wrong');
    var ex=document.getElementById('fx'+i);ex.className='explain show';ex.innerHTML=(ok?'✅ Đúng. ':(pick[i]===undefined?'⚪ Chưa chọn. Đáp án: '+'ABCD'[q.ans]+'. ':'❌ Sai. Đáp án đúng: '+'ABCD'[q.ans]+'. '))+subs(q.expl)});
  d.ess.forEach(function(e,j){var lines=[],got=0;e.fields.forEach(function(f){var inp=document.getElementById('fe'+j+f.k),ok;
      if(f.t==='sel'){ok=inp.value===f.a;lines.push((ok?'✅ ':'❌ ')+f.lab+': '+f.a+' ('+f.pts+'đ)')}else{var v=num(inp.value);ok=!isNaN(v)&&Math.abs(v-f.a)<=f.tol+1e-9;lines.push((ok?'✅ ':'❌ ')+f.lab+' '+show(f.a)+' ('+f.pts+'đ)')}
      if(ok)got+=f.pts});ps+=got;var fb=document.getElementById('ff'+j);fb.className='explain show';fb.innerHTML='<b>'+got.toFixed(2).replace(/\.?0+$/,'')+'/'+e.total+'đ</b> (thang gợi ý) — '+lines.join(' · ');document.getElementById('fs'+j).open=true});
  var total=sc+ps;var r=document.getElementById('fres');r.textContent='Kết quả ước tính: trắc nghiệm '+sc.toFixed(1)+'/4, tự luận '+ps.toFixed(2).replace(/\.?0+$/,'')+'/6 → '+total.toFixed(2).replace(/\.?0+$/,'')+'/10 điểm.';
  var tv=+total.toFixed(2);if(best[d.code]==null||tv>best[d.code]){best[d.code]=tv;save()}r.scrollIntoView({behavior:'smooth',block:'center'});
}
render();
})();
