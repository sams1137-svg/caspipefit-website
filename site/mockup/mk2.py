import sys, os, shutil
sys.path.insert(0, '/home/user/build')
import pdata, geometry
OUT = '/mnt/project-files/website/mockup-v2'
A = OUT + '/assets'
os.makedirs(A, exist_ok=True)
for f in ['cas3d.js', 'cas-mark.png', 'cas-logo.webp', 'ph-piping-spool.webp', 'ph-flange-trio.webp', 'ph-buttweld-fittings.webp', 'ph-flanged-tee-spool.webp', 'mega-sfn.webp']:
    shutil.copy(f'/home/user/build/static/{f}', A)
for f in os.listdir('/mnt/project-files/website/mockup/assets'):
    if f.startswith('3d-'): shutil.copy(f'/mnt/project-files/website/mockup/assets/{f}', A)
P = {p['slug']: p for p in pdata.PRODUCTS}
HW = open('/home/user/build/how-we-work.html', encoding='utf-8').read().replace('"Cormorant Garamond",Georgia,serif', "'Bricolage Grotesque',sans-serif").replace('Archivo,Arial,sans-serif', "'Instrument Sans',sans-serif").replace('Inter,Arial,sans-serif', "'Instrument Sans',sans-serif")

CSS = r'''
:root{--navy:#012550;--deep:#00132B;--ink:#0B1A2E;--mut:#5A6A7E;--line:#E2E6EB;--paper:#F6F5F2;--acc:#00A6D6;--sil:#C0C0C0;
--d:'Bricolage Grotesque',system-ui,sans-serif;--b:'Instrument Sans',system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:var(--b);color:var(--ink);font-size:17px;line-height:1.6;background:#fff;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{max-width:100%;display:block}.w{max-width:1320px;margin:0 auto;padding:0 clamp(20px,4vw,48px)}
h1,h2,h3{font-family:var(--d);margin:0;letter-spacing:-.035em;font-variation-settings:"opsz" 96}
h1{font-weight:700;font-size:clamp(44px,5vw,82px);line-height:.98;letter-spacing:-.03em}
h2{font-weight:700;font-size:clamp(34px,4vw,62px);line-height:1;letter-spacing:-.03em}
h3{font-weight:650;font-size:clamp(21px,1.7vw,26px);letter-spacing:-.02em;line-height:1.1}
.eb{display:inline-flex;align-items:center;gap:12px;font-weight:600;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc)}
.eb:before{content:"";width:28px;height:2px;background:currentColor}
.btn{display:inline-flex;align-items:center;gap:12px;font:600 16px var(--b);padding:17px 26px;border-radius:14px;background:var(--acc);color:#fff;transition:transform .25s,box-shadow .25s}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px -12px rgba(0,166,214,.7)}
.btn i{font-style:normal;transition:transform .25s}.btn:hover i{transform:translateX(4px)}
.btn--g{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22);color:#fff}
.btn--n{background:var(--navy)}
.rv{opacity:0;transform:translateY(28px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}.rv.in{opacity:1;transform:none}
/* header: floating white bar */
.hd{position:fixed;left:0;right:0;top:16px;z-index:20;transition:top .3s}
.hd .bar{display:flex;align-items:center;gap:30px;height:74px;padding:0 14px 0 22px;background:rgba(255,255,255,.96);backdrop-filter:blur(12px);border-radius:20px;box-shadow:0 20px 50px -25px rgba(0,19,43,.55)}
.hd.sm{top:8px}.hd.sm .bar{height:62px}
.lg img{height:40px}.nv{display:flex;gap:4px;margin-left:8px}.nv a{font-weight:550;font-size:15.5px;padding:10px 14px;border-radius:10px;color:var(--ink)}.nv a:hover{background:var(--paper)}
.hd .rt{margin-left:auto;display:flex;gap:10px;align-items:center}.hd .ph{font-weight:600;font-size:15px;color:var(--navy);padding:0 10px}.hd .btn{padding:13px 20px;font-size:15px;border-radius:12px}
/* hero */
.hero{position:relative;min-height:100vh;background:var(--deep);color:#fff;overflow:hidden;padding:150px 0 56px;isolation:isolate}
.hero:before{content:"";position:absolute;inset:-20%;z-index:-2;background:radial-gradient(40% 50% at 72% 46%,rgba(0,166,214,.30),transparent 70%),radial-gradient(50% 60% at 10% 100%,rgba(1,37,80,.95),transparent 70%),linear-gradient(160deg,#012550 0%,#00132B 60%);animation:drift 18s ease-in-out infinite alternate}
.hero:after{content:"";position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:56px 56px;mask-image:radial-gradient(70% 70% at 70% 45%,#000,transparent)}
@keyframes drift{to{transform:translate3d(-3%,2%,0) scale(1.05)}}
.hero .w{display:grid;grid-template-columns:1fr 1.08fr;gap:20px;align-items:center}
.hero h1 em{font-style:normal;color:transparent;background:linear-gradient(90deg,#fff,#9FE3F5 50%,var(--acc));-webkit-background-clip:text;background-clip:text}
.hero .lead{font-size:clamp(18px,1.35vw,21px);color:#C3D0E0;max-width:560px;margin:30px 0 38px}
.hero .ctas{display:flex;gap:12px;flex-wrap:wrap}
.motto{margin-top:46px;display:flex;gap:18px;align-items:center;color:#8FA3BC;font-size:14.5px}.motto b{color:#fff;font-weight:600}
.stage{position:relative}.stage .cas3d{position:relative}.stage canvas{display:block;width:100%!important;height:auto!important;cursor:grab}
.stage .ring{position:absolute;left:50%;top:52%;width:78%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;border:1px solid rgba(159,227,245,.18);z-index:-1}
.stage .ring:after{content:"";position:absolute;inset:12%;border-radius:50%;border:1px dashed rgba(159,227,245,.14)}
.cas3d__sel,.cas3d__hint{display:none!important}.cas3d__stage{position:relative}
.picker{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:6px}
.picker button{font:600 14px var(--b);color:#C3D0E0;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);padding:10px 16px;border-radius:999px;cursor:pointer;transition:.25s}
.picker button:hover{color:#fff;border-color:rgba(255,255,255,.4)}.picker button.on{background:#fff;color:var(--navy);border-color:#fff}
.stage .cap{text-align:center;color:#7F94AE;font-size:13.5px;margin-top:14px}
.ticks{position:absolute;left:0;right:0;bottom:0;border-top:1px solid rgba(255,255,255,.1)}
.ticks .w{display:flex;justify-content:space-between;gap:20px;padding-top:20px;padding-bottom:22px;color:#8FA3BC;font-size:14px}.ticks b{color:#fff;font-weight:600;margin-right:6px}
/* facts */
.facts{background:var(--paper)}.facts .w{display:grid;grid-template-columns:repeat(4,1fr);border-left:1px solid var(--line)}
.fact{padding:44px 30px;border-right:1px solid var(--line)}.fact .n{font-family:var(--d);font-weight:700;font-size:clamp(40px,4vw,62px);letter-spacing:-.04em;color:var(--navy);line-height:1}
.fact .n small{font-size:.45em;color:var(--acc);margin-left:4px}.fact p{margin:12px 0 0;color:var(--mut);font-size:15.5px}
/* sections */
.sec{padding:clamp(80px,9vw,140px) 0}.hdl{display:grid;grid-template-columns:1.1fr .9fr;gap:60px;align-items:end;margin-bottom:56px}.hdl p{color:var(--mut);font-size:19px;margin:0}
.hdl h2{margin-top:18px;color:var(--navy)}
.bento{display:grid;grid-template-columns:repeat(6,1fr);gap:18px}
.tile{position:relative;border-radius:28px;overflow:hidden;background:var(--paper);min-height:340px;padding:30px;display:flex;flex-direction:column;justify-content:flex-end;transition:transform .5s cubic-bezier(.2,.7,.2,1),box-shadow .5s}
.tile:hover{transform:translateY(-6px);box-shadow:0 40px 70px -40px rgba(0,19,43,.45)}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:10px 10px 100px;transition:transform .8s cubic-bezier(.2,.7,.2,1)}.tile:hover img{transform:scale(1.06) rotate(-1deg)}
.tile .t{position:relative}.tile h3{color:var(--navy)}.tile p{margin:8px 0 0;color:var(--mut);font-size:15px;max-width:340px}
.tile .go{position:absolute;right:22px;top:22px;width:46px;height:46px;border-radius:50%;background:#fff;display:grid;place-items:center;color:var(--navy);font-size:20px;transition:.3s}.tile:hover .go{background:var(--acc);color:#fff;transform:rotate(-45deg)}
.tile--big{grid-column:span 4;grid-row:span 2;background:linear-gradient(150deg,#012550,#00132B);min-height:700px}.tile--big h3{color:#fff;font-size:clamp(30px,2.6vw,42px)}.tile--big p{color:#B8C6D8;font-size:17px;max-width:460px}
.tile--big img{padding:20px 20px 170px;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}.tile--big .pill{display:inline-block;margin-bottom:16px;font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--deep);background:var(--acc);padding:6px 12px;border-radius:8px}
.tile--s{grid-column:span 2}.tile--m{grid-column:span 2}
.sup{margin-top:70px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.sp{border:1px solid var(--line);border-radius:22px;padding:22px;display:flex;flex-direction:column;gap:16px;transition:.35s}.sp:hover{border-color:var(--acc);box-shadow:0 24px 50px -30px rgba(0,166,214,.6)}
.sp .im{aspect-ratio:4/3;border-radius:14px;background:radial-gradient(70% 70% at 50% 45%,#fff,#E9EDF1);overflow:hidden}.sp .im img{width:100%;height:100%;object-fit:contain}.sp .im img[src*=ph-]{object-fit:cover}.sp p{margin:0;color:var(--mut);font-size:14.5px}
.sublab{display:flex;align-items:center;gap:18px;margin:80px 0 24px}.sublab h3{font-size:30px;color:var(--navy)}.sublab:after{content:"";flex:1;height:1px;background:var(--line)}
/* SFN band */
.sfn{background:var(--paper);position:relative;overflow:hidden}.sfn h2{color:var(--navy)}
.sfn .w{display:grid;grid-template-columns:1fr 1fr;gap:70px;align-items:center}
.sfn h2{margin:20px 0 24px}.sfn p{color:var(--mut);font-size:19px}
.sfn ul.ok{list-style:none;padding:0;margin:36px 0 40px}.sfn li{display:flex;gap:16px;align-items:center;padding:18px 0;border-top:1px solid var(--line);font-size:17px;color:var(--navy);font-weight:550}
.sfn li:before{content:'';width:10px;height:10px;border-radius:3px;background:var(--acc);transform:rotate(45deg);flex:none}
.sfn .vis{position:relative;border-radius:32px;overflow:hidden;background:radial-gradient(60% 60% at 50% 50%,rgba(0,166,214,.22),transparent),#011D3E;aspect-ratio:1/1.02}
.sfn .vis img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:30px}
.sfn .vis .bdg{position:absolute;left:24px;bottom:24px;background:rgba(255,255,255,.1);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:14px 18px;font-size:14px;color:#D7E2EE}
.sfn .vis .bdg b{display:block;font-family:var(--d);font-size:20px;color:#fff}
/* materials */
.mat .w{display:grid;grid-template-columns:.9fr 1.1fr;gap:80px;align-items:center}
.mat h2{color:var(--navy);margin:18px 0 22px}.mat p{color:var(--mut);font-size:18px}
.fam{display:flex;flex-wrap:wrap;gap:10px;margin-top:30px}.fam a{padding:11px 16px;border-radius:12px;background:var(--paper);font-weight:600;font-size:15px;color:var(--navy);transition:.25s}.fam a:hover{background:var(--navy);color:#fff}
.pren{background:var(--paper);border-radius:28px;padding:40px}
.pren .r{display:grid;grid-template-columns:90px 1fr 40px;gap:16px;align-items:center;padding:13px 0}
.pren .r span{font-weight:650;color:var(--navy)}.pren .r b{font-family:var(--d);font-size:22px;color:var(--navy);text-align:right}
.pren .bar{height:14px;border-radius:7px;background:#fff;overflow:hidden}.pren .bar i{display:block;height:100%;width:0;border-radius:7px;background:linear-gradient(90deg,#7FD3EA,var(--acc) 60%,var(--navy));transition:width 1.6s cubic-bezier(.2,.7,.2,1)}
.pren.in .bar i{width:var(--v)}.pren small{display:block;color:var(--mut);margin-top:18px;font-size:14px}
/* industries */
.ind{background:#fff}.ind .ic{background:var(--paper)}.ig{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.ic{background:#fff;border-radius:24px;padding:34px;min-height:230px;display:flex;flex-direction:column;justify-content:space-between;transition:.35s;position:relative;overflow:hidden}
.ic:before{content:"";position:absolute;right:-60px;top:-60px;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(0,166,214,.16),transparent 70%);transition:.5s}.ic:hover:before{transform:scale(1.8)}
.ic svg{width:46px;height:46px;stroke:var(--navy);fill:none;stroke-width:1.6}.ic h3{color:var(--navy);margin-top:30px}.ic p{margin:8px 0 0;color:var(--mut);font-size:15px}
/* cta */
.cta{padding:0 0 clamp(80px,9vw,130px)}.cta .box{border-radius:36px;background:linear-gradient(120deg,#012550,#00132B 70%);color:#fff;padding:clamp(40px,6vw,90px);display:grid;grid-template-columns:1.3fr 1fr;gap:40px;align-items:end;position:relative;overflow:hidden}
.cta .box:after{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;border:1px solid rgba(159,227,245,.2);box-shadow:0 0 0 60px rgba(159,227,245,.04),0 0 0 120px rgba(159,227,245,.03)}
.cta h2{font-size:clamp(40px,5.4vw,84px)}.cta p{color:#B8C6D8;font-size:19px;margin:0 0 28px}.cta .ctas{display:flex;gap:12px;flex-wrap:wrap;position:relative;z-index:1}
.ft{background:var(--deep);color:#8FA3BC;padding:70px 0 40px;font-size:15px}.ft .w{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:40px}.ft b{color:#fff;display:block;margin-bottom:14px;font-weight:600}.ft a{display:block;padding:4px 0}
.ft .tg{font-family:var(--d);font-size:26px;color:#fff;letter-spacing:-.02em;line-height:1.15;margin-top:18px}
.ft .lg2{background:#fff;border-radius:14px;padding:10px 14px;display:inline-block}.ft .lg2 img{height:36px}
/* product page */
.phero{background:var(--deep);color:#fff;padding:140px 0 90px;position:relative;overflow:hidden;isolation:isolate}
.phero:before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(45% 60% at 75% 40%,rgba(0,166,214,.25),transparent 70%),linear-gradient(160deg,#012550,#00132B)}
.phero .w{display:grid;grid-template-columns:.85fr 1.35fr;gap:30px;align-items:center}.pst{display:flex;gap:20px;align-items:center}.pst .v{flex:1;min-width:0;position:relative}
.crumb{color:#8FA3BC;font-size:14px;margin-bottom:26px}.crumb a:hover{color:#fff}
.phero h1{font-size:clamp(40px,4.2vw,66px)}.phero .lead{color:#C3D0E0;font-size:19px;margin:26px 0 34px;max-width:560px}
.specs{display:grid;grid-template-columns:repeat(3,1fr);margin-top:56px;border-top:1px solid rgba(255,255,255,.12)}
.specs div{padding:24px 24px 30px 0}.specs small{display:block;color:#8FA3BC;font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-weight:600}.specs b{display:block;font-family:var(--d);font-size:22px;font-weight:650;margin-top:6px;letter-spacing:-.02em}
.vbar{display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;margin-top:4px}
.vbar button{font:600 14px var(--b);color:#C3D0E0;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);padding:10px 16px;border-radius:999px;cursor:pointer}.vbar button.on{background:#fff;color:var(--navy)}
.sub{position:sticky;top:96px;z-index:10;margin-top:-34px}
.sub .in{display:flex;gap:6px;background:#fff;border-radius:18px;padding:8px;box-shadow:0 24px 50px -28px rgba(0,19,43,.5);width:max-content;max-width:100%;overflow:auto}
.sub a{padding:12px 18px;border-radius:12px;font-weight:600;font-size:15px;color:var(--mut);white-space:nowrap}.sub a.on{background:var(--navy);color:#fff}
.ps{padding:110px 0 0}.ps .hdl{margin-bottom:44px}
.intro{display:grid;grid-template-columns:1fr 1fr;gap:60px}.intro p{font-size:19px;color:#334457;margin:0 0 18px}
.intro .big{font-family:var(--d);font-size:clamp(28px,2.6vw,40px);line-height:1.12;letter-spacing:-.03em;color:var(--navy);font-weight:600}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:k}
.st{counter-increment:k;background:var(--paper);border-radius:24px;padding:30px;position:relative;min-height:220px;transition:.35s}.st:hover{background:var(--navy);color:#fff}.st:hover h3{color:#fff}.st:hover p{color:#B8C6D8}
.st:before{content:counter(k,decimal-leading-zero);font-family:var(--d);font-weight:800;font-size:56px;letter-spacing:-.05em;color:var(--acc);line-height:1;display:block;margin-bottom:26px}
.st h3{color:var(--navy);font-size:22px}.st p{color:var(--mut);font-size:15.5px;margin:8px 0 0}
.types{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.ty{border:1px solid var(--line);border-radius:22px;padding:28px;display:flex;justify-content:space-between;gap:20px;transition:.3s}.ty:hover{border-color:var(--acc)}
.ty h3{color:var(--navy);font-size:21px}.ty p{color:var(--mut);margin:6px 0 0;font-size:15.5px}.ty span{font-size:13px;font-weight:600;color:var(--acc);white-space:nowrap}
.std{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.sd{background:var(--paper);border-radius:22px;padding:26px}.sd b{font-family:var(--d);font-size:24px;color:var(--navy);letter-spacing:-.02em}.sd p{margin:8px 0 0;color:var(--mut);font-size:15px}
.send{display:grid;grid-template-columns:.9fr 1.1fr;gap:60px;align-items:start;background:var(--paper);border-radius:32px;padding:clamp(30px,5vw,64px)}
.send h2{color:var(--navy);font-size:clamp(34px,3.6vw,56px)}.send ul{list-style:none;padding:0;margin:0;columns:2;gap:30px}.send li{padding:12px 0 12px 34px;position:relative;break-inside:avoid;border-bottom:1px solid var(--line)}
.send li:before{content:"";position:absolute;left:0;top:17px;width:18px;height:18px;border-radius:6px;background:var(--acc);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M4 10l4 4 8-8' stroke='%23000' stroke-width='3' fill='none'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M4 10l4 4 8-8' stroke='%23000' stroke-width='3' fill='none'/%3E%3C/svg%3E") center/contain no-repeat}
.faq details{border-top:1px solid var(--line);padding:24px 0}.faq summary{font-family:var(--d);font-weight:600;font-size:22px;color:var(--navy);cursor:pointer;list-style:none;display:flex;justify-content:space-between;letter-spacing:-.02em}
.faq summary:after{content:"+";color:var(--acc);font-size:28px;line-height:1}.faq details[open] summary:after{content:"–"}.faq p{color:var(--mut);margin:12px 0 0;max-width:820px}
@media(max-width:980px){.nv,.hd .ph{display:none}.hero .w,.phero .w,.sfn .w,.mat .w,.hdl,.intro,.send,.cta .box{grid-template-columns:1fr}.hero{padding-top:120px}.stage{order:-1}
.facts .w{grid-template-columns:1fr 1fr}.bento{grid-template-columns:1fr 1fr}.tile--big,.tile--s,.tile--m{grid-column:span 2}.tile--big{min-height:520px}.sup,.ig,.steps,.std{grid-template-columns:1fr 1fr}.types{grid-template-columns:1fr}
.ticks{position:static;margin-top:30px}.ticks .w{flex-wrap:wrap}.ft .w{grid-template-columns:1fr 1fr}.send ul{columns:1}.phero .stage{order:-1}}
@media(max-width:600px){.sup,.ig,.steps,.std,.facts .w{grid-template-columns:1fr}.bento{grid-template-columns:1fr}.tile--big,.tile--s,.tile--m{grid-column:span 1}.specs{grid-template-columns:1fr 1fr}.hd{top:10px}.hd .bar{height:62px}.hd .btn{display:none}.hd .rt .btn--n{display:inline-flex}}
/* products menu: master-detail picker */
.nv .mi{position:relative}.nv .mi>a:after{content:"";display:inline-block;width:6px;height:6px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);margin:0 0 3px 9px;opacity:.6}
.pm{position:absolute;left:0;right:0;top:calc(100% + 10px);background:#fff;border-radius:24px;box-shadow:0 40px 80px -30px rgba(0,19,43,.55);display:grid;grid-template-columns:300px 1fr;overflow:hidden;opacity:0;visibility:hidden;transform:translateY(8px);transition:.3s}
.hd.open .pm{opacity:1;visibility:visible;transform:none}
.pm .ls{padding:16px;background:var(--paper)}
.pm .sw{display:flex;background:#fff;border-radius:12px;padding:4px;margin-bottom:12px}.pm .sw button{flex:1;font:600 14px var(--b);border:0;background:none;padding:10px;border-radius:9px;cursor:pointer;color:var(--mut)}.pm .sw button.on{background:var(--navy);color:#fff}
.pm .ls a{display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border-radius:12px;font-weight:600;font-size:15.5px;color:var(--ink)}.pm .ls a:after{content:"→";opacity:0;transition:.2s;color:var(--acc)}
.pm .ls a.on{background:#fff;color:var(--navy);box-shadow:0 8px 20px -12px rgba(0,19,43,.35)}.pm .ls a.on:after{opacity:1}
.pm .grp{display:none}.pm .grp.on{display:block}
.pm .pv{display:grid;grid-template-columns:1.1fr 1fr;gap:10px;padding:26px 30px 26px 10px;align-items:center;min-height:380px}
.pm .pv .img{position:relative;height:330px;border-radius:20px;background:radial-gradient(60% 60% at 50% 50%,rgba(0,166,214,.18),transparent 70%)}.pm .pv img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transition:opacity .25s}
.pm .pv h3{color:var(--navy);font-size:32px}.pm .pv p{color:var(--mut);margin:10px 0 18px}
.pm .pv dl{margin:0 0 22px;display:grid;gap:0}.pm .pv dl div{display:flex;justify-content:space-between;gap:16px;padding:10px 0;border-top:1px solid var(--line);font-size:14.5px}.pm .pv dt{color:var(--mut)}.pm .pv dd{margin:0;font-weight:600;color:var(--navy);text-align:right}
.pm .pv .lk{display:flex;gap:16px;align-items:center}.pm .pv .lk a.t{font-weight:600;color:var(--navy);border-bottom:2px solid var(--acc)}
/* materials browser */
.mb{display:grid;grid-template-columns:380px 1fr;gap:40px;align-items:start}
.mb .q{position:sticky;top:120px;background:var(--navy);color:#fff;border-radius:26px;padding:30px}
.mb .q h3{font-size:24px}.mb .q p{color:#B8C6D8;font-size:15px;margin:8px 0 20px}
.mb .q button{display:inline-flex;width:auto;margin-right:4px;align-items:center;gap:12px;text-align:left;font:600 14px var(--b);color:#D7E2EE;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:999px;padding:10px 14px;margin-bottom:8px;cursor:pointer;transition:.25s}
.mb .q button:before{content:"";width:9px;height:9px;border-radius:50%;border:2px solid currentColor;flex:none}
.mb .q button.on{background:#fff;color:var(--navy)}.mb .q button.on:before{background:var(--acc);border-color:var(--acc)}
.gg{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.gc{position:relative;border:1px solid var(--line);border-radius:22px;padding:24px;background:#fff;transition:opacity .35s,transform .35s,box-shadow .35s,border-color .35s;min-height:200px;display:flex;flex-direction:column}
.gc .fm{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--acc)}.gc h3{color:var(--navy);margin:10px 0 6px;font-size:24px}.gc p{margin:0;color:var(--mut);font-size:14.5px;flex:1}
.gc .pr{display:flex;align-items:center;gap:10px;margin-top:18px;font-size:13px;color:var(--mut)}.gc .pr i{flex:1;height:6px;border-radius:3px;background:var(--paper);overflow:hidden;position:relative}.gc .pr i:after{content:"";position:absolute;inset:0;width:var(--v);background:linear-gradient(90deg,#7FD3EA,var(--acc),var(--navy));border-radius:3px}.gc .pr b{color:var(--navy);font-size:15px}
.gc .ar{position:absolute;right:20px;top:20px;width:34px;height:34px;border-radius:50%;background:var(--paper);display:grid;place-items:center;color:var(--navy);transition:.3s}
.gg.f .gc:not(.gc--cta){opacity:.28;transform:scale(.97)}.gg.f .gc.hit{opacity:1;transform:none;border-color:var(--acc);box-shadow:0 24px 50px -30px rgba(0,166,214,.7)}.gg.f .gc.hit .ar{background:var(--acc);color:#fff}
/* product hero datasheet card */
.ds{position:relative;flex:none;width:280px;align-self:center;background:rgba(255,255,255,.97);color:var(--ink);border-radius:22px;padding:22px;box-shadow:0 40px 70px -30px rgba(0,0,0,.6);z-index:2}
.ds .hd2{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}.ds .hd2 b{font-family:var(--d);font-size:19px;color:var(--navy);letter-spacing:-.02em}.ds .hd2 span{font-size:12px;font-weight:700;color:#fff;background:var(--acc);padding:4px 9px;border-radius:7px;letter-spacing:.08em}
.ds div.r{display:grid;grid-template-columns:22px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--line);align-items:start}.ds svg{width:22px;height:22px;stroke:var(--acc);fill:none;stroke-width:1.8}
.ds small{display:block;color:var(--mut);font-size:12.5px}.ds strong{display:block;color:var(--navy);font-size:15px;font-weight:650}
.ds a{display:flex;justify-content:center;margin-top:12px;padding:12px;border-radius:12px;background:var(--navy);color:#fff;font-weight:600;font-size:14.5px}
@media(max-width:980px){.pst{flex-direction:column}.mb{grid-template-columns:1fr}.mb .q{position:static}.gg{grid-template-columns:1fr 1fr}.ds{position:relative;left:0;bottom:0;width:auto;margin-top:10px}.pm{display:none}}
@media(max-width:600px){.gg{grid-template-columns:1fr}}

/* product index */
.px{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:start}
.px .gl{margin-bottom:34px}.px .gl>span{display:block;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin-bottom:6px}
.px .it{display:grid;grid-template-columns:1fr auto 30px;gap:20px;align-items:center;padding:20px 6px;border-top:1px solid var(--line);transition:background .25s,padding .25s}
.px .it:last-child{border-bottom:1px solid var(--line)}
.px .it h3{color:var(--navy);font-size:clamp(20px,1.6vw,25px)}.px .it p{margin:3px 0 0;color:var(--mut);font-size:15px}.px .it em{font-style:normal;font-size:13px;font-weight:600;color:var(--navy);background:var(--paper);padding:6px 10px;border-radius:8px;white-space:nowrap}
.px .it i{font-style:normal;color:var(--acc);font-size:20px;opacity:.35;transition:.25s}.px .it.on{background:var(--paper);padding-left:18px;border-radius:14px}.px .it.on i{opacity:1;transform:translateX(4px)}
.px .it img{display:none}
.px .pvw{position:sticky;top:110px;border-radius:30px;background:radial-gradient(60% 55% at 50% 45%,rgba(0,166,214,.3),transparent 70%),linear-gradient(160deg,#012550,#00132B);color:#fff;padding:30px;min-height:560px;display:flex;flex-direction:column;justify-content:flex-end;overflow:hidden}
.px .pvw .im{position:absolute;inset:20px 20px 170px}.px .pvw .im img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45));transition:opacity .35s}
.px .pvw h3{font-size:30px;position:relative}.px .pvw dl{position:relative;margin:14px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.px .pvw dl div{border-top:1px solid rgba(255,255,255,.18);padding-top:10px}.px .pvw dt{font-size:12.5px;color:#8FA3BC}.px .pvw dd{margin:2px 0 0;font-weight:600;font-size:14.5px}
@media(max-width:980px){.px{grid-template-columns:1fr}.px .pvw{display:none}.px .it{grid-template-columns:72px 1fr 24px}.px .it img{display:block;width:72px;height:60px;object-fit:contain;background:var(--paper);border-radius:12px}.px .it em{display:none}}

.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.pnl{border-radius:30px;overflow:hidden;background:var(--paper);display:flex;flex-direction:column}
.pnl .ph2{aspect-ratio:16/9;overflow:hidden}.pnl .ph2 img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}.pnl:hover .ph2 img{transform:scale(1.04)}
.pnl .tx2{padding:30px 32px 26px}.tag2{display:inline-block;font-size:12.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#fff;background:var(--acc);padding:6px 11px;border-radius:8px}
.pnl h3{font-size:clamp(28px,2.4vw,38px);color:var(--navy);margin:16px 0 8px}.pnl .tx2>p{color:var(--mut);margin:0 0 18px}
.pr2{display:grid;grid-template-columns:minmax(0,1fr) 24px;gap:2px 16px;padding:15px 0;border-top:1px solid var(--line);align-items:center}
.pr2 b{font-size:17px;color:var(--navy)}.pr2 span{grid-column:1;font-size:14.5px;color:var(--mut)}.pr2 i{grid-row:1/3;grid-column:2;font-style:normal;color:var(--acc);transition:transform .25s}.pr2:hover i{transform:translateX(5px)}.pr2:hover b{color:var(--acc)}
.pnl--d{background:linear-gradient(160deg,#012550,#00132B)}.pnl--d h3,.pnl--d .pr2 b{color:#fff}.pnl--d .tx2>p,.pnl--d .pr2 span{color:#A9B9CD}.pnl--d .pr2{border-color:rgba(255,255,255,.12)}
@media(max-width:980px){.two{grid-template-columns:1fr}}

'''
JS = r'''<script>
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
document.querySelectorAll('.rv,.pren').forEach(el=>io.observe(el));
const hd=document.querySelector('.hd');addEventListener('scroll',()=>hd.classList.toggle('sm',scrollY>40),{passive:true});

const hd2=document.querySelector('.hd'),mi=document.querySelector('.nv .mi');if(mi){mi.addEventListener('mouseenter',()=>hd2.classList.add('open'));hd2.addEventListener('mouseleave',()=>hd2.classList.remove('open'));if(location.hash=='#menu')hd2.classList.add('open');}
document.querySelectorAll('.pm .sw button').forEach((b,i)=>b.addEventListener('click',()=>{document.querySelectorAll('.pm .sw button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.pm .grp').forEach((g,j)=>g.classList.toggle('on',j===i));const f=document.querySelectorAll('.pm .grp')[i].querySelector('a');f&&f.dispatchEvent(new Event('mouseenter'))}));
document.querySelectorAll('.pm .ls a').forEach(a=>a.addEventListener('mouseenter',()=>{document.querySelectorAll('.pm .ls a').forEach(x=>x.classList.toggle('on',x===a));const d=JSON.parse(a.dataset.p),pv=document.querySelector('.pm .pv');pv.querySelector('img').src=d.i;pv.querySelector('h3').textContent=d.n;pv.querySelector('p').textContent=d.d;pv.querySelector('dl').innerHTML=d.f.map(x=>'<div><dt>'+x[0]+'</dt><dd>'+x[1]+'</dd></div>').join('')}));
document.querySelectorAll('.mb .q button').forEach(b=>b.addEventListener('click',()=>{const on=!b.classList.contains('on');document.querySelectorAll('.mb .q button').forEach(x=>x.classList.remove('on'));const gg=document.querySelector('.gg');gg.classList.toggle('f',on);if(on){b.classList.add('on');const k=b.dataset.k;gg.querySelectorAll('.gc').forEach(c=>c.classList.toggle('hit',c.dataset.k.split(' ').includes(k)))}}));

document.querySelectorAll('.px .it').forEach(a=>a.addEventListener('mouseenter',()=>{document.querySelectorAll('.px .it').forEach(x=>x.classList.toggle('on',x===a));const d=JSON.parse(a.dataset.p),pv=document.querySelector('.px .pvw');pv.querySelector('img').src=d.i;pv.querySelector('h3').textContent=d.n;pv.querySelector('dl').innerHTML=d.f.map(x=>'<div><dt>'+x[0]+'</dt><dd>'+x[1]+'</dd></div>').join('')}));
document.querySelectorAll('[data-pick]').forEach(bar=>{const box=document.querySelector(bar.dataset.pick);
 bar.querySelectorAll('button').forEach((b,i)=>b.addEventListener('click',()=>{const s=box.querySelector('.cas3d__sel');if(!s)return;s.value=i;s.dispatchEvent(new Event('change'));bar.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));clearInterval(bar._t)}));
 if(bar.dataset.auto){let k=0;bar._t=setInterval(()=>{const s=box.querySelector('.cas3d__sel');if(!s)return;k=(k+1)%s.options.length;s.value=k;s.dispatchEvent(new Event('change'));bar.querySelectorAll('button').forEach((x,j)=>x.classList.toggle('on',j===k))},7000)}});
</script><script src="assets/cas3d.js" defer></script>'''
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Instrument+Sans:wght@400..700&display=swap" rel="stylesheet">'
HEAD = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title>' + FONTS + '<style>{css}</style></head><body>' + '''
<header class="hd"><div class="w"><div class="bar"><a class="lg" href="home.html"><img src="assets/cas-logo.webp" alt="CAS Pipefit"></a>
<nav class="nv"><span class="mi"><a href="#">Products</a></span><a href="#">Materials</a><a href="#">Industries</a><a href="#">Resources</a><a href="#">Company</a></nav>
<div class="rt"><a class="ph" href="#">+91 90811 13301</a><a class="btn" href="#">Send a drawing <i>→</i></a></div></div>%%MENU%%</div></header>'''
FOOT = '''<footer class="ft"><div class="w"><div><span class="lg2"><img src="assets/cas-logo.webp" alt="CAS Pipefit"></span><div class="tg">Trust is our value.<br>Excellence is our promise.</div></div>
<div><b>Fabrication</b><a href="#">SFN &amp; data centre piping</a><a href="#">Piping spools</a><a href="#">Headers</a><a href="#">Nozzles</a><a href="#">Strainers</a></div>
<div><b>Supply</b><a href="#">Flanges</a><a href="#">Buttweld fittings</a><a href="#">Pipes &amp; tubes</a><a href="#">3-A sanitary fittings</a></div>
<div><b>CAS Pipefit Pvt. Ltd.</b>Umbergaon, Valsad<br>Gujarat, India<a href="#" style="margin-top:12px;color:#fff">+91 90811 13301</a><a href="#">Privacy · Terms · Blog</a></div></div></footer>''' + JS + '</body></html>'

IC = {
 'Oil &amp; Gas': '<path d="M24 6c6 9 12 15 12 23a12 12 0 0 1-24 0c0-8 6-14 12-23z"/><path d="M18 31a6 6 0 0 0 6 6"/>',
 'Chemical &amp; Petrochemical': '<path d="M19 6h10M21 6v13L10 38a3 3 0 0 0 3 4h22a3 3 0 0 0 3-4L27 19V6"/><path d="M14 30h20"/>',
 'Pharmaceutical &amp; Biotech': '<rect x="8" y="18" width="32" height="13" rx="6.5" transform="rotate(-35 24 24)"/><path d="M19 17l10 14"/>',
 'Food, Dairy &amp; Beverage': '<path d="M16 6h16l-2 8 4 6v22H14V20l4-6z"/><path d="M14 28h20"/>',
 'Process Industries &amp; EPC': '<circle cx="24" cy="24" r="7"/><path d="M24 5v6M24 37v6M5 24h6M37 24h6M10.6 10.6l4.2 4.2M33.2 33.2l4.2 4.2M10.6 37.4l4.2-4.2M33.2 14.8l4.2-4.2"/>',
 'Data Centre Cooling': '<rect x="8" y="6" width="32" height="12" rx="2"/><rect x="8" y="22" width="32" height="12" rx="2"/><path d="M14 12h4M14 28h4M24 38v5M20 43h8"/>',
}
IND = [('Oil &amp; Gas', 'Sour, chloride and high-pressure lines'), ('Chemical &amp; Petrochemical', 'Acids, solvents and hot service'), ('Pharmaceutical &amp; Biotech', 'Clean, documented process piping'),
       ('Food, Dairy &amp; Beverage', 'Hygienic lines and CIP headers'), ('Process Industries &amp; EPC', 'Packages built to the EPC spec'), ('Data Centre Cooling', 'SFN loops for liquid cooling')]


import json
FAB = [('SFN &amp; Data Centre Piping', 't-sfn-data-centre.png', 'Coolant spools and manifolds for liquid-cooled data halls.', [('Grades', 'SS 304, 316, 316L'), ('Sizes', '½" to 48"'), ('Scope', 'Spools, headers, skids')]),
 ('Piping Spools', 't-piping-spools.png', 'Cut, welded and checked to your isometrics.', [('Sizes', '½" to 48" NPS'), ('Welding', 'Manual &amp; orbital TIG'), ('Checks', 'Linear checking, hydrotest on request')]),
 ('Headers', 't-headers-manifolds.png', 'Branches and connections set to your layout.', [('Size', 'Up to 48" NPS'), ('Branches', 'Tees, weldolets, extruded'), ('Service', 'Process, utility, cooling')]),
 ('Nozzles', 't-nozzles.png', 'Set-on, set-in and long weld neck nozzles.', [('Sizes', '½" to 48"'), ('Types', 'Set-on, set-in, long weld neck'), ('Ends', 'Flanged or weld-end')]),
 ('Strainers', 't-strainers.png', 'Y, T and basket types that protect your pumps.', [('Types', 'Y, T and basket'), ('Screen', 'Perforated or mesh'), ('Ends', 'Flanged or weld-end')])]
SUP = [('Flanges', 't-flanges.png', 'Supplied loose or welded into your spools.', [('Types', 'WN, SO, blind, SW, threaded, LJ'), ('Standards', 'ASME and EN')]),
 ('Buttweld Fittings', 't-buttweld-fittings.png', 'Elbows, tees, reducers, caps and stub ends.', [('Types', 'Elbows, tees, reducers, caps, stub ends')]),
 ('Stainless Steel Pipes &amp; Tubes', 't-pipes-tubes.png', 'Seamless and welded pipe and tube.', [('Sizes', '½" to 48"'), ('Form', 'Seamless and welded')]),
 ('3-A Sanitary Fittings', 't-sanitary-fittings.png', 'Clamp and weld-end hygienic fittings.', [('Ends', 'Clamp and weld-end')])]
def _a(x, on=False):
    n, i, d, f = x; dp = json.dumps({'n': n.replace('&amp;', '&'), 'i': 'assets/' + i, 'd': d, 'f': [[a, b.replace('&amp;', '&')] for a, b in f]}).replace('"', '&quot;')
    return f'<a href="#"{" class=on" if on else ""} data-p="{dp}">{n}</a>'
f0 = FAB[0]
MENU = ('<div class="pm"><div class="ls"><div class="sw"><button class="on">We fabricate</button><button>We supply</button></div>'
  + '<div class="grp on">' + ''.join(_a(x, i == 0) for i, x in enumerate(FAB)) + '</div><div class="grp">' + ''.join(_a(x) for x in SUP) + '</div></div>'
  + f'<div class="pv"><div class="img"><img src="assets/{f0[1]}" alt=""></div><div><h3>{f0[0]}</h3><p>{f0[2]}</p><dl>' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in f0[3]) + '</dl><div class="lk"><a class="btn" href="#">Open product <i>→</i></a><a class="t" href="#">All products</a></div></div></div></div>')
def head(t): return HEAD.format(t=t, css=CSS).replace('%%MENU%%', MENU)

G = [('Austenitic', 'SS 304 / 304L', 'The everyday austenitic grade', 19, 'gen cool food caus'), ('Austenitic', 'SS 316 / 316L', 'Molybdenum added for chlorides', 24, 'gen cool chl food pharma caus'),
 ('Duplex', 'Duplex 2205', 'Twice the strength of 316L', 35, 'chl sour press'), ('Super duplex', 'Super Duplex 2507', 'Seawater and high-chloride service', 42, 'sea sour press'),
 ('Super duplex', 'UNS S32760', 'Super duplex with Cu and W', 41, 'sea sour press'), ('Nickel alloy', 'Alloy 625', 'Heat, pressure and seawater', 0, 'sea sour acid heat press'),
 ('Nickel alloy', 'Alloy C276', 'Strong acids and oxidisers', 0, 'sour hcl acid oxid'), ('Nickel alloy', 'Alloy C22', 'Mixed acids, pitting resistance', 0, 'acid oxid'),
 ('Nickel alloy', 'Alloy 400', 'Nickel-copper for seawater', 0, 'sea hcl caus'), ('Nickel alloy', 'Alloy 600', 'High-temperature oxidation', 0, 'caus heat')]
SERV = [('gen', 'General process and utilities'), ('cool', 'Cooling water and data centre coolant'), ('food', 'Food, dairy and beverage'), ('pharma', 'Pharma, purified water and clean steam'),
 ('chl', 'Chlorides and brackish water'), ('sea', 'Seawater'), ('sour', 'Sour service (H2S)'), ('press', 'High pressure, thinner wall'),
 ('acid', 'Sulphuric and mixed acids'), ('hcl', 'Hydrochloric and hydrofluoric acid'), ('oxid', 'Oxidisers and chlorine media'), ('caus', 'Caustic and alkalis'), ('heat', 'High temperature')]
def mats():
    cards = ''.join(f'<a class="gc rv" href="#" data-k="{k}"><span class="ar">→</span><span class="fm">{fm}</span><h3>{n}</h3><p>{d}</p>'
                    + (f'<div class="pr">PREN<i style="--v:{v/45*100:.0f}%"></i><b>{v}</b></div>' if v else '<div class="pr">Nickel base<i style="--v:0%"></i></div>') + '</a>' for fm, n, d, v, k in G)
    qs = ''.join(f'<button data-k="{k}">{t}</button>' for k, t in SERV)
    cards += '<a class="gc gc--cta rv" href="#" data-k="all" style="grid-column:span 2;background:var(--navy);border-color:var(--navy)"><span class="ar">→</span><span class="fm">Not sure?</span><h3 style="color:#fff">Send the service conditions.</h3><p style="color:#B8C6D8">Fluid, temperature, pressure and chlorides. We suggest the grade and quote.</p></a>'
    return (f'<section class="sec"><div class="w"><div class="hdl rv"><div><span class="eb">Materials</span><h2 style="color:var(--navy)">Choose by what the line carries.</h2></div><p>Tell us the service and we suggest the grade. Tap a condition to see the grades we usually weld for it.</p></div>'
            f'<div class="mb"><div class="q rv"><h3>What does your line carry?</h3><p>Pick a service. Pick it again to clear.</p>{qs}</div><div class="gg">{cards}</div></div>'
            '<p style="color:var(--mut);font-size:14px;margin-top:22px">Typical PREN = Cr + 3.3Mo + 16N. Higher resists chlorides better. Final grade selection stays with your design engineer.</p></div></section>')

def pindex():
    def rows(L):
        return ''.join(f'<a class="pr2" href="{"spools.html" if n == "Piping Spools" else "#"}"><b>{n}</b><span>{d}</span><i>→</i></a>' for n, i, d, f in L)
    return ('<section class="sec"><div class="w"><div class="hdl rv"><div><span class="eb">Products</span><h2 style="color:var(--navy)">Two ways to buy from us.</h2></div><p>Send a drawing and we build the assembly. Or buy the components that go into it.</p></div>'
      '<div class="two"><div class="pnl pnl--d rv"><div class="ph2"><img src="assets/ph-piping-spool.webp" alt="Stainless steel piping spool"></div><div class="tx2"><span class="tag2">We fabricate</span><h3>Built to your drawing</h3><p>Welded, checked against your isometric and documented in our Umbergaon workshop.</p>' + rows(FAB) + '</div></div>'
      '<div class="pnl rv"><div class="ph2"><img src="assets/ph-flange-trio.webp" alt="Stainless steel flanges"></div><div class="tx2"><span class="tag2">We supply</span><h3>Components to spec</h3><p>Flanges, fittings, pipe and tube, supplied loose or welded into your spools.</p>' + rows(SUP) + '</div></div></div></div></section>')

def home():
    tiles = f'''<a class="tile tile--big rv" href="#"><img src="assets/t-sfn-data-centre.png" alt=""><span class="go">→</span><div class="t"><span class="pill">Data centres</span><h3>SFN &amp; Data Centre Piping</h3><p>{P['sfn-data-centre']['lead'] if 'sfn-data-centre' in P else ''}</p></div></a>'''
    for s, im, dd in [('piping-spools', 't-piping-spools.png', 'Cut, welded and checked to your isometrics.'), ('headers-manifolds', 't-headers-manifolds.png', 'Branches and connections set to your layout.'), ('nozzles', 't-nozzles.png', 'Set-on, set-in and long weld neck nozzles.'), ('strainers', 't-strainers.png', 'Y, T and basket types that protect your pumps.')]:
        cls = 'tile--s' if s in ('piping-spools', 'headers-manifolds') else 'tile--m'
        tiles += f'<a class="tile {cls} rv" href="spools.html"><img src="assets/{im}" alt=""><span class="go">→</span><div class="t"><h3>{P[s]["name"]}</h3><p>{dd}</p></div></a>'
    tiles += '<a class="tile tile--m rv" href="#" style="background:var(--acc)"><div class="t"><h3 style="color:#fff;font-size:30px">Have an isometric?</h3><p style="color:#E6F7FC">Send it as it is. We check it, flag clashes and quote.</p></div><span class="go">→</span></a>'
    sup = ''.join(f'<a class="sp rv" href="#"><div class="im"><img src="assets/{im}" alt=""></div><h3>{P[s]["name"]}</h3><p>{d}</p></a>' for s, im, d in [
        ('flanges', 'ph-flange-trio.webp', 'WN, slip-on, blind, socket weld, threaded, lap joint'), ('buttweld-fittings', 'ph-buttweld-fittings.webp', 'Elbows, tees, reducers, caps and stub ends'),
        ('pipes-tubes', 't-pipes-tubes.png', 'Seamless and welded, ½" to 48"'), ('sanitary-fittings', 't-sanitary-fittings.png', 'Clamp and weld-end hygienic fittings')])
    ind = ''.join(f'<a class="ic rv" href="#"><svg viewBox="0 0 48 48">{IC[n]}</svg><div><h3>{n}</h3><p>{d}</p></div></a>' for n, d in IND)
    pren = ''.join(f'<div class="r"><span>{g}</span><div class="bar"><i style="--v:{v/45*100:.0f}%"></i></div><b>{v}</b></div>' for g, v in [('304L', 19), ('316L', 24), ('2205', 35), ('2507', 42), ('S32760', 41)])
    picks = ''.join(f'<button{" class=on" if i == 0 else ""}>{n}</button>' for i, n in enumerate(['SFN header', 'Piping spool', 'Header', 'Strainer', 'Nozzle', 'Flanges']))
    b = head('CAS Pipefit · mockup v2: home') + f'''
