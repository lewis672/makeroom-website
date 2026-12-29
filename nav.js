(function(){
  var h=document.querySelector('.nav'),b=document.querySelector('.menu-btn');
  if(h&&b){
    function set(o){h.classList.toggle('open',o);b.setAttribute('aria-expanded',o?'true':'false')}
    b.addEventListener('click',function(){set(!h.classList.contains('open'))});
    h.querySelectorAll('nav a').forEach(function(a){a.addEventListener('click',function(){set(false)})});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&h.classList.contains('open')){set(false);b.focus()}});
  }
  // Measurement hooks. Nothing is sent anywhere unless an approved analytics tool is added to the page later.
  function track(name,props){try{if(window.plausible)window.plausible(name,{props:props||{}});else if(window.gtag)window.gtag('event',name,props||{})}catch(e){}}
  window.mrTrack=track;
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a');if(!a)return;
    var href=a.getAttribute('href')||'';
    if(href.indexOf('tel:')===0)track('Phone click',{page:location.pathname});
    else if(href.indexOf('mailto:')===0)track('Email click',{page:location.pathname});
    else if(href.indexOf('calendar.app.google')>-1)track('Booking link click',{page:location.pathname});
  });
})();
