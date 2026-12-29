#!/usr/bin/env python3
"""
由 huaxia-finance-lease-2027-v6.html 生成 720p 版 huaxia-core-system.html。

变换（全部基于 1920×1080 设计画布）：
  1) 删除 max-width:1280px 断点（否则 720p 窗口会按窄屏断点把网格降为单列）
  2) vw 字号 clamp() 固定为 1920 下的取值；100vh 改为 1080px
  3) 增加 #fit-wrap 容器：1920×1080 固定画布，JS fitStage() 等比缩放到窗口
"""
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
    'slide4': 1.15,
    'slide5': 1.78,
    'slide6': 1.7,
    'slide7': 1.55,
    'slide8': 1.45,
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
    'slide19': 1.25,
    'slide20': 1.85,
    'slide21': 1.66,
    'slide22': 1.45,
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

# 顶栏 / 页脚：高度与其中字号同步 ×1.15（用户 2026-12-29 要求）
CHROME_CSS = (
    '/* 顶栏 / 页脚 放大 15% */\n'
    '.topbar{height:55px;background-size:auto 55px}\n'
    '#prog{top:55px}\n'
    '.ftr{height:35px}\n'
    '.topbar-right{font-size:14.4px}\n'
    '.topbar-title{font-size:17.8px}\n'
    '.nav-idx b{font-size:17.3px}\n'
    '.nav-idx .sep{font-size:15px}\n'
    '.nav-idx .arrow{font-size:10.4px}\n'
    '.nav-idx #navTotal{font-size:12.7px!important}\n'
    '.nd-grp{font-size:14.4px}\n'
    '.nd-item-num{font-size:15.5px}\n'
    '.nd-item-label{font-size:17.3px}\n'
    '.ftr-l{font-size:13.2px}\n'
    '.ftr-r button{font-size:23px}\n'
    '.ftr-page{font-size:15px}\n'
    # 顶栏/页脚变高后，目录页（居中溢出）需收紧间距回到安全区内
    '.slide-toc .toc-header{margin-bottom:8px}\n'
    '.slide-toc .toc-parts{gap:6px}\n'
    '.slide-toc .toc-part{padding:8px 16px 8px}\n'
    '.slide-toc .yearline{margin-top:6px}\n'
)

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
    s = s.replace(anchor, FIT_CSS + ZOOM_CSS + CHROME_CSS + anchor, 1)

    assert '<body>\n<div id="bg-canvas">' in s
    s = s.replace('<body>\n<div id="bg-canvas">', '<body>\n<div id="fit-wrap">\n<div id="bg-canvas">', 1)

    js_anchor = "window.addEventListener('load',function(){resizeCharts();mountCharts()});\n</script>"
    assert js_anchor in s
    s = s.replace(js_anchor, js_anchor.replace('\n</script>', FIT_JS + '</script>'), 1)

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
