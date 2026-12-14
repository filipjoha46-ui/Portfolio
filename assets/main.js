// Fade-in on scroll and reduced-motion handling
(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});
    },{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(e){io.observe(e)});
  } else { els.forEach(function(e){e.classList.add('in')}); }
  // pictures: each one drops in softly the first time it scrolls into view
  if(!reduce&&'IntersectionObserver' in window){
    var pics=[].slice.call(document.querySelectorAll('main figure, main .g-tile, main .bleed, main .vband, main .viewer, main .full-shot'))
      .filter(function(e){ return !e.closest('.hero-red') && e.getBoundingClientRect().top>innerHeight*0.9; });
    var dio=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');dio.unobserve(en.target);}});},{rootMargin:'0px 0px -6% 0px'});
    pics.forEach(function(e){ e.classList.add('drop'); dio.observe(e); });
  }
  if(reduce){document.querySelectorAll('video[autoplay]').forEach(function(v){v.removeAttribute('autoplay');v.pause();});}
  // Work page: header in cream while the red hero is behind it
  var hero=document.querySelector('.hero-red'),hdr=document.querySelector('.site-header');
  if(hero&&hdr){var setHdr=function(){hdr.classList.toggle('on-hero',hero.getBoundingClientRect().bottom>40);};setHdr();addEventListener('scroll',setHdr,{passive:true});}
  // Gallery hover: the page background takes the project's colour (only where hovering is possible)
  if(matchMedia('(hover:hover)').matches){
    document.querySelectorAll('.g-tile[data-bg]').forEach(function(t){
      t.addEventListener('mouseenter',function(){document.body.style.backgroundColor=t.dataset.bg;});
      t.addEventListener('mouseleave',function(){document.body.style.backgroundColor='';});
    });
  }
  // Smooth hand-over to a project page: fade the page out, then follow the link
  document.querySelectorAll('a.g-tile, .next a, a.pn-half').forEach(function(a){
    a.addEventListener('click',function(ev){
      if(reduce||ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.button!==0) return;
      ev.preventDefault(); document.body.classList.add('leaving');
      setTimeout(function(){ location.href=a.href; },320);
    });
  });
  // coming back with the browser's back button can restore a faded page: show it again
  addEventListener('pageshow',function(){ document.body.classList.remove('leaving'); document.body.style.backgroundColor=''; });
  var y=document.getElementById('year'); if(y) y.textContent=new Date().getFullYear();

  // Rotating word: <span class="rotate" data-words="a,b,c"> swaps word every couple of seconds
  document.querySelectorAll('.rotate[data-words]').forEach(function(el){
    var words=el.dataset.words.split(','),i=0;
    if(reduce) return;
    setInterval(function(){
      // one word at a time: the old word fades out fully before the new one fades in (no overlap)
      var old=el.firstElementChild; i=(i+1)%words.length;
      old.className='out';
      setTimeout(function(){
        var nw=document.createElement('span'); nw.textContent=words[i]; nw.className='in';
        el.innerHTML=''; el.appendChild(nw);
        setTimeout(function(){ nw.className=''; },450);
      },280);
    },2200);
  });

  // Key figures (2700 K, 500 lm, 8.5 kg...) count up from zero when they scroll into view.
  // Only figures that start with a number animate; names like GX53 stay as they are.
  if(reduce||!('IntersectionObserver' in window)) return;
  document.querySelectorAll('.facts-row > div').forEach(function(box){
    var t=box.firstChild; if(!t||t.nodeType!==3) return;
    var m=t.nodeValue.match(/^([+\u2212-]?)(\d+(?:\.\d+)?)(.*)$/); if(!m) return;
    var sign=m[1],end=parseFloat(m[2]),dec=(m[2].split('.')[1]||'').length,unit=m[3];
    var num=document.createElement('span'); num.className='count';
    num.textContent=m[2];
    box.replaceChild(num,t); box.insertBefore(document.createTextNode(unit),num.nextSibling);
    if(sign) box.insertBefore(document.createTextNode(sign),num);
    num.style.minWidth=num.getBoundingClientRect().width+'px';  // keep the width steady while digits change
    num.style.textAlign='right';
    num.textContent=(0).toFixed(dec);
    box._count=function(){
      var t0=null,dur=1600;
      function step(ts){if(t0===null)t0=ts;var u=Math.min(1,(ts-t0)/dur),e=1-Math.pow(1-u,3);
        num.textContent=(end*e).toFixed(dec); if(u<1) requestAnimationFrame(step);}
      requestAnimationFrame(step);
    };
  });
  // "Unlimited" figure: counts up fast, accelerating, then lands on the infinity sign
  document.querySelectorAll('.facts-row > .inf').forEach(function(box){
    var t=box.firstChild; if(!t||t.nodeType!==3) return;
    var num=document.createElement('span'); num.className='count'; num.textContent='\u221E';
    box.replaceChild(num,t);
    num.style.minWidth=Math.max(num.getBoundingClientRect().width,0)+'px'; num.style.textAlign='left';
    num.textContent='0';
    box._count=function(){
      var t0=null,dur=1500;
      function step(ts){if(t0===null)t0=ts;var u=(ts-t0)/dur;
        if(u>=1){num.textContent='\u221E';return;}
        num.textContent=String(Math.floor(Math.pow(u,3)*999)); requestAnimationFrame(step);}
      requestAnimationFrame(step);
    };
  });
  var cio=new IntersectionObserver(function(entries){
    entries.forEach(function(en){if(!en.isIntersecting) return; cio.unobserve(en.target);
      en.target.querySelectorAll('.facts-row > div').forEach(function(b){if(b._count) b._count();});});
  },{threshold:.6});
  document.querySelectorAll('.facts-row').forEach(function(r){cio.observe(r)});
})();

