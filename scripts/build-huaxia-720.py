#!/usr/bin/env python3
"""
由 huaxia-finance-lease-2027-v6.html 生成 720p 版 huaxia-core-system.html。

变换（全部基于 1920×1080 设计画布）：
  1) 删除 max-width:1280px 断点（否则 720p 窗口会按窄屏断点把网格降为单列）
  2) vw 字号 clamp() 固定为 1920 下的取值；100vh 改为 1080px
  3) 增加 #fit-wrap 容器：1920×1080 固定画布，JS fitStage() 等比缩放到窗口
"""
import re
import sys

SRC = 'public/slides/huaxia-finance-lease-2027-v6.html'
DST = 'public/slides/huaxia-core-system.html'

OLD_MQ = """@media(max-width:1280px){
  .slide-inner{padding:54px 26px 30px}
  .kpi-grid{grid-template-columns:repeat(3,1fr)}
  .grid-3,.grid-4{grid-template-columns:1fr}
  .prob-grid,.grid-2{grid-template-columns:1fr}
  .q-grid{grid-template-columns:1fr}
  .org-row{grid-template-columns:1fr}
  .hx-brand{padding-left:0}
}
"""

FIT_CSS = "#fit-wrap{position:fixed;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;overflow:hidden;background:var(--bg)}\n"

ZOOM = {
    'slide2': 1.45,
    'slide3': 1.1,
    'slide4': 1.14,
    'slide5': 1.78,
    'slide6': 1.7,
    'slide7': 1.54,
    'slide8': 1.43,
    'slide9': 1.65,
    'slide10': 1.75,
    'slide11': 1.75,
    'slide12': 1.95,
    'slide13': 1.3,
    'slide16': 1.25,
    'slide17': 1.2,
    'slide18': 1.3,
    'slide19': 1.24,
    'slide20': 1.85,
    'slide21': 1.66,
    'slide22': 1.43,
    'slide23': 1.45,
    'slide24': 1.85,
    'slide25': 1.62,
    'slide26': 1.1,
}
TABZOOM = {
    'slide13': {'t1': 1.76, 't2': 1.64, 't3': 1.2, 't4': 1.36},
    'slide16': {'t1': 1.45, 't2': 1.1, 't4': 1.05, 't5': 1.05},
    'slide17': {'t1': 1.7, 't2': 1.8, 't4': 1.45},
    'slide24': {'t1': 1.05, 't2': 1.1, 't3': 1.25},
}
TABZOOM_CSS = ''.join(
    f'#{sk} .sheet[data-sheet="{tk}"]{{zoom:{tv}}}\n'
    for sk, tabs in TABZOOM.items() for tk, tv in tabs.items()
)

ZOOM_CSS = (
    '/* 按页放大正文：zoom 取到刚好不溢出（文字填充 88–98%）；'
    '标题 36 / 眉标 20 / KPI 标签 16 用 --hz 反推，保持视觉字号不随 zoom 变 */\n'
    + '\n'.join(f'#{k} .content-wrapper{{zoom:{v};--hz:{v}}}' for k, v in ZOOM.items()) + '\n'
    + '#fit-wrap .content-title{font-size:calc(36px / var(--hz,1))}\n'
    + '#fit-wrap .page-kicker{font-size:calc(20px / var(--hz,1))}\n'
    + '#fit-wrap .kpi .kl{font-size:calc(16px / var(--hz,1))}\n'
    + TABZOOM_CSS
    # 4.7 需求清单表：720p 下容器更紧，用压缩行高换取更大字号
    + '#slide26 .tbl-sm{font-size:16.5px;line-height:1.4}\n'
    + '#slide26 .tbl-sm th,#slide26 .tbl-sm td{padding:5px 8px}\n'
    + '#slide26 .tbl-sm .st{font-size:13px}\n'
    # 第 16 页：合并后内容偏挤，缩小 lead / card-h / p 字号避免卡片压到 fig-band
    + '#slide13 .sheet[data-sheet="t4"] .lead{font-size:14px;line-height:1.7;padding:8px 16px}\n'
    + '#slide13 .sheet[data-sheet="t4"] .grid-3 .card-h{font-size:15px}\n'
    + '#slide13 .sheet[data-sheet="t4"] .grid-3 .glass-card p{font-size:11.5px!important;line-height:1.6}\n'
    + '#slide13 .sheet[data-sheet="t4"] .grid-3 .glass-card{padding:10px 14px}\n'
    # 结束语：删第一段后整体放大 1.5 倍
    + '#slide27 .end-content{zoom:1.5}\n'
)