<section class="hero"><div class="w"><div>
 <span class="eb">Stainless piping fabrication · Umbergaon</span>
 <h1 style="margin-top:28px">Built on experience. <em>Driven by engineering.</em> Defined by precision.</h1>
 <p class="lead">CAS Pipefit turns your drawings into inspection-ready piping spools, headers and assemblies in stainless steel, duplex and nickel alloys, for oil &amp; gas, chemical, pharmaceutical, food and data centre projects.</p>
 <div class="ctas"><a class="btn" href="#">Request a quotation <i>→</i></a><a class="btn btn--g" href="#">Explore products</a></div>
 <div class="motto"><b>Trust is our value.</b> Excellence is our promise.</div>
</div><div class="stage"><div class="ring"></div><div class="cas3d" id="hero3d" data-model="showcase" data-aspect="0.86"><div class="cas3d__stage"></div></div>
 <div class="picker" data-pick="#hero3d" data-auto="1">{picks}</div><div class="cap">Real 3D. Drag to turn it.</div></div></div>
</section>
<section class="sec sfn"><div class="w"><div class="rv"><span class="eb">Data centre cooling</span><h2>Coolant piping, ready to connect on arrival.</h2>
 <p>Prefabricated stainless steel spools, headers, manifolds and skids for the Secondary Fluid Network that carries coolant to racks and CDUs.</p>
 <ul class="ok"><li>Branch pitch matched to your rack layout</li><li>An isolation valve at every rack branch</li><li>Cleaned, dried and capped before dispatch</li></ul>
 <a class="btn" href="#">See SFN piping <i>→</i></a></div>
 <div class="vis rv"><img src="assets/t-sfn-data-centre.png" alt=""><div class="bdg"><b>SS 304, 316, 316L</b>Spools, headers and skids, ½" to 48"</div></div></div></section>
