/* ===== Central settings: edit these once, the whole site updates ===== */
const FR={
  whatsapp:"91XXXXXXXXXX",            // international format, digits only, e.g. 919876543210
  formEndpoint:"https://formspree.io/f/YOUR_FORM_ID", // replace with your Formspree (or other) endpoint
  phone:"+91 XXXXX XXXXX",email:"info@your-domain.com"
};
const waURL=m=>`https://wa.me/${FR.whatsapp}?text=${encodeURIComponent(m)}`;
document.querySelectorAll('[data-wa]').forEach(a=>{a.href=waURL(a.dataset.wa);a.target='_blank';a.rel='noopener'});
const fab=document.createElement('a');fab.className='fab';fab.setAttribute('aria-label','Chat with F&R Security Management on WhatsApp');
fab.href=waURL(document.body.dataset.wa||"Hello, I would like to know more about F&R Security Management's security services.");fab.target='_blank';fab.rel='noopener';
fab.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-wa"/></svg>';document.body.appendChild(fab);
document.querySelectorAll('[data-fill]').forEach(e=>e.textContent=FR[e.dataset.fill]);
const hd=document.querySelector('.hd'),nav=document.querySelector('nav.main'),bg=document.querySelector('.burger');
addEventListener('scroll',()=>hd.classList.toggle('sm',scrollY>40),{passive:true});
bg.onclick=()=>{const o=nav.classList.toggle('open');bg.setAttribute('aria-expanded',o);bg.textContent=o?'Close':'Menu'};
document.querySelectorAll('.dd>button').forEach(b=>b.onclick=()=>b.parentNode.classList.toggle('open'));
document.querySelectorAll('form[data-form]').forEach(f=>{
  f.noValidate=true;
  f.addEventListener('submit',async e=>{
    e.preventDefault();const box=f.querySelector('.msg');let ok=true;
    f.querySelectorAll('[required]').forEach(i=>{const er=i.parentNode.querySelector('.err');let m='';
      if(!i.value.trim())m='This field is required.';
      else if(i.type==='email'&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(i.value))m='Enter a valid email address.';
      else if(i.type==='tel'&&i.value.replace(/\D/g,'').length<10)m='Enter a valid phone number.';
      er.textContent=m;if(m)ok=false});
    const show=(t,bad)=>{box.textContent=t;box.className='msg show'+(bad?' bad':'');box.focus()};
    if(!ok){show('Please correct the highlighted fields and submit again.',true);return}
    if(f.querySelector('.hp input').value)return;
    if(FR.formEndpoint.includes('YOUR_FORM_ID')){show('The form is not connected to an email service yet. Please contact us on WhatsApp instead.',true);return}
    const btn=f.querySelector('button[type=submit]');btn.disabled=true;
    try{const r=await fetch(FR.formEndpoint,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});
      if(r.ok){f.reset();show('Thank you. Your message has been sent and our team will contact you shortly.')}else throw 0}
    catch{show('Your message could not be sent. Please try again or contact us on WhatsApp.',true)}
    btn.disabled=false})});
