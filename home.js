(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var peek=document.getElementById('peek');
  function rise(){requestAnimationFrame(function(){peek.classList.add('up')})}

  // 입구 영상: 처음 방문했을 때 한 번만. 본 뒤에는(건너뛰어도) 다시 나오지 않고, 영상 파일도 받지 않는다
  var box=document.getElementById('intro'), v=document.getElementById('introv'), seen=null;
  try{seen=localStorage.getItem('kw_intro')}catch(e){}
  if(seen||reduce){rise();return start()}
  var done=false;
  function end(){if(done)return;done=true;box.classList.add('out');document.body.classList.remove('introing');
    try{localStorage.setItem('kw_intro','1')}catch(e){}
    setTimeout(function(){box.hidden=true},800);setTimeout(rise,500)}
  box.hidden=false;document.body.classList.add('introing');
  v.poster='img/intro-poster.webp';v.src='img/intro.mp4';
  document.getElementById('skip').onclick=end;
  v.addEventListener('ended',end);v.addEventListener('error',end);
  var pr=v.play();if(pr&&pr.catch)pr.catch(end);
  setTimeout(function(){if(!done&&v.paused&&v.currentTime===0)end()},2500);
  start();

  function start(){
    // 아이폰으로 들어오면 위쪽 "앱 받기"는 App Store 로
    if(/iPhone|iPad|iPod/.test(navigator.userAgent)){var g=document.getElementById('getapp');if(g)g.href='https://apps.apple.com/kr/app/id6829109381'}
    // SNS 링크(kiwoot.com/?utm_source=threads&utm_medium=post 등)로 들어오면 그 유입 경로를 Play 버튼에 그대로 넘긴다 (D-070)
    var q=location.search.match(/[?&]utm_source=([^&#]+)/), m=location.search.match(/[?&]utm_medium=([^&#]+)/);
    if(!q)return;
    var ref=encodeURIComponent('utm_source='+decodeURIComponent(q[1])+(m?'&utm_medium='+decodeURIComponent(m[1]):''));
    var as=document.querySelectorAll('a[href^="https://play.google.com/store/apps/details?id=com.twoguns.kiwoot"]');
    for(var i=0;i<as.length;i++)as[i].href='https://play.google.com/store/apps/details?id=com.twoguns.kiwoot&referrer='+ref;
  }
})();
