const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const pages=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch({channel:'chrome'});
for (const [name,url,w,h] of pages){const p=await b.newPage({viewport:{width:w,height:h||900}});
await p.goto(url,{waitUntil:'networkidle'}).catch(()=>{}); if(process.env.NATURAL)await p.addStyleTag({content:'*{text-wrap:wrap!important}'}); await p.waitForTimeout(600);
const res=await p.evaluate(()=>{const out=[];const vw=innerWidth;
const vis=e=>{const cs=getComputedStyle(e);return cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>0;};
const clipped=(el,rc)=>{let n=el;while(n&&n!==document.body){const cs=getComputedStyle(n);if(cs.overflow!=='visible'||cs.overflowY!=='visible'){const b=n.getBoundingClientRect();if(rc.top>=b.bottom-1||rc.bottom<=b.top+1||rc.left>=b.right-1)return true;}n=n.parentElement;}return false;};
const TEXTLEVEL=new Set(['SPAN','B','STRONG','EM','I','A','SMALL','KBD','NOBR','SUB','SUP','MARK','ABBR','CODE','U','S','TIME','DATA']);
const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const byEl=new Map();let t;
while(t=walker.nextNode()){if(!t.textContent.trim())continue;let el=t.parentElement;while(el&&el.parentElement&&TEXTLEVEL.has(el.tagName)&&getComputedStyle(el).display==='inline')el=el.parentElement;if(!el||!vis(el))continue;if(!byEl.has(el))byEl.set(el,[]);byEl.get(el).push(t);}
for(const [el,ts] of byEl){const lines=new Map();
 for(const tn of ts){const s=tn.textContent;for(let i=0;i<s.length;i++){if(!s[i].trim())continue;const r=document.createRange();r.setStart(tn,i);r.setEnd(tn,i+1);const rc=r.getClientRects()[0];if(!rc||rc.width===0)continue;if(clipped(el,rc))continue;const k=Math.round(rc.top);let f=null;for(const key of lines.keys()){if(Math.abs(key-k)<4){f=key;break;}}if(f===null){lines.set(k,'');f=k;}lines.set(f,lines.get(f)+s[i]);}}
 const keys=[...lines.keys()].sort((a,b)=>a-b);
 const full=el.textContent.replace(/\s+/g,' ').trim();
 if(keys.length>1){const last=lines.get(keys[keys.length-1]);const cjk=/[\u4e00-\u9fff]/.test(last);if((cjk&&last.length<=2)||(!cjk&&last.length<=3&&/^[A-Za-z0-9]+$/.test(last)))out.push('ORPHAN「'+last+'」 in: '+full.slice(0,50));}
 const cs=getComputedStyle(el);
 if(cs.webkitLineClamp&&cs.webkitLineClamp!=='none'&&el.scrollHeight>el.clientHeight+2)out.push('CLAMP-CUT: '+full.slice(0,40));
 if(el.scrollWidth>el.clientWidth+1&&cs.textOverflow==='ellipsis')out.push('TRUNC: '+full.slice(0,40));
 if(keys.length>=4&&el.getBoundingClientRect().width<130)out.push('NARROW '+Math.round(el.getBoundingClientRect().width)+'px x'+keys.length+': '+full.slice(0,30));
 if(el.scrollWidth>el.clientWidth+1&&cs.overflow!=='visible'&&cs.textOverflow!=='ellipsis'&&el.clientWidth>0&&!el.matches('textarea'))out.push('CLIP-X: '+full.slice(0,40));
 const r=el.getBoundingClientRect();if(r.right>vw+1&&r.width>0)out.push('OFF-RIGHT '+Math.round(r.right)+': '+full.slice(0,40));
}
for(const e of document.querySelectorAll('*')){const cs=getComputedStyle(e);if((cs.position==='fixed'||cs.position==='absolute')&&/backdrop|mask|scrim|overlay/i.test(e.className)&&vis(e)){const r=e.getBoundingClientRect();if(r.x>0||r.y>0||r.width<innerWidth-1)out.push('MASK-PARTIAL '+e.className+' '+[r.x,r.y,r.width,r.height].map(Math.round));}}
if(document.documentElement.scrollWidth>vw+1)out.push('PAGE-HSCROLL '+document.documentElement.scrollWidth);
return out;});
console.log('## '+name+' ('+res.length+')');res.forEach(x=>console.log('  '+x));await p.close();}
await b.close();})();
