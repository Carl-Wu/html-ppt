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

FIT_JS = """
/* ===== 720p 适配：1920×1080 设计画布等比缩放到当前视口 ===== */
function fitStage(){
  var vw=window.innerWidth, vh=window.innerHeight;
  var s=Math.min(vw/1920, vh/1080);
  var x=(vw-1920*s)/2, y=(vh-1080*s)/2;
  var f=document.getElementById('fit-wrap');
  f.style.transform='translate('+x+'px,'+y+'px) scale('+s+')';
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
    s = s.replace(anchor, FIT_CSS + anchor, 1)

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
