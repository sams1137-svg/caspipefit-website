(function(){
var D=window.CALC,$=function(i){return document.getElementById(i)};
var cg=$('cg'),cn=$('cn'),cs=$('cs'),c1=$('c1'),c2=$('c2'),cl=$('cl'),cq=$('cq'),list=[];
var dens={};D.g.forEach(function(g){dens[g[0]]=g[2]});
var gname={};D.g.forEach(function(g){gname[g[0]]=g[1]});
D.pipe.forEach(function(p,i){var o=document.createElement('option');o.value=i;o.textContent=p[0]+'" (DN '+p[1]+', OD '+p[2].toFixed(1)+' mm)';cn.appendChild(o)});
var oc=document.createElement('option');oc.value='c';oc.textContent='Custom OD x wall';cn.appendChild(oc);
var q=new URLSearchParams(location.search);if(q.get('g')&&dens[q.get('g')])cg.value=q.get('g');else cg.value='316';
cn.value='8';
function sh(){return document.querySelector('input[name=sh]:checked').value}
function fillS(){var p=D.pipe[cn.value],cur=cs.value;cs.innerHTML='';if(!p)return;
 D.order.forEach(function(s){if(p[3][s]!=null){var o=document.createElement('option');o.value=s;o.textContent=(/^[A-Z]/.test(s)?s:'Sch '+s)+'  ('+p[3][s].toFixed(2)+' mm)';cs.appendChild(o)}});
 if(p[3][cur]!=null)cs.value=cur;else if(p[3]['40S']!=null)cs.value='40S';else if(p[3]['10S']!=null)cs.value='10S';}
var L={pipe:['OD (mm)','Wall (mm)','Length (m)'],tube:['OD (mm)','Wall (mm)','Length (m)'],round:['Diameter (mm)','','Length (m)'],square:['Side (mm)','','Length (m)'],hex:['Across flats (mm)','','Length (m)'],flat:['Width (mm)','Thickness (mm)','Length (m)'],plate:['Width (mm)','Thickness (mm)','Length (mm)']};
function ui(){var s=sh(),isP=s=='pipe',cust=cn.value=='c';
 document.querySelector('.f-pipe').hidden=!isP;document.querySelector('.f-od').hidden=isP&&!cust;
 $('l1').textContent=L[s][0];$('l2').textContent=L[s][1];$('l3').textContent=L[s][2];document.querySelector('.f-t').hidden=!L[s][1];
 if(s=='plate'&&+cl.value<50)cl.value=2000;if(s!='plate'&&+cl.value>=50)cl.value=6;calc()}
function f(x,n){return isFinite(x)?x.toLocaleString('en-IN',{minimumFractionDigits:n,maximumFractionDigits:n}):'–'}
var last=null;
function calc(){var s=sh(),d=dens[cg.value],a=+c1.value,t=+c2.value,od,w,A,id=null,desc,len=+cl.value,qty=Math.max(1,+cq.value||1);
 if(s=='pipe'&&cn.value!='c'){var p=D.pipe[cn.value];od=p[2];w=p[3][cs.value];desc='Pipe '+p[0]+'" '+(/^[A-Z]/.test(cs.value)?cs.value:'Sch '+cs.value)}
 else if(s=='pipe'||s=='tube'){od=a;w=t;desc=(s=='pipe'?'Pipe ':'Tube ')+a+' x '+t+' mm'}
 if(s=='pipe'||s=='tube'){A=Math.PI*w*(od-w);id=od-2*w;if(w*2>=od)A=NaN}
 else if(s=='round'){A=Math.PI*a*a/4;desc='Round bar '+a+' mm'}
 else if(s=='square'){A=a*a;desc='Square bar '+a+' mm'}
 else if(s=='hex'){A=Math.sqrt(3)/2*a*a;desc='Hex bar '+a+' mm A/F'}
 else if(s=='flat'){A=a*t;desc='Flat bar '+a+' x '+t+' mm'}
 else if(s=='plate'){A=a*t;desc='Plate '+t+' x '+a+' x '+len+' mm';len=len/1000}
 var km=A*d/1000,pc=km*len,tot=pc*qty;
 $('rt').textContent=f(tot,2);$('rkm').textContent=f(km,3)+' kg/m';$('rlf').textContent=f(km*0.67197,3)+' lb/ft';$('rpc').textContent=f(pc,2)+' kg';$('rlb').textContent=f(tot*2.20462,1)+' lb';
 $('rid').textContent=id!=null?f(id,2)+' mm':'–';$('rar').textContent=f(A,1)+' mm²';
 $('rf').textContent=(s=='pipe'||s=='tube')?'kg/m = π × '+w+' × ('+od+' − '+w+') × '+d.toFixed(2)+' ÷ 1000 = '+f(km,3):'kg/m = area × '+d.toFixed(2)+' ÷ 1000 = '+f(km,3);
 last=isFinite(tot)&&tot>0?{d:desc,g:gname[cg.value],l:s=='plate'?'':f(len,2)+' m',q:qty,kg:tot}:null}
function draw(){var b=$('mtob'),t=0,txt='Enquiry from caspipefit.com weight calculator:\n';b.innerHTML='';
 list.forEach(function(r,i){t+=r.kg;txt+=(i+1)+'. '+r.d+', '+r.g+(r.l?', '+r.l:'')+' x '+r.q+' = '+f(r.kg,1)+' kg\n';
  var tr=document.createElement('tr');tr.innerHTML='<td>'+r.d+'</td><td>'+r.g+'</td><td>'+(r.l||'–')+'</td><td>'+r.q+'</td><td>'+f(r.kg,2)+'</td><td><button type="button" class="link" data-i="'+i+'">Remove</button></td>';b.appendChild(tr)});
 txt+='Total: '+f(t,1)+' kg';$('mtot').textContent=f(t,2)+' kg';$('mto').hidden=!list.length;$('mwa').href='https://wa.me/919081113301?text='+encodeURIComponent(txt);$('mto').dataset.txt=txt}
$('add').onclick=function(){if(last){list.push(last);draw();$('mto').scrollIntoView({behavior:'smooth',block:'nearest'})}};
$('mtob').onclick=function(e){var i=e.target.getAttribute('data-i');if(i!=null){list.splice(+i,1);draw()}};
$('mclr').onclick=function(){list=[];draw()};
$('mcp').onclick=function(){navigator.clipboard&&navigator.clipboard.writeText($('mto').dataset.txt).then(function(){$('mcp').textContent='Copied'})};
document.querySelectorAll('input[name=sh]').forEach(function(r){r.onchange=ui});
cn.onchange=function(){fillS();ui()};[cg,cs,c1,c2,cl,cq].forEach(function(e){e.oninput=e.onchange=calc});
fillS();ui();
})();