<section class="sec ind"><div class="w"><div class="hdl rv"><div><span class="eb">Your plant</span><h2>Which service is it for?</h2></div><p>Pick your industry to see the products and grades we usually build for it.</p></div><div class="ig">{ind}</div></div></section>
{pindex()}
{mats()}
<section class="proof"><div class="w"><div class="hdl rv" style="margin-bottom:40px"><div><span class="eb">Why buyers trust us</span><h2>Checked before it leaves.</h2></div><p>Every spool is welded, measured against your drawing and documented in our own facility.</p></div></div>
<div class="facts"><div class="w">
 <div class="fact rv"><div class="n">40<small>+ yrs</small></div><p>Collective industry experience in our team</p></div>
 <div class="fact rv"><div class="n">TIG</div><p>Manual and orbital welding, purged with inert gas</p></div>
 <div class="fact rv"><div class="n">1:1</div><p>Linear checking of every spool against your drawing</p></div>
 <div class="fact rv"><div class="n">½–48<small>in</small></div><p>Pipe sizes, fabricated in our own Umbergaon workshop</p></div>
</div></div></section>
<div id="how-we-work">{HW}</div>
<section class="sec cta" style="padding-top:clamp(80px,9vw,130px)"><div class="w"><div class="box rv"><div><span class="eb">Start here</span><h2 style="margin-top:20px">Send us your isometric.</h2></div>
 <div><p>Drawing, line list or a sketch. We reply with a clear technical quotation.</p><div class="ctas"><a class="btn" href="#">Request a quotation <i>→</i></a><a class="btn btn--g" href="#">WhatsApp us</a></div></div></div></div></section>
