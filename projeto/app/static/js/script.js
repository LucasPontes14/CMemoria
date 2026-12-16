const page=document.body.dataset.page||'inicio'
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)]
$(`[data-nav="${page}"]`)?.classList.add('active')
if(['santuario','verde-nasce','solar-antunes','usina','mercado','biblioteca','museu','estacao'].includes(page))$('.discover').classList.add('active')
window.addEventListener('load',()=>setTimeout(()=>$('#loader').classList.add('hide'),180))
const navbar=$('#navbar'),back=$('.back-top')
window.addEventListener('scroll',()=>{navbar.classList.toggle('sticky',scrollY>180);back.classList.toggle('show',scrollY>450)})
back.onclick=()=>scrollTo({top:0,behavior:'smooth'})
$('.nav-toggle').onclick=()=>$('.nav-menu').classList.toggle('open')
$('.dropdown>button').onclick=()=>$('.dropdown').classList.toggle('open')
const modal=$('.search-modal'),toggle=o=>{modal.classList.toggle('open',o);document.body.classList.toggle('modal-open',o)}
$('.search-button').onclick=()=>{toggle(true);setTimeout(()=>$('.search-modal input')?.focus(),50)};$('.close-search').onclick=()=>toggle(false);document.addEventListener('keydown',e=>e.key==='Escape'&&toggle(false))
const observer=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting&&e.target.classList.add('visible')),{threshold:.12});$$('.reveal').forEach(e=>observer.observe(e))
const slides=$$('.slide');if(slides.length){let n=0;const dots=$$('.hero-dots button'),show=i=>{n=(i+slides.length)%slides.length;slides.forEach((e,j)=>e.classList.toggle('active',j===n));dots.forEach((e,j)=>e.classList.toggle('active',j===n))};dots.forEach((dot,i)=>dot.onclick=()=>show(i));$('.prev').onclick=()=>show(n-1);$('.next').onclick=()=>show(n+1);setInterval(()=>show(n+1),5500)}
if($('.facts')){let done=false;new IntersectionObserver(es=>{if(done||!es[0].isIntersecting)return;done=true;$$('[data-counter]').forEach(el=>{let end=+el.dataset.counter,start=performance.now(),tick=now=>{let p=Math.min((now-start)/1300,1);el.textContent=Math.floor(end*p);if(p<1)requestAnimationFrame(tick)};requestAnimationFrame(tick)})},{threshold:.3}).observe($('.facts'))}
$$('.map-pin').forEach(pin=>pin.onclick=()=>{$$('.map-pin').forEach(x=>x.classList.remove('selected'));pin.classList.add('selected');$('#map-place').textContent=pin.dataset.place;const link=$('#map-link');link.href=pin.dataset.url;link.hidden=false;const st=$('#map-status');if(st){st.hidden=false;st.className=pin.classList.contains('visited')?'visited':'';st.textContent=pin.classList.contains('visited')?'✓ Visitado':'Ainda não visitado'}})
$$('.timeline-point').forEach(point=>point.onclick=()=>{
  $$('.timeline-point').forEach(item=>item.classList.remove('active'))
  point.classList.add('active')
  $('#timeline-period').textContent=point.dataset.period
  $('#timeline-title').textContent=point.dataset.title
  $('#timeline-description').textContent=point.dataset.description
  $('.timeline-detail-icon i').className=`fa-solid fa-${point.dataset.icon}`
})
$('.contact-page-form')?.addEventListener('submit',e=>{e.preventDefault();$('.form-message',e.target).textContent='Mensagem enviada com sucesso.';e.target.reset()})

document.addEventListener('click', event => {
  const button = event.target.closest('.toggle-password')
  if (!button) return

  const field = button.closest('.password-field')
  const input = field ? field.querySelector('input') : null
  if (!input) return

  const show = input.type === 'password'
  input.type = show ? 'text' : 'password'
  button.setAttribute('aria-label', show ? 'Ocultar senha' : 'Mostrar senha')

  const icon = button.querySelector('i')
  if (icon) {
    icon.classList.toggle('fa-eye', !show)
    icon.classList.toggle('fa-eye-slash', show)
  }
})