/* back-to-top arrow: appears once the reader has scrolled about a screen down */
(function(){
  var b=document.createElement('button');
  b.type='button'; b.className='to-top'; b.setAttribute('aria-label','Back to top');
  b.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  document.body.appendChild(b);
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  b.addEventListener('click',function(){window.scrollTo({top:0,behavior:reduce?'auto':'smooth'});});
  var on=false;
  function upd(){var s=window.scrollY>window.innerHeight*.9; if(s!==on){on=s; b.classList.toggle('show',s);}}
  window.addEventListener('scroll',upd,{passive:true}); upd();
})();

/* videos marked data-inview start from the beginning when they scroll into view and pause when they leave */
(function(){
  var vids=document.querySelectorAll('video[data-inview]'); if(!vids.length) return;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce||!('IntersectionObserver' in window)) return;
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){var v=en.target;
      if(en.isIntersecting){ if(!v._seen){v._seen=true; try{v.currentTime=0;}catch(e){}} var pr=v.play(); if(pr&&pr.catch) pr.catch(function(){}); }
      else v.pause();
    });
  },{threshold:.5});
  vids.forEach(function(v){v.pause(); io.observe(v);});
})();

/* svg[data-morph]: SMIL timeline that plays from the start each time it scrolls into view */
(function(){
  var els=document.querySelectorAll('svg[data-morph]'); if(!els.length) return;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  els.forEach(function(s){ try{ s.pauseAnimations(); s.setCurrentTime(reduce?20:0); }catch(e){} });
  if(reduce||!('IntersectionObserver' in window)){ els.forEach(function(s){try{s.setCurrentTime(20);}catch(e){}}); return; }
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){var s=en.target;
      if(en.isIntersecting){ try{s.setCurrentTime(0); s.unpauseAnimations();}catch(e){} }
      else { try{s.pauseAnimations();}catch(e){} }
    });
  },{threshold:.5});
  els.forEach(function(s){io.observe(s);});
})();
