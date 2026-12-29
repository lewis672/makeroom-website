// Before/after website comparison: drag (or use arrow keys) to reveal the new design.
(function(){
  var stage=document.querySelector('.cmp-stage');if(!stage)return
  var range=stage.querySelector('.cmp-range'),touched=false
  function set(v){stage.style.setProperty('--x',v+'%')}
  range.addEventListener('input',function(){touched=true;set(range.value)})
  var reduce=false;try{reduce=matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
  if(reduce)return
  // One intro sweep: start on the old site, reveal the new one, settle in the middle.
  var keys=[[0,92],[700,92],[1700,8],[2500,50]],t0=null
  set(92);range.value=92
  function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}
  function frame(ts){
    if(touched)return
    if(t0===null)t0=ts
    var t=ts-t0,v=50
    for(var i=1;i<keys.length;i++){if(t<=keys[i][0]){var a=keys[i-1],b=keys[i],p=(t-a[0])/(b[0]-a[0]);v=a[1]+(b[1]-a[1])*ease(p);break}}
    set(v);range.value=Math.round(v)
    if(t<keys[keys.length-1][0])requestAnimationFrame(frame)
  }
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();setTimeout(function(){requestAnimationFrame(frame)},500)}},{threshold:.4}):null
  if(io)io.observe(stage);else requestAnimationFrame(frame)
})()
