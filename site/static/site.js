(function(){
 var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
 if(b)b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
 var els=document.querySelectorAll('.rv,.cas-steps,.rv-line');
 if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('is-in')});return}
 var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('is-in');io.unobserve(x.target)}})},{threshold:.12});
 els.forEach(function(e){io.observe(e)});
})();
/* 2026-12-12: header shrinks once the page is scrolled */
(function(){var h=document.querySelector('.hdr');if(!h)return;var on=false;
function f(){var s=window.scrollY>40;if(s!==on){on=s;h.classList.toggle('hdr--sm',s);}}
window.addEventListener('scroll',f,{passive:true});f();})();
