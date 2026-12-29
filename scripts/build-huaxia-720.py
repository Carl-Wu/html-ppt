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
    'slide13': 1.6,
    'slide14': 1.78,
    'slide15': 1.5,
    'slide16': 1.25,
    'slide17': 1.2,
    'slide18': 1.3,
    'slide19': 1.24,
    'slide20': 1.85,
    'slide21': 1.66,
    'slide22': 1.43,
    'slide23': 1.45,
    'slide24': 1.85,
    'slide25': 1.55,
    'slide26': 1.85,
    'slide27': 1.78,
    'slide28': 1.78,
    'slide29': 1.1,
}
TABZOOM = {
    'slide15': {'t1': 1.4, 't2': 1.3},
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
    + '#slide29 .tbl-sm{font-size:16.5px;line-height:1.4}\n'
    + '#slide29 .tbl-sm th,#slide29 .tbl-sm td{padding:5px 8px}\n'
    + '#slide29 .tbl-sm .st{font-size:13px}\n'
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
    # 封面文字 / 图片 3D：透视 + 分层景深 + 鼠标视差（2026-12-29，2026-12-30 加强）
    '#slide0 .slide-inner{perspective:1100px;perspective-origin:50% 42%}\n'
    '#slide0 .cover-content{transform-style:preserve-3d;will-change:transform}\n'
    '#slide0 .cover-tagline{transform:translateZ(110px)}\n'
    '#slide0 .cover-kicker{transform:translateZ(110px)}\n'
    '#slide0 .cover-title{transform:translateZ(180px);'
    'text-shadow:1px 1px 0 rgba(0,72,150,.20),2px 2px 0 rgba(0,72,150,.18),3px 3px 0 rgba(0,72,150,.16),'
    '4px 4px 0 rgba(0,72,150,.14),5px 5px 0 rgba(0,72,150,.12),6px 6px 0 rgba(0,72,150,.11),'
    '7px 7px 0 rgba(0,72,150,.10),8px 8px 0 rgba(0,72,150,.09),9px 9px 0 rgba(0,72,150,.08),'
    '10px 10px 0 rgba(0,72,150,.07),14px 14px 0 rgba(0,72,150,.05),0 20px 34px rgba(0,102,255,.22)}\n'
    '#slide0 .cover-divider{transform:translateZ(110px)}\n'
    '#slide0 .cover-subtitle{transform:translateZ(110px)}\n'
    '#slide0 .cover-meta{transform:translateZ(110px)}\n'
    '#slide0 .cover-bottom{transform:translateZ(110px)}\n'
    '#slide0 .cover-tagline img{filter:drop-shadow(0 8px 16px rgba(0,102,255,.22))}\n'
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
    if(!host.matches(':hover')){ ax=Math.sin(t*.00045)*.55; ay=Math.cos(t*.0003)*.32; }
    cx+=(ax-cx)*.09; cy+=(ay-cy)*.09;
    card.style.transform='rotateY('+(cx*10).toFixed(2)+'deg) rotateX('+(-cy*6).toFixed(2)+'deg)';
  }
  requestAnimationFrame(loop);
})();
"""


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
