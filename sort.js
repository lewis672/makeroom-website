(function(){
  var band=document.getElementById('sort'); if(!band) return;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var colours=['#17142B','#17142B','#C7B7FF','#C7B7FF','#8265DC','o'];
  var seed=7; function rnd(){seed=(seed*16807)%2147483647;return (seed-1)/2147483646;}
  var cells=[];
  function build(){
    band.querySelectorAll('i').forEach(function(n){n.remove();}); cells=[]; seed=7;
    var W=band.clientWidth,H=band.clientHeight;
    var size=W<640?16:22, gap=W<640?8:12, step=size+gap;
    var cols=Math.floor((W-24)/step), rows=Math.floor((H-70)/step);
    var x0=(W-(cols*step-gap))/2, y0=24;
    for(var c=0;c<cols;c++){for(var r=0;r<rows;r++){
      var t=c/(cols-1), mess=Math.pow(1-t,1.5);
      var col=colours[Math.floor(rnd()*colours.length)];
      if(rnd()<0.18*mess) continue;
      var el=document.createElement('i');
      el.style.width=el.style.height=size+'px';
      el.style.left=(x0+c*step)+'px'; el.style.top=(y0+r*step)+'px';
      if(col==='o'){el.className='o';}else{el.style.background=col;}
      var dx=(rnd()*2-1)*90, dy=(rnd()*2-1)*55, rot=(rnd()*2-1)*75;
      var settled='translate('+(dx*mess).toFixed(1)+'px,'+(dy*mess*0.8).toFixed(1)+'px) rotate('+(rot*mess).toFixed(1)+'deg)';
      var scattered='translate('+dx.toFixed(1)+'px,'+dy.toFixed(1)+'px) rotate('+rot.toFixed(1)+'deg)';
      el.style.transform=reduce?settled:scattered;
      el.dataset.settled=settled;
      el.style.transition='transform 1.4s cubic-bezier(.25,.8,.25,1) '+(t*0.6).toFixed(2)+'s';
      band.appendChild(el); cells.push(el);
    }}
  }
  function settle(){cells.forEach(function(el){el.style.transform=el.dataset.settled;});}
  build();
  if(reduce||!('IntersectionObserver' in window)){settle();}
  else{var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){settle();io.disconnect();}},{threshold:.4});io.observe(band);}
  var w=band.clientWidth;
  addEventListener('resize',function(){if(Math.abs(band.clientWidth-w)>40){w=band.clientWidth;build();settle();}});
})();