# 顶栏 / 页脚：高度、字号、图片再放大 10%（2026-12-29，累计 1.15×1.10 = 1.265）
CHROME_CSS = (
    '/* 顶栏 / 页脚 再放大 10% */\n'
    '.topbar{height:60.5px;background-size:auto 60.5px}\n'
    '#prog{top:60.5px}\n'
    '.ftr{height:38.5px}\n'
    '.topbar-right{font-size:15.8px}\n'
    '.topbar-title{font-size:19.6px}\n'
    '.nav-idx b{font-size:19px}\n'
    '.nav-idx .sep{font-size:16.5px}\n'
    '.nav-idx .arrow{font-size:11.4px}\n'
    '.nav-idx #navTotal{font-size:14px!important}\n'
    '.nd-grp{font-size:15.8px}\n'
    '.nd-item-num{font-size:17px}\n'
    '.nd-item-label{font-size:19px}\n'
    '.ftr-l{font-size:14.5px}\n'
    '.ftr-r button{font-size:25.3px}\n'
    '.ftr-page{font-size:16.5px}\n'
    # 顶栏里的图片同步 +10%
    '.hx-brand img{height:28.6px}\n'
    '.hx-brand img.esen{height:23.1px}\n'
    'img[src*="huaxia.png"]{height:39.6px;padding:5.5px}\n'
    '.hx-brand i{height:22px}\n'
    # 顶栏变高（60.5），正文上边距同步下移，避免被压
    '.slide-inner,.slide-content .slide-inner,.slide-cover .slide-inner,'
    '.slide-toc .slide-inner,.slide-end .slide-inner{padding-top:65px}\n'
    # KPI 卡片文字垂直居中
    '.kpi{display:flex;flex-direction:column;justify-content:center}\n'
    # 封面 cover-content 内文字与图片整体放大 20%
    '#slide0 .cover-content{zoom:1.2}\n'
)

# 第二页：换成 huaxia-core-system-v2.html 第 2 页的目录风格（卡片列表 + 时间卡）
# 尺寸按 v2（1280 设计）等比约 ×1.43 换算到本文件的 1920×1080 设计画布
TOC_V2_CSS = (
    '/* ===== 第二页：v2 目录风格（卡片列表 + 时间卡） ===== */\n'
    '.slide-toc .slide-inner{position:absolute;inset:0;justify-content:flex-start;align-items:stretch}\n'
    '.v2toc{width:100%;display:flex;flex-direction:column;min-height:0}\n'
    '.v2toc-head{margin-bottom:20px}\n'
    '.v2toc-kicker{font-size:20px;font-weight:800;letter-spacing:3.6px;color:var(--brand);margin-bottom:12px}\n'
    '.v2toc-title{font-size:59px;line-height:1.22;color:var(--text);font-weight:800;letter-spacing:-.8px}\n'
    '.v2toc-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}\n'
    '.v2toc-card{background:rgba(255,255,255,.91);border:1px solid var(--card-border);border-radius:23px;'
    'padding:28px 31px;box-shadow:0 9px 26px rgba(13,61,116,.065);position:relative;overflow:hidden}\n'
    '.v2toc-index{font-size:18.5px;font-weight:800;color:var(--brand);letter-spacing:1.9px;margin-bottom:15px}\n'
    '.v2toc-card h3{font-size:28.5px;line-height:1.3;color:var(--text);margin-bottom:12px}\n'
    '.v2toc-ul{list-style:none;padding:0;margin:0}\n'
    '.v2toc-ul li{font-size:18.5px;line-height:1.4;color:var(--text2);padding:6px 0;cursor:pointer}\n'
    '.v2toc-ul li:hover{color:var(--brand)}\n'
    '.v2toc-ul li i{font-style:normal;color:var(--brand);font-weight:700;margin-right:8px}\n'
    '.v2toc-ul li span{display:block;font-size:16.5px;color:var(--text3)}\n'
    '.v2toc-timeline{display:grid;grid-template-columns:repeat(4,1fr);gap:21px;margin-top:18px}\n'
    '.v2toc-time{border-top:5px solid var(--brand);background:#fff;border-radius:0 0 19px 19px;'
    'padding:21px 24px;box-shadow:var(--shadow);min-height:176px}\n'
    '.v2toc-time b{display:block;color:var(--brand);font-size:20px;margin-bottom:7px}\n'
    '.v2toc-time strong{display:block;color:var(--text);font-size:25px;margin-bottom:7px}\n'
    '.v2toc-time p{font-size:20px;line-height:1.45;color:var(--text2)}\n'
)

# 第一页（封面）：v2 第 1 页的动态粒子（three.js 点云 + 环面结）
COVER3D_CSS = (
    '#slide0 .slide-inner{position:absolute;inset:0}\n'
    '.cover-3d{position:absolute;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}\n'
    '#slide0 .cover-content{position:relative;z-index:2}\n'
    # 封面文字 / 图片 3D：透视 + 分层景深 + 鼠标视差（2026-12-29）
    '#slide0 .slide-inner{perspective:1500px;perspective-origin:50% 42%}\n'
    '#slide0 .cover-content{transform-style:preserve-3d;will-change:transform}\n'
    '#slide0 .cover-tagline{transform:translateZ(80px)}\n'
    '#slide0 .cover-kicker{transform:translateZ(50px)}\n'
    '#slide0 .cover-title{transform:translateZ(120px);text-shadow:0 12px 28px rgba(0,102,255,.18)}\n'
    '#slide0 .cover-divider{transform:translateZ(95px)}\n'
    '#slide0 .cover-subtitle{transform:translateZ(70px)}\n'
    '#slide0 .cover-meta{transform:translateZ(95px)}\n'
    '#slide0 .cover-bottom{transform:translateZ(55px)}\n'
)

