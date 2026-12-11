(function(){
var box=document.querySelector('.khero__vid'),cv=document.getElementById('heroCv'),img=document.getElementById('heroImg');
if(!box)return;
function showImg(){img.hidden=false;cv.style.visibility='hidden';}
function hideImg(){img.hidden=true;cv.style.visibility='visible';}
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var gl=null;try{gl=cv.getContext('webgl',{premultipliedAlpha:true,alpha:true})||cv.getContext('experimental-webgl',{premultipliedAlpha:true,alpha:true});}catch(e){}
if(!gl)return showImg();
function sh(t,src){var s=gl.createShader(t);gl.shaderSource(s,src);gl.compileShader(s);return s;}
var pr=gl.createProgram();
gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}'));
gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,'precision mediump float;uniform sampler2D t;varying vec2 u;void main(){vec3 c=texture2D(t,vec2(u.x,u.y*.5)).rgb;float a=texture2D(t,vec2(u.x,u.y*.5+.5)).r;a=clamp((a-.02)*1.04,0.,1.);gl_FragColor=vec4(c*a,a);}'));
gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return showImg();
gl.useProgram(pr);
var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
var l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
var tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);
gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(function(k){gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);});
gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
/* the video stays in the page (iOS only decodes videos that are in the document) but is practically invisible */
var v=document.createElement('video');
v.setAttribute('muted','');v.setAttribute('playsinline','');v.setAttribute('webkit-playsinline','');v.setAttribute('preload','auto');
v.muted=true;v.defaultMuted=true;v.playsInline=true;
v.style.cssText='position:absolute;left:0;top:0;width:2px;height:2px;opacity:.01;pointer-events:none;z-index:-1';
v.src='/assets/cas-logo-anim.mp4?v=3';box.appendChild(v);
var drawn=false,raf=0,bad=false;
function draw(){if(bad||v.readyState<2)return;
 try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,v);}catch(e){bad=true;showImg();return;}
 gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 if(!drawn){drawn=true;hideImg();}}
function loop(){draw();raf=(!v.paused&&!v.ended)?requestAnimationFrame(loop):0;}
function kick(){if(!raf)raf=requestAnimationFrame(loop);}
v.addEventListener('playing',kick);v.addEventListener('seeked',draw);
v.addEventListener('ended',function(){draw();lab();});
v.addEventListener('pause',lab);
v.addEventListener('error',function(){bad=true;showImg();});
function start(){var q=v.play();if(q&&q.catch)q.catch(function(){if(!drawn)showImg();lab();});}
/* button: sound on/off; also starts the animation if the phone blocked autoplay (e.g. Low Power Mode) */
var mOff='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="m22 9-6 6M16 9l6 6"/></svg>',
    mOn='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>';
var btn=document.createElement('button');btn.type='button';btn.className='khero__snd';
function lab(){var m=v.muted;btn.innerHTML=m?mOff:mOn;var t=m?'Play with sound':'Mute sound';btn.setAttribute('aria-label',t);btn.title=t;}
lab();box.parentNode.insertBefore(btn,box.nextSibling);
btn.addEventListener('click',function(){
 if(v.muted||v.paused||v.ended){v.muted=false;try{v.currentTime=0;}catch(e){}var q=v.play();if(q&&q.catch)q.catch(function(){v.muted=true;var r=v.play();if(r&&r.catch)r.catch(function(){});lab();});}
 else{v.muted=true;}
 lab();});
v.addEventListener('volumechange',lab);
if(rm)showImg();else{start();setTimeout(function(){if(!drawn)showImg();},8000);}
})();
