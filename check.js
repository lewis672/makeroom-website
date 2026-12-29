(function(){
  var API='https://makeroom-check.lewis-02f.workers.dev/api/check?url='
  var f=document.getElementById('checkForm'),st=document.getElementById('checkStatus'),inp=document.getElementById('site')
  var res=document.getElementById('results'),list=document.getElementById('checkList'),contact=document.getElementById('contact')
  function verdict(s){
    if(s>=85)return['Your site is in good shape','A few small fixes could still win you more enquiries.']
    if(s>=65)return['Your site is doing OK, but it\u2019s costing you work','The issues below are the kind that send visitors to a competitor.']
    if(s>=40)return['Your site needs attention','Several things here are likely putting customers off before they call.']
    return['Your site is probably losing you customers','Most visitors will struggle with it, especially on a phone.']
  }
  f.addEventListener('submit',function(e){
    e.preventDefault()
    var v=(inp.value||'').trim()
    if(!v||v.indexOf('.')<0){st.textContent='Please enter your web address, like www.yourbusiness.co.uk';st.className='check-status err';inp.focus();return}
    var btn=f.querySelector('button');btn.disabled=true;st.className='check-status';st.textContent='Checking your site. This takes a few seconds\u2026'
    fetch(API+encodeURIComponent(v)).then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j}})}).then(function(o){
      btn.disabled=false
      if(!o.ok||o.j.error){st.className='check-status err';st.textContent=o.j.error||'Something went wrong. Please try again.';return}
      var d=o.j;st.textContent=''
      document.getElementById('scoreNum').textContent=d.score
      var box=document.getElementById('scoreBox');box.className='score '+(d.score>=85?'s-good':d.score>=65?'s-ok':'s-bad')
      var vv=verdict(d.score);document.getElementById('verdict').textContent=vv[0]
      var host='';try{host=new URL(d.url).hostname.replace(/^www\./,'')}catch(x){}
      document.getElementById('verdictSub').textContent=host+(d.platform?' is built on '+d.platform+'. ':'. ')+vv[1]
      list.innerHTML=''
      d.checks.slice().sort(function(a,b){return (a.pass-b.pass)||(b.max-a.max)}).forEach(function(c){
        var li=document.createElement('li');li.className=c.pass?'pass':(c.points>0?'part':'fail')
        var h=document.createElement('h3');h.textContent=c.label;var p=document.createElement('p');p.textContent=c.message
        var s=document.createElement('span');s.className='pts';s.textContent=c.points+'/'+c.max
        li.appendChild(s);li.appendChild(h);li.appendChild(p);list.appendChild(li)
      })
      res.hidden=false;contact.hidden=false
      var ef=document.getElementById('enquiry')
      if(ef){ef.elements.site.value=d.url;var m=ef.elements.message;if(m&&!m.value)m.value='Health check score '+d.score+'/100.'}
      res.scrollIntoView({behavior:'smooth',block:'start'})
    }).catch(function(){btn.disabled=false;st.className='check-status err';st.textContent='Something went wrong. Please try again in a moment.'})
  })
  var q=new URLSearchParams(location.search).get('url');if(q){inp.value=q;f.requestSubmit?f.requestSubmit():f.dispatchEvent(new Event('submit'))}
})()
