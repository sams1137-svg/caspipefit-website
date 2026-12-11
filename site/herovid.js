(function(){
var box=document.querySelector('.khero__vid'),cv=document.getElementById('heroCv'),img=document.getElementById('heroImg');
if(!box)return;
function still(){var sb=document.querySelector('.khero__snd');if(sb)sb.remove();cv.hidden=true;cv.style.display='none';img.hidden=false;}
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return still();
var gl=cv.getContext('webgl',{premultipliedAlpha:true,alpha:true})||cv.getContext('experimental-webgl',{premultipliedAlpha:true,alpha:true});
if(!gl)return still();
function sh(t,src){var s=gl.createShader(t);gl.shaderSource(s,src);gl.compileShader(s);return s;}
var pr=gl.createProgram();
gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}'));
gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,'precision mediump float;uniform sampler2D t;varying vec2 u;void main(){vec3 c=texture2D(t,vec2(u.x,u.y*.5)).rgb;float a=texture2D(t,vec2(u.x,u.y*.5+.5)).r;a=clamp((a-.02)*1.04,0.,1.);gl_FragColor=vec4(c*a,a);}'));
gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return still();
gl.useProgram(pr);
var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
var l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
var tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);
[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(function(k){gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);});
gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
var v=document.createElement('video');v.muted=true;v.defaultMuted=true;v.playsInline=true;
v.setAttribute('muted','');v.setAttribute('playsinline','');v.setAttribute('webkit-playsinline','');v.preload='auto';v.crossOrigin='anonymous';
v.src='/assets/cas-logo-anim.mp4';
var drawn=false,on=true;
function draw(){if(v.readyState<2)return;try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,v);}catch(e){on=false;return still();}
gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);drawn=true;}
function loop(){if(!on)return;draw();if(!v.ended)requestAnimationFrame(loop);}
v.addEventListener('ended',function(){draw();on=false;});
v.addEventListener('error',still);
var p=v.play();if(p&&p.catch)p.catch(function(){still();});
requestAnimationFrame(loop);
var off='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="m22 9-6 6M16 9l6 6"/></svg>',
    onI='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>';
var btn=document.createElement('button');btn.type='button';btn.className='khero__snd';
function lab(){var m=v.muted;btn.innerHTML=m?off:onI;btn.setAttribute('aria-label',m?'Play with sound':'Mute sound');btn.title=m?'Play with sound':'Mute';}
lab();box.parentNode.insertBefore(btn,box.nextSibling);
btn.addEventListener('click',function(){
 if(v.muted){v.muted=false;if(v.ended||v.currentTime>v.duration-0.3||v.currentTime>0){v.currentTime=0;}on=true;var q=v.play();if(q&&q.catch)q.catch(function(){});requestAnimationFrame(loop);}
 else{v.muted=true;}
 lab();});
v.addEventListener('volumechange',lab);
setTimeout(function(){if(!drawn)still();},6000);
})();
