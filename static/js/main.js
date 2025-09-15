
/* Reveal on scroll */
const io = new IntersectionObserver((entries)=>{
  entries.forEach(e => { if(e.isIntersecting){ e.target.classList.add('visible'); io.unobserve(e.target); } });
},{ threshold: 0.2 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

/* Lightweight tilt effect */
document.querySelectorAll('[data-tilt]').forEach(card =>{
  let rAF = null;
  const onMove = (e)=>{
    const rect = card.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width - 0.5;
    const y = (e.clientY - rect.top) / rect.height - 0.5;
    cancelAnimationFrame(rAF);
    rAF = requestAnimationFrame(()=>{
      card.style.transform = `rotateX(${(-y*6).toFixed(2)}deg) rotateY(${(x*8).toFixed(2)}deg) translateY(-4px) scale(1.02)`;
    });
  };
  const reset = ()=>{ card.style.transform = ''; };
  card.addEventListener('mousemove', onMove);
  card.addEventListener('mouseleave', reset);
});

// Stagger inside reveal sections
document.querySelectorAll('.reveal .tech, .reveal .timeline .tl-item, .reveal .cert-card')
  .forEach((el, i) => el.style.transitionDelay = `${Math.min(i*40, 400)}ms`);

// Active section highlight
const sections = ['home','stack','exp','edu','contacto'].map(id => document.getElementById(id));
const navLinks = [...document.querySelectorAll('.topnav .links a')];
function setActive(){
  let current = sections[0];
  const y = window.scrollY + 120;
  for(const s of sections){ if(s && s.offsetTop <= y) current = s; }
  navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + current.id));
}
setActive();
window.addEventListener('scroll', setActive);

// Smooth anchor with offset for sticky nav
document.querySelectorAll('.topnav a[href^="#"]').forEach(a=>{
  a.addEventListener('click', e=>{
    const id = a.getAttribute('href').slice(1);
    const el = document.getElementById(id);
    if(!el) return;
    e.preventDefault();
    const top = el.getBoundingClientRect().top + window.scrollY - 70;
    window.scrollTo({ top, behavior:'smooth' });
  });
});