COVER3D_JS = """
/* ===== 封面 3D 粒子（沿用 v2 第 1 页的 three.js 效果） ===== */
(function(){
  var host=document.getElementById('cover3d');
  if(!host||!window.THREE)return;
  var renderer=new THREE.WebGLRenderer({canvas:host,alpha:true,antialias:true});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
  var scene=new THREE.Scene();
  var camera=new THREE.PerspectiveCamera(40,host.clientWidth/Math.max(host.clientHeight,1),0.1,100);
  camera.position.z=11;
  var group=new THREE.Group(); scene.add(group);
  var geo=new THREE.BufferGeometry(); var pts=[];
  for(var i=0;i<3000;i++){var r=2.2+Math.random()*4.9,a=Math.random()*Math.PI*2;pts.push(Math.cos(a)*r,(Math.random()-.5)*8,Math.sin(a)*r);}
  geo.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));
  group.add(new THREE.Points(geo,new THREE.PointsMaterial({color:0x2f8fe0,size:.035,transparent:true,opacity:.55})));
  function resize(){var w=host.clientWidth||1920,h=host.clientHeight||1080;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();}
  resize(); window.addEventListener('resize',resize);
  function loop(t){
    requestAnimationFrame(loop);
    var s0=document.getElementById('slide0');
    if(s0&&!s0.classList.contains('active'))return;
    group.rotation.y=t*.00012; group.rotation.x=Math.sin(t*.00008)*.08;
    renderer.render(scene,camera);
  }
  requestAnimationFrame(loop);
})();

/* ===== 封面文字 / 图片 3D 视差（鼠标移动时倾斜，静止时缓慢摆动） ===== */
(function(){
  var host=document.getElementById('slide0');
  if(!host)return;
  var card=host.querySelector('.cover-content');
  if(!card)return;
  var tx=0,ty=0,cx=0,cy=0,hover=false;
  host.addEventListener('mousemove',function(e){
    var r=host.getBoundingClientRect();
    tx=((e.clientX-r.left)/r.width-.5)*2;
    ty=((e.clientY-r.top)/r.height-.5)*2;
  });
  host.addEventListener('mouseleave',function(){tx=0;ty=0;});
  function loop(t){
    requestAnimationFrame(loop);
    if(!host.classList.contains('active'))return;
    var ax=tx, ay=ty;
    if(!host.matches(':hover')){ ax=Math.sin(t*.00045)*.35; ay=Math.cos(t*.0003)*.2; }
    cx+=(ax-cx)*.09; cy+=(ay-cy)*.09;
    card.style.transform='rotateY('+(cx*6).toFixed(2)+'deg) rotateX('+(-cy*4).toFixed(2)+'deg)';
  }
  requestAnimationFrame(loop);
})();
"""


# 结束页（slide25）：沿用封面的 3D 粒子背景 + 文字 3D
END3D_CSS = (
    '#slide25 .slide-inner{position:absolute;inset:0;perspective:1500px;perspective-origin:50% 42%}\n'
    '#slide25 .end-content{position:relative;z-index:2;transform-style:preserve-3d;will-change:transform}\n'
    '#slide25 .end-badge{transform:translateZ(50px)}\n'
    '#slide25 .end-title{transform:translateZ(120px);text-shadow:0 12px 28px rgba(0,102,255,.18)}\n'
    '#slide25 .end-line{transform:translateZ(95px)}\n'
    '#slide25 .end-sub{transform:translateZ(70px)}\n'
    '#slide25 .end-divider{transform:translateZ(95px)}\n'
    '#slide25 .end-contact{transform:translateZ(55px)}\n'
)
END3D_JS = (COVER3D_JS
            .replace("getElementById('cover3d')", "getElementById('end3d')")
            .replace("getElementById('slide0')", "getElementById('slide25')")
            .replace("querySelector('.cover-content')", "querySelector('.end-content')"))