''' + FOOT
    open(f'{OUT}/home.html', 'w').write(b)

def spools():
    p = P['piping-spools']; fn, cap, items = geometry.GEO['piping-spools']
    specs = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in p['tiles'][:3])
    steps = ''.join(f'<div class="st rv"><h3>{t}</h3><p>{d}</p></div>' for t, d in p['make'][:6])
    types = ''.join(f'<div class="ty rv"><div><h3>{a}</h3><p>{b_}</p></div><span>{c}</span></div>' for a, b_, c in p['types'])
    stds = ''.join(f'<div class="sd rv"><b>{a}</b><p>{b_}</p></div>' for a, b_ in p['standards'][:6])
    ck = ''.join(f'<li>{x}</li>' for x in p['checklist'])
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(p['faq'][:5]))
    dims = ''.join(f'<div class="sd rv"><b style="font-size:20px">{t}</b><p>{d}</p></div>' for t, d in items)
    intro = p['intro']
    vb = ''.join(f'<button{" class=on" if i == 0 else ""}>{n}</button>' for i, n in enumerate(['Branch spool with elbow', 'Straight flanged spool']))
    b = head('CAS Pipefit · mockup v2: piping spools') + f'''
<section class="phero"><div class="w"><div><div class="crumb"><a href="home.html">Home</a> &nbsp;/&nbsp; Fabrication &nbsp;/&nbsp; Piping spools</div>
 <span class="eb">We fabricate</span><h1 style="margin-top:24px">Piping spools, fabricated to your drawing.</h1><p class="lead">{p['lead']}</p>
 <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#">Send your isometric <i>→</i></a><a class="btn btn--g" href="#">WhatsApp us</a></div></div>
 <div class="stage pst" style="padding-bottom:70px"><div class="v"><div class="ring"></div><div class="cas3d" id="p3d" data-model="piping-spools" data-aspect="0.8"><div class="cas3d__stage"></div></div><div class="vbar" data-pick="#p3d">{vb}</div><div class="cap">Drag to turn. Pick a type above.</div></div><div class="ds"><div class="hd2"><b>Quick spec</b><span>SPOOLS</span></div><div class="r"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/></svg><div><small>Pipe size</small><strong>½" to 48" NPS</strong></div></div><div class="r"><svg viewBox="0 0 24 24"><path d="M4 20l7-7M13 11l3-8 5 5-8 3"/></svg><div><small>Welding</small><strong>Manual &amp; orbital TIG</strong></div></div><div class="r"><svg viewBox="0 0 24 24"><path d="M3 12h18M3 8v8M21 8v8M8 10v4M13 10v4M18 10v4"/></svg><div><small>Checks</small><strong>Linear checking, hydrotest on request</strong></div></div><a href="#">Ask for this spec →</a></div></div></div></section>
