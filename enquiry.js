(function(){
  var f=document.getElementById('enquiry');if(!f)return
  var HOOK='https://hook.eu1.make.com/8vwq8l8usbfqabb9guvf7vrp55eau2k9'
  var FAILED='That didn’t send. Please call or text 07460 310130, or email lewis@makeroomsystems.co.uk.'
  var st=f.querySelector('.status'),btn=f.querySelector('button')
  function say(t,err){st.textContent=t;st.className='status'+(err?' err':'')}
  function val(n){var el=f.elements[n];return el?String(el.value||'').trim():''}
  f.addEventListener('submit',function(e){
    e.preventDefault()
    var name=val('name'),email=val('email'),company=val('company'),phone=val('phone'),site=val('site'),notes=val('message')
    if(!name){say('Please add your name.',1);f.elements.name.focus();return}
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){say('Please check your email address.',1);f.elements.email.focus();return}
    if(f.elements.company&&f.elements.company.required&&!company){say('Please add your business name.',1);f.elements.company.focus();return}
    var msg=f.elements.site?('Website preview request.'+(site?' Current website: '+site+'.':' No current website given.')+(notes?' Notes: '+notes:'')):notes
    if(!msg){say('Please tell me a little about what you need.',1);f.elements.message.focus();return}
    if(phone)msg+=' Phone: '+phone+'.'
    var body=new URLSearchParams({name:name,email:email,company:company,message:msg,website:val('website'),page:location.href})
    btn.disabled=true;say('Sending…')
    var first=name.split(' ')[0],timer,opts={method:'POST',body:body}
    if(window.AbortController){var ac=new AbortController();opts.signal=ac.signal;timer=setTimeout(function(){ac.abort()},20000)}
    fetch(HOOK,opts).then(function(r){
      // A reply we can read: only say thanks if the message was accepted.
      if(!r.ok){say(FAILED,1);return}
      f.reset();say('Thanks, '+first+'. I’ll be in touch myself, usually within a working day.')
    },function(){
      // No readable reply. If this site can't be reached either, the visitor is offline.
      return fetch('/robots.txt',{method:'HEAD',cache:'no-store'}).then(function(){
        say('Thanks, '+first+'. Your message has been sent, but I can’t confirm from here that it arrived. If you haven’t heard from me within one working day, call or text 07460 310130.')
      },function(){say(FAILED,1)})
    }).then(function(){clearTimeout(timer);btn.disabled=false})
  })
})()