# 4.3–4.6 四个季度页合并为一页（用户 2026-12-30 要求），后续页码整体前移 3
QUARTER_MERGED_HTML = """<!-- P25 4.3 2027 年季度计划（Q1–Q4） -->
<div class="slide slide-content" id="slide25">
<div class="slide-wrapper"><div class="slide-inner">
<div class="content-wrapper" style="gap:8px">
<div class="page-kicker"><span class="kk-line"></span>第四章 · 项目实施计划与资源保障</div>
<div class="content-title">4.3 2027 年季度计划 · 立项准备 → 交接验证 → 运行检验 → 专项切换</div>
<div class="lead" style="padding:9px 18px">全年四个阶段，每季度一个主线、一个交付节点，季度成果作为下一季度的输入；交接与切换集中在二季度完成，三四季度以实际运行结果检验接管效果。</div>
<div class="q-grid" style="grid-template-columns:repeat(4,1fr)">
<div class="glass-card q-col">
<div class="q-head"><span class="qm">Q1 · 1–3 月</span>立项准备</div>
<ul>
<li>1 月 确定<strong>在用对象与接收范围</strong>，标出业务日历上的关键窗口</li>
<li>2 月 建立<strong>工作量依据</strong>、首批知识样本与外部依赖</li>
<li>3 月 提交立项支撑材料：范围、工作量、实施安排、核验建议、专项计划</li>
</ul>
<div class="q-out"><b>季度节点：</b>在用对象与接收范围初表 · 估算依据</div>
</div>
<div class="glass-card q-col">
<div class="q-head"><span class="qm">Q2 · 4–6 月</span>交接验证与责任切换</div>
<ul>
<li>4 月 按岗位倒排查<strong>文档覆盖</strong>（可用 / 部分 / 未覆盖 / 待验证），明确主责、复核与备份</li>
<li>5 月 独立验证：调息后部分核销演练、报表专项比对</li>
<li>6 月 核对新增补丁与配置后完成切换，形成交接结论</li>
</ul>
<div class="q-out"><b>季度节点：</b>交接结论 · 知识库首版 · 交叉验证记录</div>
</div>
<div class="glass-card q-col">
<div class="q-head"><span class="qm">Q3 · 7–9 月</span>以实际运行检验接管效果</div>
<ul>
<li>7 月 统一受理，<strong>首个独立版本</strong>上线，一项 AI 辅助试点</li>
<li>8 月 资产接口联调，重复处理问题治理</li>
<li>9 月 用复验结果形成下一阶段实施依据（信创 / 报表 / 智能体）</li>
</ul>
<div class="q-out"><b>季度节点：</b>可推广范围 · 待补测项目 · Q4 实施建议</div>
</div>
<div class="glass-card q-col">
<div class="q-head"><span class="qm">Q4 · 10–12 月</span>专项切换与年终保障</div>
<ul>
<li>10 月 对比接管前后的实际工作，复核<strong>备份能力</strong></li>
<li>11 月 报表逐张核对、信创与微服务试点、智能体分批开放</li>
<li>12 月 年终与跨年运行保障，未完成事项结转</li>
</ul>
<div class="q-out"><b>季度节点：</b>年度服务结果 · 下一年度优先工作</div>
</div>
</div>
<div class="hint">季度首尾相接：3 月材料 → 4 月交接底表；5 月验证样本 → 6 月切换前复查；6 月未到期观察项转入 7 月；9 月复验结果形成 Q4 实施建议；12 月未完成事项按原单号结转下一年度。</div>
</div>
</div></div>
</div>
"""


def merge_quarter_pages(s: str) -> str:
    """把 slide25–28（4.3–4.6 季度计划）合并为一页，并把后续页码整体前移。"""
    i = s.find('<!-- P25 4.3 第一季度计划 -->')
    j = s.find('<!-- P29 4.7 已知需求规划 -->')
    assert 0 < i < j, '季度页定位失败'
    s = s[:i] + QUARTER_MERGED_HTML + s[j:]

    old_toc = ('<li onclick="goSlide(25)"><i>4.3</i>第一季度计划<span>1–3 月 · 3 月立项支撑材料</span></li>\n'
               '<li onclick="goSlide(26)"><i>4.4</i>第二季度计划<span>4–6 月 · 交接验证与责任切换</span></li>\n'
               '<li onclick="goSlide(27)"><i>4.5</i>第三季度计划<span>7–9 月 · 联调治理与实施依据</span></li>\n'
               '<li onclick="goSlide(28)"><i>4.6</i>第四季度计划<span>10–12 月 · 专项切换与年终</span></li>')
    new_toc = '<li onclick="goSlide(25)"><i>4.3</i>2027 年季度计划（Q1–Q4）<span>立项准备 → 交接验证 → 运行检验 → 专项切换</span></li>'
    assert old_toc in s, '目录条目不匹配'
    s = s.replace(old_toc, new_toc, 1)

    # 目录第四章页码范围（P24–P30 → P24–P27）
    assert '第四章\u3000P24 – P30' in s
    s = s.replace('第四章\u3000P24 – P30', '第四章\u3000P24 – P27', 1)

    # 页面 id / CSS 选择器整体前移
    s = s.replace('slide29', 'slide26').replace('slide30', 'slide27')
    s = s.replace('goSlide(29)', 'goSlide(26)')

    old_titles = '"4.3 2027年第一季度计划","4.4 2027年第二季度计划","4.5 2027年第三季度计划","4.6 2027年第四季度计划","4.7 已知需求规划",'
    new_titles = '"4.3 2027年季度计划（Q1–Q4）","4.7 已知需求规划",'
    assert old_titles in s, 'navTitles 不匹配'
    s = s.replace(old_titles, new_titles, 1)

    old_groups = '["第四章 · 实施计划与资源保障",23,29],\n["第五章 · 结束语",30,30]];'
    new_groups = '["第四章 · 实施计划与资源保障",23,26],\n["第五章 · 结束语",27,27]];'
    assert old_groups in s, 'navGroups 不匹配'
    s = s.replace(old_groups, new_groups, 1)

    assert 'var total=31, cur=0;' in s
    s = s.replace('var total=31, cur=0;', 'var total=28, cur=0;', 1)
    assert 'id="navTotal">31<' in s
    s = s.replace('id="navTotal">31<', 'id="navTotal">28<', 1)
    assert '<span id="ftrCurr">1</span> / 31<' in s
    s = s.replace('<span id="ftrCurr">1</span> / 31<', '<span id="ftrCurr">1</span> / 28<', 1)
    return s


