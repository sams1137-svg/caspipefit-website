(function(){
 var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
 if(b)b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
 var els=document.querySelectorAll('.rv,.cas-steps,.rv-line');
 if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('is-in')});return}
 var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('is-in');io.unobserve(x.target)}})},{threshold:.12});
 els.forEach(function(e){io.observe(e)});
})();