<div class="sub"><div class="w"><div class="in"><a class="on" href="#ov">Overview</a><a href="#dim">Dimensions</a><a href="#make">How we build it</a><a href="#types">Types</a><a href="#std">Standards</a><a href="#send">What to send</a><a href="#faq">Questions</a></div></div></div>
<section class="ps" id="ov"><div class="w"><div class="intro rv"><div class="big">{intro[0]}</div><div>{''.join(f'<p>{x}</p>' for x in intro[1:3])}</div></div></div></section>
<section class="ps" id="dim"><div class="w"><div class="hdl rv"><div><span class="eb">Dimensions</span><h2 style="color:var(--navy)">What we measure on every spool.</h2></div><p>{cap}</p></div><div class="std">{dims}</div></div></section>
<section class="ps" id="make"><div class="w"><div class="hdl rv"><div><span class="eb">How we build it</span><h2 style="color:var(--navy)">From isometric to tagged spool.</h2></div><p>Every step happens under one roof, so nothing is lost between workshop and paperwork.</p></div><div class="steps">{steps}</div></div></section>
<section class="ps" id="types"><div class="w"><div class="hdl rv"><div><span class="eb">Types</span><h2 style="color:var(--navy)">What we fabricate.</h2></div></div><div class="types">{types}</div></div></section>
<section class="ps" id="std"><div class="w"><div class="hdl rv"><div><span class="eb">Standards</span><h2 style="color:var(--navy)">Codes we work to.</h2></div></div><div class="std">{stds}</div></div></section>
<section class="ps" id="send"><div class="w"><div class="send rv"><div><span class="eb">What to send</span><h2 style="margin:18px 0 26px">For a fast, accurate quote.</h2><a class="btn btn--n" href="#">Send your enquiry <i>→</i></a></div><ul>{ck}</ul></div></div></section>
<section class="ps faq" id="faq" style="padding-bottom:120px"><div class="w"><div class="hdl rv"><div><span class="eb">Questions</span><h2 style="color:var(--navy)">Asked by engineers.</h2></div></div>{faq}</div></section>
''' + FOOT
    open(f'{OUT}/spools.html', 'w').write(b)

home(); spools(); print('ok')

def board():
    b = head('CAS Pipefit · mockup v2: visual system') + '''<style>.bd{padding:150px 0 100px}.bd h2{color:var(--navy)}.row{display:grid;grid-template-columns:220px 1fr;gap:40px;padding:40px 0;border-top:1px solid var(--line)}.row>b{font-family:var(--d);font-size:22px;color:var(--navy)}