def apply_edits(s: str) -> str:
    """同步用户在生成物上的手改（重建后不丢）。"""
    # 1.1 标题用词：缘起 → 缘由（目录 / 注释 / 标题 / navTitles 共 4 处）
    assert s.count('缘起') == 4, s.count('缘起')
    s = s.replace('缘起', '缘由')

    # 1.1 删除 blk-title 的说明性副标题
    old = ('<div class="blk-title">从多方协作到项目制承接'
           '<span class="bt-sub">按正文 1.1 与图 1-2 相关描述整理</span></div>')
    assert old in s
    s = s.replace(old, '<div class="blk-title">从多方协作到项目制承接</div>', 1)

    # 1.4 删除底部 hint
    m = re.search(r'<div class="hint">2027 年节点：.*?</div>\n', s)
    assert m, '1.4 hint 未找到'
    s = s[:m.start()] + s[m.end():]

    # 4.7 已知需求规划 → 4.4（4.3 合并后编号顺延）
    assert s.count('4.7 已知需求规划') == 3, s.count('4.7 已知需求规划')
    s = s.replace('4.7 已知需求规划', '4.4 已知需求规划')
    assert '<i>4.7</i>已知需求规划' in s
    s = s.replace('<i>4.7</i>已知需求规划', '<i>4.4</i>已知需求规划', 1)

    # 第 16 页 lead 加 EsXCode 前缀
    assert '信创改造。AI 辅助开发覆盖' in s
    s = s.replace('信创改造。AI 辅助开发覆盖', '信创改造。EsXCode AI 辅助开发覆盖', 1)

    # 图表 y 轴标签去空格
    assert "'容量超 100MB 的表'" in s
    s = s.replace("'容量超 100MB 的表'", "'容量超100MB的表'", 1)

    # 第三章名称简化（目录 + 7 个 page-kicker）
    assert s.count('项目承接、运行保障与持续改进方案') == 8
    s = s.replace('项目承接、运行保障与持续改进方案', '项目运行保障与持续改进方案')
    # 目录标题简化
    assert s.count('目录 · 五章结构与年度实施主线') == 2
    s = s.replace('目录 · 五章结构与年度实施主线', '目录')
    # 目录第三章 index 去掉页签说明
    assert s.count('第三章\u3000P17 – P23 · 三级标题在页内页签切换') == 1
    s = s.replace('第三章\u3000P17 – P23 · 三级标题在页内页签切换', '第三章\u3000P17 – P23')

    # 3.7 页对 2.7 的引用改为子页编号
    assert '见「2.7 承接优势 · AI 辅助开发」' in s
    s = s.replace('见「2.7 承接优势 · AI 辅助开发」', '见「2.7.4 AI 辅助开发」', 1)

    # 3.6 标题与 lead 用词
    assert '3.6 报表模块统一方案（ABI 承接帆软存量）' in s
    s = s.replace('3.6 报表模块统一方案（ABI 承接帆软存量）', '3.6 报表模块统一方案', 1)
    assert '本期以 <strong>ABI 报表工具</strong>承接存量迁移' in s
    s = s.replace('本期以 <strong>ABI 报表工具</strong>承接存量迁移', '本期以 <strong>亿信华辰ABI 报表工具</strong>承接存量迁移', 1)

    # 4.3 季度计划 Q3 文案
    assert '<span class="qm">Q3 · 7–9 月</span>以实际运行检验接管效果' in s
    s = s.replace('<span class="qm">Q3 · 7–9 月</span>以实际运行检验接管效果', '<span class="qm">Q3 · 7–9月</span>实际运行检验效果', 1)
    assert '<li>7 月 统一受理，<strong>首个独立版本</strong>上线，一项 AI 辅助试点</li>' in s
    s = s.replace('<li>7 月 统一受理，<strong>首个独立版本</strong>上线，一项 AI 辅助试点</li>', '<li>7 月 依据交接结论统一受理开发与运维事项，完成一项 AI 辅助试点</li>', 1)

    # 结束语：删除第一段（「交接是否顺利完成…」）
    i = s.find('交接是否顺利完成，最终体现在每天的业务办理中：')
    assert i > 0
    j = s.find('<br><br>', i)
    assert j > 0
    s = s[:i] + s[j + len('<br><br>\n'):]
    return s


def drop_slide15_t3(s: str) -> str:
    """删除第 16 页（slide15）的「产品侧能力与本项目应用」页签及其内容。"""
    a = s.find('id="slide15"')
    b = s.find('id="slide16"')
    assert 0 < a < b, 'slide15 定位失败'
    blk = s[a:b]

    tab = '<div class="sheet-tab" data-sheet="t3">产品侧能力与本项目应用</div>\n'
    assert blk.count(tab) == 1, 't3 页签未找到'
    blk = blk.replace(tab, '', 1)

    i = blk.find('<div class="sheet" data-sheet="t3">')
    assert i > 0, 't3 sheet 未找到'
    depth, pos = 0, i
    while True:
        m = re.search(r'<div\b|</div>', blk[pos:])
        assert m
        pos += m.end()
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            break
    assert blk[pos] == '\n'
    blk = blk[:i] + blk[pos + 1:]
    return s[:a] + blk + s[b:]


