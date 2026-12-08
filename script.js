
document.querySelectorAll('.copy').forEach(function(b){
  b.addEventListener('click',function(){
    var t=b.parentNode.querySelector('pre').innerText, old=b.textContent;
    function done(){b.textContent=b.dataset.copied;setTimeout(function(){b.textContent=old},1500)}
    if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){})}
  });
});
// keep the current lesson when switching language
document.querySelectorAll('.langs a').forEach(function(a){
  a.addEventListener('click',function(){ if(location.hash){a.href=a.getAttribute('href')+location.hash} });
});
// highlight current lesson in sidebar
var links={};document.querySelectorAll('.side a[href^="#"]').forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){
    Object.values(links).forEach(function(l){l.classList.remove('active')});
    var l=links[e.target.id]; if(l) l.classList.add('active');}})},{rootMargin:'-30% 0px -60% 0px'});
  document.querySelectorAll('main section').forEach(function(s){io.observe(s)});
}
