(function(){
  var f=document.getElementById('enquiry');if(!f)return
  var HOOK='https://hook.eu1.make.com/8vwq8l8usbfqabb9guvf7vrp55eau2k9'
  var st=f.querySelector('.status'),btn=f.querySelector('button')
  function say(t,err){st.textContent=t;st.className='status'+(err?' err':'')}
  f.addEventListener('submit',function(e){
    e.preventDefault()
    var d=new FormData(f),name=(d.get('name')||'').trim(),email=(d.get('email')||'').trim(),msg=(d.get('message')||'').trim()
    if(!name){say('Please add your name.',1);f.name.focus();return}
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){say('Please check your email address.',1);f.email.focus();return}
    if(!msg){say('Please tell me a little about what you need.',1);f.message.focus();return}
    var body=new URLSearchParams({name:name,email:email,company:(d.get('company')||'').trim(),message:msg,website:d.get('website')||'',page:location.href})
    btn.disabled=true;say('Sending…')
    fetch(HOOK,{method:'POST',mode:'no-cors',body:body}).then(function(){
      f.reset();say('Thanks, '+name.split(' ')[0]+'. Your message is with me and I’ll reply myself, usually within a working day.')
    }).catch(function(){
      say('That didn’t send. Please email lewis@makeroomsystems.co.uk instead.',1)
    }).then(function(){btn.disabled=false})
  })
})()