def _div_end(s: str, i: int) -> int:
    """返回从 i 处的 <div 开始匹配到的 </div> 之后的位置。"""
    depth, pos = 0, i
    while True:
        m = re.search(r'<div\b|</div>', s[pos:])
        assert m, 'div 未闭合'
        pos += m.end()
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return pos


def merge_slide15_sheets(s: str) -> str:
    """第 16 页：删页签条与「研发实践与成效」两张卡，把「EsXCode 研发方法」内容并入同页。"""
    a = s.find('id="slide15"')
    b = s.find('id="slide16"')
    assert 0 < a < b, 'slide15 定位失败'
    blk = s[a:b]

    # 1) 删除页签条
    m = re.search(r'<div class="sheet-tabs" data-pane="p274">\n(?:<div class="sheet-tab[^\n]*\n)+</div>\n', blk)
    assert m, 'sheet-tabs 未找到'
    blk = blk[:m.start()] + blk[m.end():]

    # 2) 删除 t1 的 grid-2（两张卡）
    g = blk.find('<div class="grid-2" style="flex:1;min-height:0">')
    assert g > 0, 'grid-2 未找到'
    ge = _div_end(blk, g)
    blk = blk[:g] + blk[ge:].lstrip('\n')

    # 3) 把 t2 sheet 的内容并入 t1 sheet，再删掉 t2 外壳
    i2 = blk.find('<div class="sheet" data-sheet="t2">')
    assert i2 > 0, 't2 sheet 未找到'
    e2 = _div_end(blk, i2)
    inner = blk[i2 + len('<div class="sheet" data-sheet="t2">'): e2 - len('</div>')].strip('\n')
    i1 = blk.find('<div class="sheet active" data-sheet="t1">')
    assert i1 > 0, 't1 sheet 未找到'
    e1 = _div_end(blk, i1)
    blk = blk[:e1 - 6] + '\n' + inner + '\n' + blk[e1 - 6:]
    i2 = blk.find('<div class="sheet" data-sheet="t2">')
    e2 = _div_end(blk, i2)
    blk = blk[:i2] + blk[e2:].lstrip('\n')
    return s[:a] + blk + s[b:]