.sw2{display:flex;gap:14px;flex-wrap:wrap}.sw2 div{width:150px;border-radius:18px;overflow:hidden;border:1px solid var(--line)}.sw2 i{display:block;height:90px}.sw2 span{display:block;padding:10px 12px;font-size:13px;color:var(--mut)}.sw2 strong{display:block;color:var(--ink)}
.ts div{display:flex;align-items:baseline;gap:24px;padding:8px 0}.ts small{width:150px;color:var(--mut);font-size:13px;flex:none}
.sp2{display:flex;align-items:flex-end;gap:14px}.sp2 div{background:var(--acc);border-radius:6px;width:40px;opacity:.85}.sp2 span{display:block;font-size:12px;color:var(--mut);text-align:center;margin-top:6px}
.mo{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.mo div{background:var(--paper);border-radius:20px;padding:22px}.mo b{color:var(--navy);display:block;margin-bottom:6px}.mo p{margin:0;color:var(--mut);font-size:15px}
.demo{height:8px;border-radius:4px;background:var(--line);margin-top:14px;overflow:hidden}.demo i{display:block;height:100%;width:40%;background:var(--acc);border-radius:4px;animation:dm 2.4s cubic-bezier(.2,.7,.2,1) infinite alternate}@keyframes dm{to{width:100%}}</style>
<section class="bd"><div class="w"><span class="eb">Visual system</span><h2 style="margin:18px 0 10px">One look, used everywhere.</h2><p style="color:var(--mut);font-size:19px;max-width:700px">Our own type, colour, spacing and motion rules, applied to every page.</p>
<div class="row"><b>Type</b><div class="ts">
<div><small>Display · Bricolage Grotesque 700</small><span style="font-family:var(--d);font-weight:700;font-size:72px;letter-spacing:-.03em;color:var(--navy);line-height:1">Precision</span></div>
<div><small>Section · 62 / 1.0</small><span style="font-family:var(--d);font-weight:700;font-size:44px;letter-spacing:-.03em;color:var(--navy)">Checked before it leaves.</span></div>
<div><small>Card title · 24</small><span style="font-family:var(--d);font-weight:650;font-size:24px;color:var(--navy)">Piping Spools</span></div>
<div><small>Body · Instrument Sans 17</small><span style="font-size:17px;color:#334457">Cut, welded and checked to your isometrics.</span></div>
<div><small>Label · 13 caps, accent</small><span class="eb">We fabricate</span></div></div></div>
<div class="row"><b>Colour</b><div class="sw2"><div><i style="background:#012550"></i><span><strong>Navy</strong>#012550 · PANTONE 289 C</span></div><div><i style="background:#00132B"></i><span><strong>Deep navy</strong>#00132B</span></div><div><i style="background:#00A6D6"></i><span><strong>Accent blue</strong>#00A6D6</span></div><div><i style="background:#C0C0C0"></i><span><strong>Silver</strong>#C0C0C0 · PANTONE 877 C</span></div><div><i style="background:#F6F5F2"></i><span><strong>Paper</strong>#F6F5F2</span></div></div></div>
<div class="row"><b>Spacing &amp; shape</b><div><div class="sp2">''' + ''.join(f'<div style="height:{h}px"></div>' for h in [8, 16, 24, 40, 64, 104, 140]) + '''</div><p style="color:var(--mut);margin-top:16px">8 · 16 · 24 · 40 · 64 · 104 · 140 px. Sections breathe at 104 to 140 px. Cards use 22 to 28 px corners, buttons 14 px, chips fully round.</p></div></div>
<div class="row"><b>Motion</b><div class="mo"><div><b>Live 3D</b><p>Products turn slowly on their own; drag to rotate. Hero cycles products every 7 s.</p></div><div><b>Rise in</b><p>Blocks rise 28 px and fade in as they enter the screen, 0.9 s ease-out.</p><div class="demo"><i></i></div></div><div><b>Hover</b><p>Cards lift 6 px, images zoom 6%, arrows turn and fill blue.</p></div><div><b>Data</b><p>PREN bars grow from zero when seen.</p></div><div><b>Header</b><p>Floating white bar that tightens on scroll.</p></div><div><b>Filters</b><p>Non-matching grades fade back; matches glow blue.</p></div></div></div>
</div></section>''' + FOOT
    open(f'{OUT}/system.html', 'w').write(b)
board()
