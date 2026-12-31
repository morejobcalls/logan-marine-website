/* Logan Marine Instant Price Tool (front end).
   NO PRICES HERE BY DESIGN (contract 4(f)): the page only collects picks. Pricing runs in the
   logan-lead-relay worker, and the ballpark goes out by email (GHL workflow #010). */
(function () {
  var ENDPOINT = 'https://logan-lead-relay.spencer-80c.workers.dev/quote';
  var BOOKING_URL = 'https://docks.loganmarines.com/consultation-b'; // Waterfront Consultation (calendar 7F3sbUv4JO7P6gSHOf8q)
  var CS = document.currentScript;
  var IMG = window.PRICE_TOOL_IMG || ((CS && CS.src) ? CS.src.replace(/price-tool\.js.*$/, '') + 'img/' : 'assets/');

  var SERIES = [
    {id:'creekside', name:'Creekside', blurb:'Platform + finger pier. The simplest way onto the water.'},
    {id:'shoreline', name:'Shoreline', blurb:'Platform, floating dock off the side, lift bay.'},
    {id:'masonboro', name:'Masonboro', blurb:'Platform, floating dock and a lift bay.'},
    {id:'ocracoke',  name:'Ocracoke',  blurb:'Platform, finger pier, floating dock + lift bay.'},
    {id:'hatteras',  name:'Hatteras',  blurb:'Platform, lift bay and a 30\u2019 floating dock.'},
    {id:'flagship',  name:'Flagship',  blurb:'Our biggest layout: finger pier, floating dock and lift.'}
  ];
  var SIZES = [
    {n:1, name:'I',   blurb:'10x12 Platform'},
    {n:2, name:'II',  blurb:'12x18 Platform'},
    {n:3, name:'III', blurb:'18x22 Platform'}
  ];
  /* per-layout description (dimensions only) */
  var DESC = {
    'creekside-1':'10x12 Platform, Finger Pier 5x20','creekside-2':'12x18 Platform, Finger Pier 5x30','creekside-3':'18x22 Platform, Finger Pier 5x40',
    'shoreline-1':'10x12 Platform, Floating Dock 6x20','shoreline-2':'12x18 Platform, Floating Dock 6x20','shoreline-3':'18x22 Platform, Floating Dock 6x20',
    'masonboro-1':'10x12 Platform, Floating Dock 6x20','masonboro-2':'12x18 Platform, Floating Dock 6x20','masonboro-3':'18x22 Platform, Floating Dock 6x30',
    'ocracoke-1':'10x12 Platform, Finger Pier 5x10, Floating Dock 6x20','ocracoke-2':'12x18 Platform, Finger Pier 5x10, Floating Dock 6x24','ocracoke-3':'18x22 Platform, Finger Pier 5x10, Floating Dock 6x24',
    'hatteras-1':'10x12 Platform, Floating Dock 6x30','hatteras-2':'12x18 Platform, Floating Dock 6x30','hatteras-3':'18x22 Platform, Floating Dock 6x30',
    'flagship-1':'10x12 Platform, Finger Pier 5x20, Floating Dock 6x20','flagship-2':'12x18 Platform, Finger Pier 5x20, Floating Dock 6x20','flagship-3':'18x22 Platform, Finger Pier 5x20, Floating Dock 6x30'
  };
  var NO_LIFT = {creekside:true};
  var FEATURES = [
    {id:'roof',  name:'Gazebo roof',        note:'Shingle roof over the platform'},
    {id:'metal', name:'Metal roof upgrade', note:'Standing-seam instead of shingle', needs:'roof'},
    {id:'lift',  name:'Boat lift',          note:'10,000 lb lift', liftOnly:true},
    {id:'rail',  name:'Railings',           note:'Along the pier'},
    {id:'power', name:'Electric service',   note:'Power run out to the dock'},
    {id:'water', name:'Plumbing package',   note:'Water at the dock'},
    {id:'light', name:'Lighting package',   note:'For evenings on the water'},
    {id:'bench', name:'Benches + bar top',  note:'Built in, under the roof'}
  ];
  var WALKS = [
    {id:'p50',    name:'About 50 feet',    note:'Water is close to the yard.'},
    {id:'p100',   name:'About 100 feet',   note:''},
    {id:'p150',   name:'About 150 feet',   note:''},
    {id:'p200',   name:'About 200 feet',   note:'Some marsh to cross.'},
    {id:'p300',   name:'300 feet or more', note:'Long marsh crossing.'},
    {id:'unsure', name:'Not sure',         note:'No problem. David will measure it from the county aerial.'}
  ];

  var S = {step:0, series:null, layout:null, features:[], walk:null, lead:null};
  var steps = [].slice.call(document.querySelectorAll('.step'));
  var TOTAL_STEPS = 5;
  function $(s){return document.querySelector(s)}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function seriesName(){var s=SERIES.filter(function(x){return x.id===S.series})[0]; return s?s.name:''}
  function layoutName(){var n=+String(S.layout||'').split('-')[1]; return seriesName()+' '+(['','I','II','III'][n]||'')}
  function featureAllowed(f){return !(f.liftOnly && NO_LIFT[S.series])}

  function go(n){
    S.step=n;
    steps.forEach(function(el){el.classList.toggle('on', +el.dataset.step===n)});
    [].forEach.call(document.querySelectorAll('.dots'),function(d){
      d.innerHTML=''; for(var i=1;i<=TOTAL_STEPS;i++){var e=document.createElement('i'); if(i<=n) e.className='on'; d.appendChild(e)}
    });
    window.scrollTo({top:0,behavior:'smooth'});
    track('step_'+n);
  }
  document.addEventListener('click',function(e){
    if(e.target.closest('[data-next]')) go(S.step+1);
    if(e.target.closest('[data-back]')) go(Math.max(0,S.step-1));
  });

  function card(img,title,blurb){
    return '<div class="pic"><img src="'+IMG+img+'" alt="'+esc(title)+' plan" decoding="async"></div><b>'+esc(title)+'</b><span>'+esc(blurb)+'</span>';
  }
  SERIES.forEach(function(sr){
    var b=document.createElement('button'); b.className='lay'; b.type='button';
    b.innerHTML=card(sr.id+'-2.webp', sr.name, sr.blurb);
    b.onclick=function(){ S.series=sr.id; S.layout=null; [].forEach.call(document.querySelectorAll('#series .lay'),function(x){x.classList.remove('on')}); b.classList.add('on');
      [].forEach.call(document.querySelectorAll('.pickName'),function(x){x.textContent=sr.name}); drawSizes(); setTimeout(function(){go(2)},220); };
    $('#series').appendChild(b);
  });
  function drawSizes(){
    var box=$('#sizes'); box.innerHTML='';
    SIZES.forEach(function(sz){
      var id=S.series+'-'+sz.n;
      var b=document.createElement('button'); b.className='lay'; b.type='button';
      b.innerHTML=card(id+'.webp', seriesName()+' '+sz.name, DESC[id]||sz.blurb);
      b.onclick=function(){ S.layout=id; [].forEach.call(box.querySelectorAll('.lay'),function(x){x.classList.remove('on')}); b.classList.add('on'); setTimeout(function(){go(3)},220); };
      box.appendChild(b);
    });
  }
  function drawFeatures(){
    var box=$('#features'); box.innerHTML='';
    S.features=S.features.filter(function(id){var f=FEATURES.filter(function(x){return x.id===id})[0]; return featureAllowed(f)});
    FEATURES.forEach(function(f){
      if(!featureAllowed(f)) return;
      var b=document.createElement('button'); b.className='chip'; b.type='button'; b.dataset.id=f.id;
      b.innerHTML='<span class="box"></span><span><b>'+esc(f.name)+'</b><span>'+esc(f.note)+'</span></span>';
      b.classList.toggle('on',S.features.indexOf(f.id)>-1);
      b.onclick=function(){
        var on=S.features.indexOf(f.id)>-1;
        if(on){ S.features=S.features.filter(function(x){return x!==f.id && !(f.id==='roof' && x==='metal')}); }
        else { S.features.push(f.id); if(f.needs && S.features.indexOf(f.needs)<0) S.features.push(f.needs); }
        [].forEach.call(box.querySelectorAll('.chip'),function(c){c.classList.toggle('on',S.features.indexOf(c.dataset.id)>-1)});
      };
      box.appendChild(b);
    });
  }
  WALKS.forEach(function(w){
    var b=document.createElement('button'); b.className='opt'; b.type='button';
    b.innerHTML='<span class="rad"></span><span><b>'+esc(w.name)+'</b>'+(w.note?'<span>'+esc(w.note)+'</span>':'')+'</span>';
    b.onclick=function(){ S.walk=w.id; [].forEach.call(document.querySelectorAll('.opt'),function(x){x.classList.remove('on')}); b.classList.add('on'); drawFeatures(); setTimeout(function(){go(4)},220); };
    $('#walk').appendChild(b);
  });

  function utmFields(){
    var p=new URLSearchParams(location.search), o={};
    ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','fbclid','gclid'].forEach(function(k){ if(p.get(k)) o[k]=p.get(k).slice(0,200); });
    return o;
  }
  function post(data){
    return fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded;charset=UTF-8'},body:new URLSearchParams(data).toString()})
      .then(function(r){ return r.json().catch(function(){return {ok:false}}).then(function(j){ j._status=r.status; return j; }); });
  }

  // Phone formats as they type: (910) 555-0123. A leading 1 is dropped.
  (function(){
    var ph=$('#lead').elements.phone;
    function fmt(){
      var d=ph.value.replace(/\D/g,''); if(d.length>10&&d[0]==='1') d=d.slice(1); d=d.slice(0,10);
      ph.value = d.length>6 ? '('+d.slice(0,3)+') '+d.slice(3,6)+'-'+d.slice(6) : d.length>3 ? '('+d.slice(0,3)+') '+d.slice(3) : d;
    }
    ph.addEventListener('input',fmt); ph.addEventListener('blur',fmt); ph.addEventListener('change',fmt);
  })();

  $('#lead').addEventListener('submit',function(e){
    e.preventDefault();
    var f=this, v=function(n){return (f.elements[n].value||'').trim()};
    var digits=v('phone').replace(/\D/g,''); if(digits.length===11&&digits[0]==='1') digits=digits.slice(1);
    var err='';
    if(v('name').split(/\s+/).length<2) err='Please enter your first and last name.';
    else if(!/^[2-9]\d{2}[2-9]\d{6}$/.test(digits)) err='Please enter a valid 10-digit mobile number.';
    else if(!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(v('email'))) err='Please enter a valid email so we can send your ballpark.';
    else if(v('address').length<6) err='Please add your property address (street and town is fine).';
    $('#err').textContent=err; if(err) return;

    S.lead={name:v('name'), phone:digits, email:v('email'), address:v('address')};
    var data=Object.assign({
      layout_id:S.layout, walk_id:S.walk, features:S.features.join(','),
      full_name:S.lead.name, phone:digits, email:S.lead.email, address:S.lead.address,
      consent:'yes', page_url:location.href.slice(0,500), company_website:v('company_website')
    }, utmFields());
    var btn=f.querySelector('button[type=submit]'); btn.setAttribute('aria-busy','true');
    var attempt=function(n){
      return post(data).then(function(j){
        if(j.ok) return j;
        if(j._status===400 && j.error) throw {msg:j.error};
        throw {retry:true};
      }).catch(function(x){
        if(x && x.msg) throw x;
        if(n>0) return new Promise(function(res){setTimeout(res,1200)}).then(function(){return attempt(n-1)});
        throw {msg:'Something went wrong sending your picks. Please try again, or call David at (910) 541-9769.'};
      });
    };
    attempt(1).then(function(){
      btn.removeAttribute('aria-busy');
      track('submit'); try{ if(window.fbq) fbq('track','Lead',{content_name:'Price Tool'}); }catch(_){}
      // Straight to the booking page (Spencer 12/31). If the browser blocks storage, show the in-page version instead.
      try{
        var nm=S.lead.name.split(/\s+/), pk=S.features.map(function(id){return FEATURES.filter(function(f){return f.id===id})[0].name.toLowerCase()});
        var wk=WALKS.filter(function(w){return w.id===S.walk})[0];
        sessionStorage.setItem('lm_pt',JSON.stringify({first:nm[0],last:nm.slice(1).join(' '),name:S.lead.name,phone:S.lead.phone,email:S.lead.email,address:S.lead.address,
          summary:'Your '+layoutName()+(pk.length?' with '+pk.join(', '):'')+', '+wk.name.toLowerCase()+' of pier.'}));
        location.href='book/'; return;
      }catch(_){}
      render(); go(6);
    },function(x){ btn.removeAttribute('aria-busy'); $('#err').textContent=x.msg; });
  });

  function render(){
    var first=S.lead.name.split(/\s+/)[0];
    var picks=S.features.map(function(id){return FEATURES.filter(function(f){return f.id===id})[0].name.toLowerCase()});
    var walk=WALKS.filter(function(w){return w.id===S.walk})[0];
    $('#rvTitle').textContent=first+', your ballpark is on its way';
    $('#rvPicks').textContent='Your '+layoutName()+(picks.length?' with '+picks.join(', '):'')+', '+walk.name.toLowerCase()+' of pier.';
    $('#rvSent').textContent='We just emailed your ballpark price to '+S.lead.email+'. If you don\u2019t see it in a few minutes, check your spam folder.';
    var q=new URLSearchParams({first_name:first,last_name:S.lead.name.split(/\s+/).slice(1).join(' '),phone:S.lead.phone,email:S.lead.email,address:S.lead.address,utm_source:'price-tool',utm_medium:'website'});
    $('#bookBtn').href = BOOKING_URL+(BOOKING_URL.indexOf('?')>-1?'&':'?')+q.toString();
  }
  $('#bookBtn').addEventListener('click',function(){ track('book_click'); });
  $('#textBtn').addEventListener('click',function(){
    var b=this;
    post({intent:'text-me', full_name:S.lead.name, phone:S.lead.phone, email:S.lead.email, page_url:location.href.slice(0,500)})
      .catch(function(){});
    b.style.display='none'; $('#textThanks').style.display='block'; track('text_me');
  });
  function track(name){ try{ if(window.fbq) fbq('trackCustom','PriceTool_'+name); }catch(e){} }
  // Fetch every picture up front (about 0.5 MB in all) so the next screen is already there when they tap.
  (function(){
    var names=['walk-long-marsh.webp','hero-masonboro.webp'];
    ['creekside','shoreline','masonboro','ocracoke','hatteras','flagship'].forEach(function(s){ names.unshift(s+'-2.webp'); names.push(s+'-1.webp',s+'-3.webp'); });
    var keep=[]; function load(){ names.forEach(function(n){ var i=new Image(); i.decoding='async'; i.src=IMG+n; keep.push(i); }); window.__ptImgs=keep; }
    if(document.readyState==='complete') load(); else window.addEventListener('load',load);
  })();
  go(0);
})();