def merge_slide13_15(s: str) -> str:
    """2.7 我方承接优势：14/15/16 三页合并为第 14 页的 4 个页签。"""
    a = s.find('<!-- P14 2.7 承接优势 · 业务熟悉与研发后援 -->')
    b = s.find('<!-- P15 2.7 承接优势 · 交付经验 -->')
    c = s.find('<!-- P16 2.7 承接优势 · AI 辅助开发 -->')
    d = s.find('<!-- P16 3.1 过渡期业务连续性与交接保障方案 -->')
    assert 0 < a < b < c < d, '2.7 三页定位失败'
    s13, s14, s15 = s[a:b], s[b:c], s[c:d]

    # slide13：lead、两张卡、fig-band
    i = s13.find('<div class="lead"')
    lead13 = s13[i:_div_end(s13, i)]
    g = s13.find('<div class="grid-2"')
    ge = _div_end(s13, g)
    grid = s13[g:ge]
    c1 = grid.find('<div class="glass-card card">')
    c1e = _div_end(grid, c1)
    card1 = grid[c1:c1e]
    card1 = card1.replace('<div class="card-h"><span class="num">2.7.1</span>', '<div class="card-h">', 1)
    c2 = grid.find('<div class="glass-card card">', c1e)
    c2e = _div_end(grid, c2)
    card2 = grid[c2:c2e]
    card2 = card2.replace('<div class="card-h"><span class="num">2.7.2</span>', '<div class="card-h">', 1)
    f13 = s13.find('<div class="fig-band">')
    fig13 = s13[f13:_div_end(s13, f13)]

    # slide14：lead、grid-2
    i = s14.find('<div class="lead"')
    lead14 = s14[i:_div_end(s14, i)]
    g14 = s14.find('<div class="grid-2"')
    grid14 = s14[g14:_div_end(s14, g14)]

    # slide15：t1 sheet 的内容
    t1 = s15.find('<div class="sheet active" data-sheet="t1">')
    t1e = _div_end(s15, t1)
    inner15 = s15[t1 + len('<div class="sheet active" data-sheet="t1">'):t1e - 6].strip('\n')

    tabs = ('<div class="sheet-tabs" data-pane="p27">\n'
            '<div class="sheet-tab active" data-sheet="t1">2.7.1 业务熟悉</div>\n'
            '<div class="sheet-tab" data-sheet="t2">2.7.2 研发后援</div>\n'
            '<div class="sheet-tab" data-sheet="t3">2.7.3 交付经验</div>\n'
            '<div class="sheet-tab" data-sheet="t4">2.7.4 AI 辅助开发</div>\n'
            '</div>')

    new13 = (
        '<!-- P14 2.7 我方承接优势 -->\n'
        '<div class="slide slide-content" id="slide13">\n'
        '<div class="slide-wrapper"><div class="slide-inner">\n'
        '<div class="content-wrapper" style="gap:8px">\n'
        '<div class="page-kicker"><span class="kk-line"></span>第二章 · 承接服务内容</div>\n'
        '<div class="content-title">2.7 我方承接优势</div>\n'
        + lead13 + '\n' + tabs + '\n'
        '<div class="sheet active" data-sheet="t1">\n' + card1 + '\n</div>\n'
        '<div class="sheet" data-sheet="t2">\n' + card2 + '\n' + fig13 + '\n</div>\n'
        '<div class="sheet" data-sheet="t3">\n' + lead14 + '\n' + grid14 + '\n</div>\n'
        '<div class="sheet" data-sheet="t4">\n' + inner15 + '\n</div>\n'
        '</div>\n'
        '</div></div>\n'
        '</div>\n'
    )

    s = s[:a] + new13 + s[d:]

    # 索引前移 2：slide16..27 → slide14..25
    for n in range(27, 15, -1):
        s = s.replace(f'slide{n}', f'@@SL{n-2}@@')
    for n in range(27, 15, -1):
        s = s.replace(f'@@SL{n-2}@@', f'slide{n-2}')
    for n in range(27, 15, -1):
        s = s.replace(f'goSlide({n})', f'@@GS{n-2}@@')
    for n in range(27, 15, -1):
        s = s.replace(f'@@GS{n-2}@@', f'goSlide({n-2})')

    # navTitles：三条 2.7 → 一条
    old = ('"2.7 承接优势 · 业务熟悉与研发后援","2.7 承接优势 · 交付经验",'
           '"2.7 承接优势 · AI 辅助开发",')
    assert old in s, 'navTitles 2.7 不匹配'
    s = s.replace(old, '"2.7 我方承接优势",', 1)

    # navGroups
    old_g = ('["第二章 · 承接服务内容",7,15],\n'
             '["第三章 · 承接、运行保障与持续改进",16,22],\n'
             '["第四章 · 实施计划与资源保障",23,26],\n'
             '["第五章 · 结束语",27,27]];')
    new_g = ('["第二章 · 承接服务内容",7,13],\n'
             '["第三章 · 承接、运行保障与持续改进",14,20],\n'
             '["第四章 · 实施计划与资源保障",21,24],\n'
             '["第五章 · 结束语",25,25]];')
    assert old_g in s, 'navGroups 不匹配'
    s = s.replace(old_g, new_g, 1)

    assert 'var total=28, cur=0;' in s
    s = s.replace('var total=28, cur=0;', 'var total=26, cur=0;', 1)
    assert 'id="navTotal">28<' in s
    s = s.replace('id="navTotal">28<', 'id="navTotal">26<', 1)
    assert '<span id="ftrCurr">1</span> / 28<' in s
    s = s.replace('<span id="ftrCurr">1</span> / 28<', '<span id="ftrCurr">1</span> / 26<', 1)

    # 目录页码：第二章 P8–P14，第三章 P15–P21，第四章 P22–P25
    for oldp, newp in [('P8 – P16', 'P8 – P14'), ('P17 – P23', 'P15 – P21'), ('P24 – P27', 'P22 – P25')]:
        assert oldp in s, oldp
        s = s.replace(oldp, newp, 1)

    return s


def restyle_toc(s: str) -> str:
    """把 slide1（目录页）的 4×toc-part 卡片 + yearline 改写成 v2 的卡片列表 + 时间卡。"""
    i = s.find('<!-- P1 目录与年度主线 -->')
    j = s.find('<!-- P2 ')
    assert 0 <= i < j, 'slide1 定位失败'
    blk = s[i:j]
    m = re.search(r'<div class="toc-header"><h2>(.*?)</h2>', blk)
    assert m, 'toc 标题未找到'
    title = m.group(1)

    out = []
    parts = blk.split('<div class="toc-part">')[1:]
    assert len(parts) == 4, f'toc-part 数 {len(parts)}'
    for p in parts:
        h = re.search(
            r'<span class="toc-badge">(.*?)</span><div class="toc-part-title">(.*?)</div>'
            r'<div class="toc-part-sub">(.*?)</div>', p)
        assert h, 'toc-part 头部解析失败'
        badge, ptitle, sub = h.groups()
        cards = re.findall(
            r'<div class="toc-card" onclick="goSlide\((\d+)\)"><div class="toc-card-num">(.*?)</div>'
            r'<div class="toc-card-title">(.*?)</div><div class="toc-card-desc">(.*?)</div></div>', p)
        assert cards, f'{badge} 无 toc-card'
        items = '\n'.join(
            f'<li onclick="goSlide({n})"><i>{num}</i>{ct}<span>{cd}</span></li>' for n, num, ct, cd in cards)
        out.append(
            '<div class="v2toc-card">\n'
            f'<div class="v2toc-index">{badge}\u3000{sub}</div>\n'
            f'<h3>{ptitle}</h3>\n'
            f'<ul class="v2toc-ul">\n{items}\n</ul>\n'
            '</div>')

    yls = re.findall(r'<div class="yt">(.*?)</div><div class="yd">(.*?)</div>', blk)
    assert len(yls) == 4, f'yearline 项 {len(yls)}'
    times = []
    for yt, yd in yls:
        tt, _, name = yt.partition(' · ')
        times.append(f'<div class="v2toc-time"><b>{tt}</b><strong>{name}</strong><p>{yd}</p></div>')

    new = (
        '<!-- P1 目录与年度主线 -->\n'
        '<div class="slide slide-toc" id="slide1">\n'
        '<div class="slide-wrapper"><div class="slide-inner">\n'
        '<div class="v2toc">\n'
        f'<div class="v2toc-head"><div class="v2toc-kicker">NAVIGATION</div>'
        f'<h1 class="v2toc-title">{title}</h1></div>\n'
        '<div class="v2toc-grid">\n' + '\n'.join(out) + '\n</div>\n'
        '<div class="v2toc-timeline">\n' + '\n'.join(times) + '\n</div>\n'
        '</div>\n'
        '</div></div>\n'
        '</div>\n'
    )
    return s[:i] + new + s[j:]

