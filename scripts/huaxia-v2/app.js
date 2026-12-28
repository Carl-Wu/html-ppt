(function(){
  const slides=[...document.querySelectorAll('.slide')];
  const total=slides.length;let cur=0;const chartInstances=new Map();
  const $=id=>document.getElementById(id);

  function buildNav(){
    const groups={};slides.forEach((s,i)=>{const g=s.dataset.chapter||'汇报框架';(groups[g]||(groups[g]=[])).push({i,title:s.dataset.title||''});});
    $('navDrop').innerHTML=Object.entries(groups).map(([g,items])=>`<div class="nd-grp">${g}</div>`+items.map(x=>`<div class="nd-item" data-idx="${x.i}" onclick="goSlide(${x.i});closeNav()"><span class="nd-item-num">${String(x.i+1).padStart(2,'0')}</span><span class="nd-item-label">${x.title}</span></div>`).join('')).join('');
  }

  function chartTheme(){return {textStyle:{fontFamily:'-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif'},color:['#0c64b8','#00a7b5','#f0a92f','#6c5ce7','#c53f49']};}
  function initChart(id,option){
    const el=$(id);if(!el||!window.echarts)return;let c=echarts.getInstanceByDom(el);if(!c)c=echarts.init(el);c.setOption(Object.assign(chartTheme(),option));chartInstances.set(id,c);
  }
  function initCharts(n){
    if(n===4){
      initChart('chartOps',{grid:{left:44,right:18,top:24,bottom:30},tooltip:{trigger:'axis'},xAxis:{type:'category',data:['用户','年均合同','调度任务','Java文件'],axisLine:{show:false},axisTick:{show:false}},yAxis:{type:'value',splitLine:{lineStyle:{color:'#edf3f9'}}},series:[{type:'bar',data:[400,350,110,5000],barWidth:26,itemStyle:{borderRadius:[7,7,0,0],color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#2f91d9'},{offset:1,color:'#0c64b8'}])},label:{show:true,position:'top',color:'#24496f'}}]});
    }
    if(n===9){
      initChart('chartIncident',{tooltip:{},series:[{type:'graph',layout:'force',roam:false,force:{repulsion:140,edgeLength:[55,100]},label:{show:true,fontSize:11,color:'#25496f'},lineStyle:{color:'#79a8cf',width:1.5},data:[{name:'上游中断',symbolSize:48,itemStyle:{color:'#c53f49'}},{name:'主任务失败',symbolSize:38},{name:'下游告警A',symbolSize:32},{name:'下游告警B',symbolSize:32},{name:'业务咨询',symbolSize:32},{name:'人工补位',symbolSize:42,itemStyle:{color:'#f0a92f'}}],links:[{source:'上游中断',target:'主任务失败'},{source:'主任务失败',target:'下游告警A'},{source:'主任务失败',target:'下游告警B'},{source:'下游告警A',target:'业务咨询'},{source:'下游告警B',target:'人工补位'}]}]});
    }
    if(n===25){
      initChart('chartCalendar',{grid:{left:72,right:18,top:20,bottom:32},tooltip:{position:'top'},xAxis:{type:'category',data:['1','2','3','4','5','6','7','8','9','10','11','12'],splitArea:{show:true}},yAxis:{type:'category',data:['合同生效','收款核销','日终计提','征信更新','监管出报'],splitArea:{show:true}},visualMap:{min:0,max:4,show:false,inRange:{color:['#edf3f9','#cbeeed','#49b5c1','#1e7fc0','#f0a92f']}},series:[{type:'heatmap',data:[[0,0,4],[1,0,2],[2,1,4],[3,1,2],[4,2,4],[5,2,2],[6,3,3],[7,3,1],[8,4,4],[9,4,2],[10,0,2],[11,2,2]],label:{show:true,formatter:p=>({3:'关键',4:'高峰'}[p.value[2]]||'')},emphasis:{itemStyle:{shadowBlur:8,shadowColor:'rgba(0,0,0,.2)'}}}]});
    }
    if(n===30){
      initChart('chartRadar',{radar:{radius:'66%',indicator:[{name:'规则解释',max:100},{name:'独立修改',max:100},{name:'构建部署',max:100},{name:'恢复演练',max:100},{name:'报表比对',max:100},{name:'智能体运维',max:100}],splitArea:{areaStyle:{color:['#f8fbff','#eef6ff']}}},series:[{type:'radar',data:[{value:[92,88,86,84,90,82],name:'交接能力目标',areaStyle:{color:'rgba(12,100,184,.20)'},lineStyle:{color:'#0c64b8'}}]}]});
    }
    if(n===33){
      initChart('chartBatch',{grid:{left:42,right:18,top:24,bottom:28},tooltip:{trigger:'axis'},xAxis:{type:'category',data:['18:00','20:00','22:00','00:00','02:00','04:00'],axisLine:{show:false}},yAxis:{type:'value',splitLine:{lineStyle:{color:'#edf3f9'}}},series:[{name:'实际耗时',type:'line',smooth:true,data:[12,18,31,42,28,16],areaStyle:{color:'rgba(12,100,184,.10)'},lineStyle:{color:'#0c64b8',width:3}},{name:'异常重试',type:'bar',data:[0,0,2,5,3,1],barWidth:14,itemStyle:{color:'#f0a92f',borderRadius:[5,5,0,0]}}]});
    }
    if(n===58){
      const names=['在用系统运行保障','摸底与立项准备','交接与实操验证','接管后运行复核','需求分批实施','资产接口重点联调','报表迁移及切换','信创对照与试点','年终保障与接续'];
      const data=[[0,12,0],[1,3,1],[4,6,2],[7,9,3],[7,12,4],[8,9,5],[0,12,6],[8,11,7],[11,12,8]];
      initChart('chartGantt',{grid:{left:138,right:18,top:30,bottom:32},tooltip:{formatter:p=>`${names[p.value[2]]}<br>${p.value[0]+1}月—${p.value[1]}月`},xAxis:{type:'value',min:0,max:12,interval:1,axisLabel:{formatter:v=>v?v+'月':''}},yAxis:{type:'category',data:names,inverse:true,axisTick:{show:false},axisLine:{show:false}},series:[{type:'custom',renderItem:function(params,api){const y=api.value(2),a=api.coord([api.value(0),y]),b=api.coord([api.value(1),y]),h=api.size([0,1])[1]*.42;return {type:'rect',shape:{x:a[0],y:a[1]-h/2,width:b[0]-a[0],height:h,r:6},style:{fill:y===2||y===6?'#00a7b5':'#1269b4'}}},encode:{x:[0,1],y:2},data:data}]});
    }
    if(n===71){initChart('chartDemand',{tooltip:{trigger:'item'},legend:{bottom:0},series:[{type:'pie',radius:['50%','72%'],center:['50%','44%'],label:{formatter:'{b}\n{c}项'},data:[{name:'待确认',value:3,itemStyle:{color:'#f0a92f'}},{name:'未开始',value:17,itemStyle:{color:'#0c64b8'}}]}]});}
    setTimeout(()=>chartInstances.forEach(c=>c.resize()),60);
  }

  function initThree(){
    const host=$('cover3d');if(!host||!window.THREE)return;const renderer=new THREE.WebGLRenderer({canvas:host,alpha:true,antialias:true});renderer.setPixelRatio(Math.min(devicePixelRatio,2));const scene=new THREE.Scene();const camera=new THREE.PerspectiveCamera(40,650/900,.1,100);camera.position.z=8;const group=new THREE.Group();scene.add(group);const geo=new THREE.BufferGeometry();const pts=[];for(let i=0;i<650;i++){const r=2.2+Math.random()*1.3,a=Math.random()*Math.PI*2;pts.push(Math.cos(a)*r,(Math.random()-.5)*3.2,Math.sin(a)*r);}geo.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));const points=new THREE.Points(geo,new THREE.PointsMaterial({color:0x57d6ff,size:.035,transparent:true,opacity:.82}));group.add(points);const torus=new THREE.Mesh(new THREE.TorusKnotGeometry(1.45,.035,180,10,2,3),new THREE.MeshBasicMaterial({color:0x2a88d8,transparent:true,opacity:.6}));torus.rotation.x=.4;group.add(torus);function resize(){const w=host.clientWidth||650,h=host.clientHeight||900;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();}resize();function loop(t){group.rotation.y=t*.00012;group.rotation.x=Math.sin(t*.00008)*.08;renderer.render(scene,camera);requestAnimationFrame(loop);}requestAnimationFrame(loop);window.addEventListener('resize',resize);
  }

  function activateInteractions(slide){
    slide.querySelectorAll('.knowledge-tab').forEach(btn=>btn.onclick=()=>{const key=btn.dataset.tab;slide.querySelectorAll('.knowledge-tab').forEach(x=>x.classList.toggle('active',x===btn));slide.querySelectorAll('.knowledge-pane').forEach(x=>x.classList.toggle('active',x.dataset.pane===key));});
    slide.querySelectorAll('.layer').forEach(el=>el.onclick=()=>el.classList.toggle('active'));
    slide.querySelectorAll('.sim-tab').forEach(btn=>btn.onclick=()=>{const key=btn.dataset.scenario;slide.querySelectorAll('.sim-tab').forEach(x=>x.classList.toggle('active',x===btn));slide.querySelectorAll('.scenario-pane').forEach(x=>x.classList.toggle('active',x.dataset.scenario===key));});
    const tip=slide.querySelector('.tool-tip');slide.querySelectorAll('[data-tip]').forEach(el=>{el.onmouseenter=()=>{if(!tip)return;tip.innerHTML=el.dataset.tip;tip.classList.add('show');const r=el.getBoundingClientRect(),sr=slide.getBoundingClientRect();tip.style.left=Math.min(sr.width-300,r.left-sr.left+10)+'px';tip.style.top=(r.bottom-sr.top+8)+'px';};el.onmouseleave=()=>tip&&tip.classList.remove('show');});
    slide.querySelectorAll('.diagram-node').forEach(el=>el.onclick=()=>{el.classList.toggle('active');const id=el.dataset.node;slide.querySelectorAll('.link-line').forEach(l=>{const hit=l.dataset.a===id||l.dataset.b===id;l.classList.toggle('hot',hit);l.classList.toggle('dim',!hit&&slide.querySelector('.diagram-node.active'));});});
  }

  function closeNav(){$('navDrop').classList.remove('open');$('navIdx').classList.remove('open');}
  window.goSlide=function(n){if(n<0||n>=total)return;slides[cur].classList.remove('active');cur=n;const s=slides[cur];s.classList.add('active');$('navCurr').textContent=String(n+1).padStart(2,'0');$('ftrCurr').textContent=n+1;$('topbarTitle').textContent=s.dataset.title||'';$('prog').style.width=((n+1)/total*100)+'%';['prevBtn','prevBtn2'].forEach(id=>{if($(id))$(id).disabled=n===0});['nextBtn','nextBtn2'].forEach(id=>{if($(id))$(id).disabled=n===total-1});document.querySelectorAll('.nd-item').forEach(x=>x.classList.toggle('active',+x.dataset.idx===n));activateInteractions(s);initCharts(n);if($('cover3d'))$('cover3d').style.display=n===0?'block':'none';};
  window.shiftSlide=function(delta){goSlide(cur+delta);};
  window.toggleNav=function(){$('navDrop').classList.toggle('open');$('navIdx').classList.toggle('open');};
  document.addEventListener('click',e=>{if(!e.target.closest('.nav-idx')&&!e.target.closest('.nav-drop'))closeNav();});
  document.addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)){e.preventDefault();goSlide(cur+1);}if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){e.preventDefault();goSlide(cur-1);}if(e.key==='Home')goSlide(0);if(e.key==='End')goSlide(total-1);if(e.key==='Escape')closeNav();if(e.key.toLowerCase()==='f'){if(!document.fullscreenElement)document.documentElement.requestFullscreen?.();else document.exitFullscreen?.();}});
  window.addEventListener('resize',()=>{chartInstances.forEach(c=>c.resize());});
  buildNav();initThree();activateInteractions(slides[0]);goSlide(0);
})();