FIT_JS = """
/* ===== 720p 适配：1920×1080 设计画布等比缩放到当前视口 ===== */
function fitStage(){
  var vw=window.innerWidth, vh=window.innerHeight;
  var s=Math.min(vw/1920, vh/1080);
  var f=document.getElementById('fit-wrap');
  /* 视口不是 16:9 时，把画布沿多出的方向延伸铺满，避免上下/左右留白条 */
  f.style.width=(vw/s)+'px';
  f.style.height=(vh/s)+'px';
  f.style.transform='scale('+s+')';
}
fitStage();
window.addEventListener('resize',fitStage);
"""


def convert(s: str) -> str:
    assert OLD_MQ in s, 'max-width:1280 断点未找到（v6 可能已改）'
    s = s.replace(OLD_MQ, '')

    for a, b in [
        ('font-size:clamp(30px,3.1vw,46px)', 'font-size:46px'),
        ('font-size:clamp(30px,3.2vw,44px)', 'font-size:44px'),
        ('font-size:clamp(24px,2.2vw,31px)', 'font-size:31px'),
        ('font-size:clamp(26px,2.4vw,32px)', 'font-size:32px'),
        ('max-height:calc(100vh - 60px)', 'max-height:calc(1080px - 60px)'),
    ]:
        assert a in s, a
        s = s.replace(a, b)

    anchor = '</style>\n</head>'
    assert anchor in s
    s = s.replace(anchor, FIT_CSS + ZOOM_CSS + CHROME_CSS + TOC_V2_CSS + COVER3D_CSS + anchor, 1)

    assert '<body>\n<div id="bg-canvas">' in s
    s = s.replace('<body>\n<div id="bg-canvas">', '<body>\n<div id="fit-wrap">\n<div id="bg-canvas">', 1)

    js_anchor = "window.addEventListener('load',function(){resizeCharts();mountCharts()});\n</script>"
    assert js_anchor in s
    s = s.replace(js_anchor, js_anchor.replace('\n</script>', FIT_JS + COVER3D_JS + '</script>'), 1)

    # 封面：v2 第 1 页的粒子画布（three.js）
    cover_anchor = '<div class="cover-content glass-card">'
    assert s.count(cover_anchor) == 1
    s = s.replace(cover_anchor, '<canvas id="cover3d" class="cover-3d"></canvas>\n' + cover_anchor, 1)
    ech_anchor = '<script src="../assets/vendor/echarts.min.js"></script>'
    assert s.count(ech_anchor) == 1
    s = s.replace(ech_anchor, ech_anchor + '\n<script src="../assets/vendor/three.min.js"></script>', 1)

    # 第二页：目录改为 v2 风格
    s = restyle_toc(s)

    # 4.3–4.6 季度计划合并为一页
    s = merge_quarter_pages(s)

    # 用户手改同步
    s = apply_edits(s)

    # 第 16 页删除「产品侧能力与本项目应用」页签
    s = drop_slide15_t3(s)

    # 第 16 页：去页签，EsXCode 研发方法内容并入同一页
    s = merge_slide15_sheets(s)

    # 2.7 我方承接优势：14/15/16 三页并为 4 个页签
    s = merge_slide13_15(s)

    # 结束页：3D 粒子背景 + 文字 3D（同封面）
    assert s.count('</style>\n</head>') == 1
    s = s.replace('</style>\n</head>', END3D_CSS + '</style>\n</head>', 1)
    end_anchor = '<div class="end-content glass-card">'
    assert s.count(end_anchor) == 1
    s = s.replace(end_anchor, '<canvas id="end3d" class="cover-3d"></canvas>\n' + end_anchor, 1)
    i = s.rfind('\n</script>')
    assert i > 0
    s = s[:i] + END3D_JS + s[i:]

    assert s.count('</body>') == 1
    s = s.replace('</body>', '</div><!-- /fit-wrap -->\n</body>', 1)
    return s


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else SRC
    dst = sys.argv[2] if len(sys.argv) > 2 else DST
    html = open(src, encoding='utf-8').read()
    out = convert(html)
    open(dst, 'w', encoding='utf-8').write(out)
    print(f'{dst} written: {len(out)} chars')
