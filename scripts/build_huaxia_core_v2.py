#!/usr/bin/env python3
"""Build the standalone Huaxia Financial Leasing V2 HTML presentation.

The source DOCX is represented as a local JSON evidence file. Every visible
slide is generated as static HTML so the deck remains easy to audit and export.
"""
from pathlib import Path
import json, html, re

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'scripts/data/huaxia-v6-blocks.json'
CSS=(ROOT/'scripts/huaxia-v2/style.css').read_text()
JS=(ROOT/'scripts/huaxia-v2/app.js').read_text()
BLOCKS=json.loads(DATA.read_text())

def esc(s): return html.escape(str(s),quote=True)
def is_heading(t):
    return bool(re.match(r'^第[一二三四五]章',t) or re.match(r'^\d+\.\d+',t))
def section(title):
    for i,b in enumerate(BLOCKS):
        if b['type']=='p' and b.get('text','').strip()==title:
            out=[]
            for x in BLOCKS[i+1:]:
                if x['type']=='p' and ('text' not in x or is_heading(x.get('text',''))): break
                out.append(x)
            return out
    raise KeyError(title)
def texts(title,start=0,end=None):
    vals=[b['text'] for b in section(title) if b['type']=='p' and not re.match(r'^图(\d|\s)',b['text'])]
    vals=vals[1:] if vals and vals[0]==title else vals
    return vals[start:end]
def tables(title): return [b['rows'] for b in section(title) if b['type']=='table']
def table_html(rows,cls=''):
    if not rows:return ''
    h='<tr>'+''.join(f'<th>{esc(c)}</th>' for c in rows[0])+'</tr>'
    body=''.join('<tr>'+''.join(f'<td>{esc(c)}</td>' for c in r)+'</tr>' for r in rows[1:])
    return f'<table class="data-table {cls}"><thead>{h}</thead><tbody>{body}</tbody></table>'
def text_html(vals,cls='source-text'):
    parts=[]
    for t in vals:
        t=re.sub(r'^▪\s*','',t)
        parts.append(f'<p>{esc(t)}</p>')
    return f'<div class="{cls}">'+''.join(parts)+'</div>'
def bullets(vals): return '<ul class="source-list">'+''.join(f'<li>{esc(re.sub(r"^▪\s*","",x))}</li>' for x in vals)+'</ul>'
def body_block(vals,title='原文要点',extra=''):
    return f'<article class="card"><div class="index">{esc(title)}</div>{text_html(vals)}{extra}</article>'
def slide(title,lead,body,kicker='',chapter='',cls='slide-content'):
    return f'''<section class="slide {cls}" data-title="{esc(title)}" data-chapter="{esc(chapter)}"><div class="slide-wrapper"><div class="slide-inner">
<div class="slide-head"><div class="slide-kicker">{esc(kicker)}</div><h1 class="slide-title">{title}</h1>{f'<p class="slide-lead">{lead}</p>' if lead else ''}</div><div class="slide-body">{body}</div></div></div></section>'''
def chapter(no,title,desc,kicker):
    return f'''<section class="slide slide-chapter" data-title="第{no}章 · {esc(title)}" data-chapter="第{no}章 · {esc(title)}"><div class="chapter-wrap"><div class="chapter-orbit"></div><div class="chapter-no">0{no}</div><div class="chapter-copy"><div class="chapter-kicker">CHAPTER 0{no} · {esc(kicker)}</div><h1 class="chapter-title">{esc(title)}</h1><p class="chapter-desc">{esc(desc)}</p><div class="chapter-line"></div></div></div></section>'''
def flow(items):
    return '<div class="flow">'+''.join(f'<div class="flow-item"><span class="step-no">{i+1}</span><b>{a}</b><p>{b}</p></div>' for i,(a,b) in enumerate(items))+'</div>'
def metric(v,label,small='',cls=''):
    return f'<div class="metric {cls}"><strong>{v}</strong><span>{label}</span>{f'<small>{small}</small>' if small else ''}</div>'
def timeline(items):
    return '<div class="timeline">'+''.join(f'<div class="time-card"><b>{a}</b><strong>{b}</strong><p>{c}</p></div>' for a,b,c in items)+'</div>'
def sim(title,main,nav=('运行看板','合同管理','收款核销','租后资产','报表中心','系统任务'),side='核心业务平台'):
    return f'''<div class="sim-shell"><aside class="sim-side"><div class="sim-brand"><i>租</i><span>{side}</span></div><div class="sim-nav">{''.join(f'<span class="{"on" if i==0 else ""}">{x}</span>' for i,x in enumerate(nav))}</div></aside><div class="sim-main"><div class="sim-top"><b>{title}</b><span>数据时间 2026-12-26 10:30　·　脱敏演示</span></div><div class="sim-canvas">{main}</div></div></div>'''

SLIDES=[]

def add_cover():
    SLIDES.append(f'''<section class="slide slide-cover active" data-title="封面" data-chapter="汇报框架"><div class="slide-wrapper"><div class="slide-inner"><div class="cover-wrap"><canvas id="cover3d" class="cover-3d"></canvas><div class="cover-grid"></div><div class="cover-content"><span class="cover-kicker">2027 年度 · 客户汇报版</span><h1 class="cover-title">融资租赁核心业务系统<br><span>开发与运维承接方案</span></h1><div class="cover-sub">华夏金融租赁有限公司</div><div class="cover-pills"><div class="cover-pill">业务连续 · 平稳交接</div><div class="cover-pill">统一服务 · 主备协同</div><div class="cover-pill">质量可验 · 改进可衡量</div><div class="cover-pill">V6.0 · 2026.12.26</div></div><div class="cover-note">以现有项目经验为基础，以独立维护能力为标尺，把正在运行的系统与正在办理的事项一并接稳、接好。</div></div></div></div></div></section>''')
    toc=[('01','项目背景与承接目标','承接缘起、系统现状、主要问题与实施原则'),('02','乙方服务内容与责任范围','六类服务完整界定工作内容与成果'),('03','项目承接、运行保障与持续改进方案','交接、运维、质量、架构、信创、报表与AI'),('04','项目实施计划与资源保障','年度计划、人员分工、季度安排与需求规划'),('05','结束语','以日常业务结果检验服务能力')]
    body='<div class="grid-5" style="height:100%;align-content:center">'+''.join(f'<article class="card click" data-tip="{esc(d)}"><div class="index">{n}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for n,t,d in toc)+'</div>'
    SLIDES.append(slide('汇报导航','<em>五个章节</em>对应源方案五章结构，按客户决策视角完整呈现','<div class="interactive" style="height:100%">'+body+'<div class="tool-tip"></div></div>','NAVIGATION','汇报框架'))

def add_chapter1():
    SLIDES.append(chapter(1,'项目背景与承接目标','项目制组织融资租赁核心业务系统后续开发与运维，在保持现有业务连续的基础上完成平稳接续。','BACKGROUND'))
    # 04
    vals=texts('1.1 项目背景与本次承接缘起')
    body='<div class="cols"><div class="card"><div class="index">承接安排</div>'+text_html(vals[:2])+'<div class="callout" style="margin-top:14px">2027年3月配合准备立项材料，2027年6月完成约定范围内开发与运维交接。</div></div><div class="card soft"><div class="index">一项需求的全生命周期</div>'+text_html(vals[2:])+'<div class="chip-row" style="margin-top:15px"><span class="chip">历史合同</span><span class="chip">调息与变更</span><span class="chip">收款核销</span><span class="chip amber">报表取数</span></div></div></div>'
    SLIDES.append(slide('项目背景与本次承接缘起','一份租赁合同的维护周期跨越多次软件升级，维护依据必须能够解释历史合同的处理条件',body,'01 · 承接缘起','第1章 · 项目背景与承接目标'))
    # 05
    metrics='<div class="metric-grid">'+metric('400+','项目经理、客户主办、财务及管理岗位用户')+metric('350+','年均有效合同','月均不足30笔','green')+metric('110+','存量调度任务','时间集中、部分时段重叠','amber')+metric('5,000+','Java文件','代码约200万行，部分方法超5,000行','red')+'</div>'
    body=metrics+'<div class="cols" style="margin-top:16px;height:315px"><div class="chart-box"><div id="chartOps" class="chart"></div></div><div class="card"><div class="index">数据库样本 · 2026年11月1日</div><div class="grid-3"><div class="metric"><strong>30,103</strong><span>MB 业务库样本容量</span></div><div class="metric"><strong>1,190</strong><span>张表</span></div><div class="metric"><strong>148</strong><span>张表字段数超过100</span></div></div><p style="margin-top:13px">31张表超过100 MB。样本用于选择重点核查对象，生产读写频率、等待时间及存储增长按实际环境持续观察。</p></div></div>'
    SLIDES.append(slide('系统运行与服务现状','业务规模与后台负荷呈现不同特征，长期合同、日间操作与集中批处理叠加运行',body,'01 · 运行现状','第1章 · 项目背景与承接目标'))
    # 06 modules
    mods=[('客户准入与项目审批','客户档案、征信、项目立项、尽调、反洗钱、审批流'),('合同管理与资金收付','合同签订、租金测算、调息、变更、放款、收款、核销'),('租后管理与资产风险','租后检查、预警、逾期、不良、登记、抵质押与处置'),('财务核算与报表管理','计息、计提、摊销、凭证、发票、税务、经营与客户报表'),('系统支撑与业务衔接','参数权限、模板、导入导出、服务注册、流程与外围接口')]
    body='<div class="cols" style="grid-template-columns:1.25fr .75fr"><div class="layer-stack">'+''.join(f'<div class="layer {"core" if i==2 else ""}" data-tip="{esc(t)}"><div class="layer-title"><span>{i+1}. {esc(a)}</span><span>⌄</span></div><div class="layer-tags">'+''.join(f'<span class="tag-box">{esc(x.strip())}</span>' for x in t.split('、'))+'</div></div>' for i,(a,t) in enumerate(mods))+'</div><article class="card amber"><div class="index">13个主要模块 · 交接边界</div><p>功能结构按使用场景组织，便于各岗位核对日常功能。交接范围还包括后台作业、流程定义、共用计算程序和外部接口。</p><div class="callout" style="margin-top:18px">页面入口、审批流程和夜间任务可能调用同一规则，也可能走不同执行路径。</div><div class="chip-row" style="margin-top:18px"><span class="chip">客户与征信</span><span class="chip">合同与租金</span><span class="chip">收款与核算</span><span class="chip green">租后与资产</span><span class="chip amber">财务与报表</span><span class="chip violet">技术与外围</span></div></article></div>'
    SLIDES.append(slide('现有核心系统主要功能结构','客户准入、合同与资金、租后资产、财务核算、系统支撑覆盖租赁业务全生命周期',body,'01 · 功能全景','第1章 · 项目背景与承接目标'))
    # 07 landscape diagram
    nodes=[('客户与风险核验','客商、征信、反洗钱<br>客户同步与合规查询',10,12),('登记与在线签署','中登网、交科所<br>上上签、OCR核验',71,12),('收款与对账','财务系统<br>到账数据与核销配合',10,59),('报送与资产协作','报送、新资产、网约车<br>数据抽取与业务反馈',71,59),('公共通道与文件服务','华夏网关、NAS文件存取',29,86)]
    body='<div class="blueprint" id="landscape" style="height:calc(100% - 72px)"><div class="bp-node core" style="left:39%;top:34%;width:22%;padding:20px" data-node="core" data-tip="核心应用与接口程序：业务流程、计算规则、报表与接口适配">融资租赁核心系统<br><small style="font-weight:400">应用与接口程序</small></div>'+''.join(f'<div class="bp-node diagram-node" data-node="n{i}" style="left:{x}%;top:{y}%;width:19%" data-tip="{esc(t.replace('<br>','，'))}">{a}<br><small style="font-weight:400">{t}</small></div>' for i,(a,t,x,y) in enumerate(nodes))+'<div class="bp-line" style="left:31%;top:19%;width:9%;transform:rotate(-8deg)"></div><div class="bp-line" style="left:39%;top:46%;width:10%;transform:rotate(12deg)"></div><div class="bp-line" style="left:60%;top:19%;width:11%;transform:rotate(10deg)"></div><div class="bp-line" style="left:60%;top:46%;width:11%;transform:rotate(-12deg)"></div></div><div class="callout-row" style="margin-top:14px"><b>协作边界</b><div class="sep"></div><span>服务可能经华夏网关访问，按用途归类</span><div class="sep"></div><span>现有新资产对接涉及合同、租赁物与抵质押物</span><div class="sep"></div><span>迁移前帆软报表继续按现有方式维护</span></div>'
    SLIDES.append(slide('现有核心系统上下游协作关系','统一入口之外，核心系统需要与客户、登记、签署、资金、报送、资产及文件平台持续协作',body,'01 · 系统边界','第1章 · 项目背景与承接目标'))
    # 08
    vals=texts('1.3 主要问题及其对承接的影响',0,3)
    body='<div class="cols"><div class="card"><div class="index">规则可追溯性不足</div>'+text_html(vals)+'</div><div class="card amber"><div class="index">规则案例 · 首期计租天数</div><h3>程序中存在计算分支</h3><p>现有资料缺少“适用产品”与“生效日期”，后续人员难以判断：</p><div class="grid-2" style="margin-top:14px"><div class="proof" style="min-height:120px;padding:15px"><b>历史合同特殊约定</b><p>仅适用于特定合同版本与例外场景</p></div><div class="proof" style="min-height:120px;padding:15px"><b>同类业务统一规则</b><p>适用于现行产品与有效期间</p></div></div><div class="callout" style="margin-top:14px">关键人员退出前需要核实适用条件、例外原因和可复现的合同样本。</div></div></div>'
    SLIDES.append(slide('主要问题一：部分规则缺少可直接复用的维护依据','2023年6月以前原始需求缺失，数据库设计资料未完整反映后续新增表和字段调整，项目知识主要依赖个人经验',body,'01 · 主要问题','第1章 · 项目背景与承接目标'))
    # 09
    vals=texts('1.3 主要问题及其对承接的影响',3,6)
    body='<div class="cols"><div class="card"><div class="index">局部改动的真实影响</div>'+text_html(vals)+'</div><div class="card soft"><div class="index">代付人子合同核销示例</div><div class="flow" style="flex-direction:column;gap:10px"><div class="flow-item" style="min-height:72px"><b>自动核销</b><p>可以查到子合同</p></div><div class="flow-item" style="min-height:72px"><b>手动匹配</b><p>候选合同范围可能不同</p></div><div class="flow-item" style="min-height:72px"><b>手工核销</b><p>可能使用另一条处理路径</p></div></div><div class="callout" style="margin-top:12px">只验证提出需求的页面，容易遗漏其他岗位的实际办理路径。</div></div></div>'
    SLIDES.append(slide('主要问题二：局部改动的影响不易从需求表面判断','核销涉及多入口和公共处理逻辑，测试自动化和可反复执行的回归资产尚不充分',body,'01 · 主要问题','第1章 · 项目背景与承接目标'))
    # 10
    vals=texts('1.3 主要问题及其对承接的影响',6,9)
    body='<div class="cols"><div class="card"><div class="index">运行异常与人工处理相互牵连</div>'+text_html(vals)+'</div><div class="chart-box"><div id="chartIncident" class="chart"></div></div></div><div class="callout-row" style="margin-top:14px"><b>优先级区分</b><div class="sep"></div><span>交接前排除：资金结果无法查明、重要任务无人接续、实际版本无维护路径</span><div class="sep"></div><span>持续改进：重复查询、批次耗时、代码整理</span></div>'
    SLIDES.append(slide('主要问题三：运行异常与后续人工处理相互牵连','一次上游任务中断可能引出多项下游告警与业务咨询，逐笔恢复办理容易遗漏同源影响',body,'01 · 主要问题','第1章 · 项目背景与承接目标'))
    # 11 boundary
    body='<div class="split-banner"><div class="side-box primary"><h3>亿信华辰统一承接</h3><ul><li>项目过渡与交接</li><li>产品支持与需求管理</li><li>应用开发与接口改进</li><li>测试验证与版本交付</li><li>应用运维与生产保障</li><li>技术协查与知识管理</li><li>报表、信创、智能体专项</li><li>结果统一跟踪</li></ul></div><div class="side-arrow">↔</div><div class="side-box"><h3>保持原有职责安排</h3><ul><li>业务审批权限</li><li>会计判断与记账</li><li>资金操作与授权</li><li>数据管理职责</li><li>网络、主机、存储</li><li>数据库平台维护</li><li>外部产品平台</li><li>既有制度与授权</li></ul></div></div><div class="callout-row" style="margin-top:18px"><b>实施原则</b><div class="sep"></div><span>不更换整套系统</span><div class="sep"></div><span>不重做历史业务</span><div class="sep"></div><span>不全面迁移生产环境</span><div class="sep"></div><span>专项与日常服务分别组织</span></div>'
    SLIDES.append(slide('承接目标与实施原则','本次调整的对象是应用软件开发与运维服务，接管不以更换整套系统或全面迁移为前提',body,'01 · 目标原则','第1章 · 项目背景与承接目标'))
    # 12
    body='<div class="flow">'+''.join(f'<div class="flow-item"><span class="step-no">{i+1}</span><b>{a}</b><p>{b}</p></div>' for i,(a,b) in enumerate([('一项实际需求','从投产版本定位修改点，完成受控构建、测试、发布与恢复说明'),('一个典型异常','依据运行记录分清已处理范围、可继续业务、需暂缓操作与恢复核查'),('合同样本','已验证样本进入业务回归与信创对照'),('运行记录','用于安排调度优化，保留实施前后可比结果')]))+'</div><div class="grid-4" style="margin-top:20px"><div class="card"><div class="index">版本可维护</div><h3>程序与制品</h3><p>运行版本能够对应维护版本，关键配置、依赖和重建说明可查。</p></div><div class="card"><div class="index">规则可验证</div><h3>依据与样本</h3><p>非原作者依据资料可以解释结果并复现，异常和正常样本均可回归。</p></div><div class="card"><div class="index">生产有人接续</div><h3>告警与授权</h3><p>主备岗位明确，在跑任务与待查结果有人跟踪，生产操作遵循授权。</p></div><div class="card amber"><div class="index">后续可改进</div><h3>可比证据</h3><p>每项优化保留实施前后结果，便于判断下一步投入。</p></div></div>'
    SLIDES.append(slide('6月接管结果与下半年改进基础','到2027年6月，项目组能够以一项实际需求和一个典型异常说明接管结果',body,'01 · 验收结果','第1章 · 项目背景与承接目标'))

def add_chapter2():
    SLIDES.append(chapter(2,'乙方服务内容与责任范围','统一承接核心系统从需求分析、开发测试到版本交付和应用运维的工作，专项建设与日常服务共用发布和运行保障。','SERVICE SCOPE'))
    # 14 2.1
    vals=texts('2.1 项目过渡与交接服务');t=tables('2.1 项目过渡与交接服务')[0]
    body=f'<div class="cols"><article class="card">{text_html(vals)}</article><div class="table-card">{table_html(t,"dense")}</div></div><div class="callout-row" style="margin-top:14px"><b>同时接收两条线</b><div class="sep"></div><span>正在运行的程序：工程、制品、配置、接口、调度、操作说明</span><div class="sep"></div><span>正在办理的事项：在建需求、补丁、事件、外部待查与生产操作</span></div>'
    SLIDES.append(slide('项目过渡与交接服务','从程序与事项两方面接收工作，为每类对象留下可查询、可复核、可接续的维护依据',body,'02 · 过渡交接','第2章 · 服务内容与责任范围'))
    #15 2.2 first
    vals=texts('2.2 产品支持与需求管理服务');body=f'<div class="cols"><div class="card"><div class="index">统一产品支持与需求受理</div>{text_html(vals[:2])}</div><div class="card soft"><div class="index">示例：合同重签后调整利率生效日</div><div class="timeline"><div class="time-card"><b>产品</b><strong>界定范围</strong><p>适用项目、重签条款、执行起点</p></div><div class="time-card"><b>研发</b><strong>定位取值</strong><p>合同变更、租金重算、通知书生成</p></div><div class="time-card"><b>测试</b><strong>选对照</strong><p>适用合同与不应改变的对照合同</p></div><div class="time-card"><b>交付</b><strong>确认结果</strong><p>哪些变化、哪些历史期次保持原状</p></div></div></div></div>'
    SLIDES.append(slide('产品支持与需求管理服务','保留原始单号与提出背景，先复现，再区分程序缺陷、参数设置、操作路径和业务规则调整',body,'02 · 产品需求','第2章 · 服务内容与责任范围'))
    #16 cross system
    vals=texts('2.2 产品支持与需求管理服务')[2:]
    body='<div class="cols"><div class="card"><div class="index">跨系统需求组织</div>'+text_html(vals)+'</div><div class="card navy"><div class="index">本系统可先行</div><h3>申请页面增加字段</h3><p>字段展示、必填规则、保存与传参可在核心侧先行开发测试。</p><div class="index" style="margin-top:22px">需以真实结果为准</div><h3>查询能否被征信端受理</h3><p>接口字段、角色场景、原因匹配与返回处理需要联合验证。</p><div class="callout" style="margin-top:22px;background:rgba(255,255,255,.1);border-color:#66d9ff;color:#e7f5ff">排期明确可先行工作与必须等待联合验证的工作。</div></div></div>'
    SLIDES.append(slide('跨系统需求、排期与版本差异管理','核心侧字段、触发事件和预期反馈提前识别，未取得一致意见的需求保留不同方案及影响',body,'02 · 产品需求','第2章 · 服务内容与责任范围'))
    #17 2.3
    vals=texts('2.3 应用开发、接口与专项改进服务');t=tables('2.3 应用开发、接口与专项改进服务')[0]
    body='<div class="cols"><div class="card"><div class="index">应用开发与专项改进</div>'+text_html(vals[:4])+'</div><div class="table-card">'+table_html(t,'dense')+'</div></div><div class="chip-row" style="margin-top:13px"><span class="chip">页面与业务逻辑</span><span class="chip">审批流程</span><span class="chip">计算规则</span><span class="chip">数据访问</span><span class="chip">批处理</span><span class="chip green">报表</span><span class="chip green">接口适配</span></div>'
    SLIDES.append(slide('应用开发、接口与专项改进服务','开发覆盖核心应用完整技术面，公共程序改动同步检查其他调用方，历史分支保留适用依据和回归样本',body,'02 · 应用开发','第2章 · 服务内容与责任范围'))
    #18 asset simulation
    metrics='<div class="sim-metrics"><div class="sim-metric"><small>待推送对象</small><strong>28</strong><em>含多标的物</em></div><div class="sim-metric"><small>已收到反馈</small><strong>24</strong><em>85.7%</em></div><div class="sim-metric"><small>异常待补发</small><strong>2</strong><em style="color:#c53f49">需核查原处理</em></div><div class="sim-metric"><small>目标端差异</small><strong>2</strong><em style="color:#cf8410">待双方确认</em></div></div>'
    tabs='<div class="knowledge-tabs"><button class="knowledge-tab active" data-tab="normal">多车辆部分变更</button><button class="knowledge-tab" data-tab="late">重复或迟到回执</button><button class="knowledge-tab" data-tab="retry">补发控制</button></div>'
    panes='''<div class="knowledge-pane active" data-pane="normal"><div class="sim-row"><div class="sim-panel"><h4>核心侧推送对象</h4><table class="sim-table"><tr><th>合同</th><th>租赁物</th><th>变更</th><th>状态</th></tr><tr><td>HT-2026-014</td><td>车辆 VIN-03</td><td>抵押信息</td><td>已推送</td></tr><tr><td>HT-2026-014</td><td>车辆 VIN-01/02</td><td>未变化</td><td>保留</td></tr><tr><td>HT-2026-014</td><td>车辆 VIN-04</td><td>未变化</td><td>保留</td></tr></table></div><div class="sim-panel"><h4>目标端核验结果</h4><div class="card soft" style="padding:12px"><b>核对四要素</b><p>合同标识 · 车辆标识 · 变更时间 · 更新范围</p></div><div class="callout" style="margin-top:12px;font-size:13px">接口返回成功仍需核验目标端结果，确认其余车辆未被覆盖。</div></div></div></div><div class="knowledge-pane" data-pane="late"><div class="sim-panel"><h4>回执时序与状态更新</h4><table class="sim-table"><tr><th>请求</th><th>对象</th><th>回执到达</th><th>处理</th></tr><tr><td>REQ-038</td><td>车辆 VIN-03</td><td>10:22:08</td><td>新版本生效</td></tr><tr><td>REQ-035</td><td>车辆 VIN-03</td><td>10:22:17</td><td>旧回执，禁止覆盖</td></tr></table></div></div><div class="knowledge-pane" data-pane="retry"><div class="sim-row"><div class="sim-panel"><h4>异常状态机</h4><p style="font-size:12px;line-height:1.5">网络中断 → 先查明原请求处理结果 → 确定是否补发 → 记录反馈 → 目标端结果核验</p></div><div class="sim-panel"><h4>控制要求</h4><p style="font-size:12px;line-height:1.5">按合同、租赁物、抵质押物对象保留请求、反馈和待查记录，防止早期结果覆盖后续变更。</p></div></div></div>'''
    body=tabs+sim('新资产系统接口联调工作台',metrics+panes,('接口总览','对象映射','推送台账','异常跟踪','回执核验','联调验证'),'资产接口协同')+'<div class="tool-tip"></div>'
    SLIDES.append(slide('新资产系统对接：以合同与资产关联关系为重点','主体场景充分覆盖正常新增、多标的物部分变更、迟到或重复回执、异常与补发控制',body,'02 · 仿真产品界面','第2章 · 服务内容与责任范围'))
    #19 2.4
    vals=texts('2.4 测试验证与版本交付服务');body='<div class="cols"><div class="card"><div class="index">按实际修改范围确定测试</div>'+text_html(vals)+'</div><div class="card soft"><div class="index">版本交付包</div><div class="matrix"><div class="matrix-cell"><b>程序包</b><p>与候选制品、版本标识一致</p></div><div class="matrix-cell"><b>配置差异</b><p>环境、参数与开关说明</p></div><div class="matrix-cell"><b>数据库脚本</b><p>必要脚本与执行顺序</p></div><div class="matrix-cell"><b>验证说明</b><p>预期结果与未验证条件</p></div><div class="matrix-cell green"><b>操作顺序</b><p>发布、启动、检查步骤</p></div><div class="matrix-cell"><b>恢复说明</b><p>回退、停启与跟踪人员</p></div></div></div></div>'
    SLIDES.append(slide('测试验证与版本交付服务','每次交付保留预期值来源、验证条件、缺陷复测结果与未覆盖场景，发布后核对实际版本和代表性业务',body,'02 · 测试交付','第2章 · 服务内容与责任范围'))
    #20 ops
    vals=texts('2.5 应用运维、生产保障与技术协查服务')
    main='<div class="sim-metrics"><div class="sim-metric"><small>应用可用性</small><strong>99.97%</strong><em>运行中</em></div><div class="sim-metric"><small>今日调度</small><strong>112</strong><em>107 已完成</em></div><div class="sim-metric"><small>接口待核查</small><strong>3</strong><em style="color:#cf8410">需跟踪</em></div><div class="sim-metric"><small>运行咨询</small><strong>6</strong><em>原单跟踪</em></div></div><div class="sim-row"><div class="sim-panel"><h4>生产线索</h4><table class="sim-table"><tr><th>事项</th><th>影响</th><th>状态</th></tr><tr><td>到账数据核销差异</td><td>财务/收款</td><td>已定位到账标识</td></tr><tr><td>日终计提任务重试</td><td>核算</td><td>已完成范围核查</td></tr><tr><td>资产推送反馈待查</td><td>资产联动</td><td>目标端核验中</td></tr></table></div><div class="sim-panel"><h4>财务与资金相关接口边界</h4><p style="font-size:12px;line-height:1.55">核心侧负责获取或接收到账数据，完成核销与对账配合。资金系统应收款标识、结清及逾期提醒另按对应需求开发验证，不与资产推送混同。</p></div></div>'
    body='<div class="cols" style="grid-template-columns:.7fr 1.3fr"><article class="card">'+text_html(vals[:2])+'<div class="callout" style="margin-top:12px">先说明受影响岗位、单据、可继续功能和应暂缓操作，再跟踪至结果明确。</div></article>'+sim('核心系统应用运维台',main,('运行看板','任务调度','接口监控','告警中心','用户咨询','生产协同'),'应用运维中心')+'</div>'
    SLIDES.append(slide('应用运维、生产保障与财务接口协作','运行检查既关注服务是否在线，也检查当天应完成的处理是否已有结果',body,'02 · 应用运维','第2章 · 服务内容与责任范围'))
    #21 external incident
    vals=texts('2.5 应用运维、生产保障与技术协查服务')[2:]
    simhtml=sim('跨系统协查与历史影响台账','<div class="sim-metrics"><div class="sim-metric"><small>事件级别</small><strong>P2</strong><em style="color:#cf8410">影响受控</em></div><div class="sim-metric"><small>已处理范围</small><strong>86</strong><em>条记录</em></div><div class="sim-metric"><small>待核记录</small><strong>14</strong><em>授权处理</em></div><div class="sim-metric"><small>外部协查</small><strong>2</strong><em>进行中</em></div></div><div class="sim-row"><div class="sim-panel"><h4>事件时间线</h4><p style="font-size:12px;line-height:1.8">10:02 接口超时<br>10:05 保留版本与原单<br>10:18 平台侧返回定位信息<br>10:32 核心侧验证待处理事项<br>11:05 结果反馈原受理岗位</p></div><div class="sim-panel"><h4>历史影响单独跟踪</h4><p style="font-size:12px;line-height:1.8">软件缺陷已修复<br>历史业务结果：待核对<br>可选处理办法：已评估<br>核对方式：按授权确认<br><span class="chip amber">不随程序修复自动结项</span></p></div></div>',('事件工单','跨方协查','外呼记录','历史影响','恢复核查','知识沉淀'),'事件协同中心')
    body='<div class="cols" style="grid-template-columns:.62fr 1.38fr"><article class="card">'+text_html(vals)+'</article>'+simhtml+'</div>'
    SLIDES.append(slide('跨系统协查、异常数据与历史影响处置','核心侧提供调用时间、请求标识、程序状态和脱敏错误信息，跟踪协查结论并核对中断期间待办',body,'02 · 生产保障','第2章 · 服务内容与责任范围'))
    #22 knowledge
    vals=texts('2.6 知识管理、培训与持续服务改进')
    body='<div class="cols"><div class="card">'+text_html(vals)+'</div><div class="blueprint"><div class="bp-node core" style="left:36%;top:10%;width:28%">日常问题与项目实践</div><div class="bp-node" style="left:8%;top:38%;width:24%">知识条目</div><div class="bp-node" style="left:38%;top:38%;width:24%">培训与案例</div><div class="bp-node green" style="left:68%;top:38%;width:24%">持续改进建议</div><div class="bp-node amber" style="left:36%;top:72%;width:28%">下一次开发与运维</div><div class="bp-line" style="left:48%;top:27%;width:10%;transform:rotate(54deg)"></div><div class="bp-line" style="left:55%;top:27%;width:9%;transform:rotate(116deg)"></div></div></div>'
    SLIDES.append(slide('知识管理、培训与持续服务改进','把交接与日常运行中形成的处理依据、样本和案例持续整理为可复用的知识资产',body,'02 · 持续改进','第2章 · 服务内容与责任范围'))

def add_chapter3():
    SLIDES.append(chapter(3,'项目承接、运行保障与持续改进方案','围绕业务连续性完成过渡，再把交接成果转化为日常开发运维、质量安全、架构演进、信创适配、报表统一与AI应用能力。','DELIVERY DESIGN'))
    #24
    vals=texts('3.1 过渡期业务连续性与交接保障方案')
    body='<div class="cols"><div class="card">'+text_html(vals)+'</div><div class="card navy"><div class="index">实施主线</div><div class="flow" style="flex-direction:column;gap:11px"><div class="flow-item"><b>现有人员持续参与</b><p>保留业务理解、技术积累与现场服务经验</p></div><div class="flow-item"><b>关键岗位有效衔接</b><p>逐岗跟做、独立复现、主备协同</p></div><div class="flow-item"><b>业务知识集中沉淀</b><p>规则、样本、版本、程序与运维经验</p></div><div class="flow-item"><b>开发运维分步接续</b><p>运行方式稳定，改造事项提前分析</p></div></div></div></div>'
    SLIDES.append(slide('过渡总体安排：稳定运行与有效交接同步推进','融资租赁合同周期长、规则关联强，过渡期保持核心系统运行方式基本稳定，持续开展日常运维、业务支持和在建需求开发',body,'03 · 过渡总则','第3章 · 承接与运行方案'))
    #25 roles
    phases=[('阶段一','系统摸底与交接准备','梳理功能、工程、环境、接口、调度、在建需求和历史问题，优先处理高经验依赖模块',4),('阶段二','联合工作与知识转移','参与实际需求、开发、排障、发布与运维，用真实事项完成业务讲解和技术分析',7),('阶段三','独立操作与交叉验证','独立复现、定位、修改、测试与异常演练，其他岗位交叉检查，缺口补正后复验',10),('阶段四','维护责任切换与运行观察','核对在建需求、测试、上线计划、未关闭事件和运行任务，切换后重点跟踪首次处理',13)]
    body='<div class="timeline">'+''.join(f'<div class="time-card"><b>{a}</b><strong>{b}</strong><p>{esc(texts("3.1.1 过渡阶段组织与岗位衔接")[idx][:86])}…</p></div>' for a,b,c,idx in phases)+'</div><div class="callout" style="margin-top:18px">过渡工作按实际维护范围组织，不单纯以供应商或人员所属单位划分。公共组件、业务规则、接口与后台任务明确维护关系，避免职责边界不清。</div>'
    SLIDES.append(slide('过渡阶段组织与岗位衔接','现有项目人员作为承接骨干继续履职，同时参与其他模块交接、技术分析和成果验证',body,'03 · 组织实施','第3章 · 承接与运行方案'))
    #26 calendar
    vals=texts('3.1.2 关键业务连续性保障')
    body='<div class="cols" style="grid-template-columns:1.15fr .85fr"><div class="card"><div class="index">业务日历与窗口控制</div><div id="chartCalendar" class="chart" style="height:310px"></div><div class="legend"><span><i style="background:#edf3f9"></i>常规</span><span><i style="background:#49b5c1"></i>关注</span><span><i style="background:#f0a92f"></i>高峰</span></div></div><div class="card">'+text_html(vals[:6])+'</div></div><div class="callout-row" style="margin-top:12px"><b>关键窗口</b><div class="sep"></div><span>集中收租 · 日终处理 · 月末核算 · 重要报表出具</span><div class="sep"></div><span>重要窗口内控制非必要程序、库表和集中发布</span></div>'
    SLIDES.append(slide('关键业务连续性保障与业务窗口','除应用、接口和后台任务正常运行外，还要保证问题持续处理、在建需求推进、异常及时定位和历史结果可解释',body,'03 · 连续性保障','第3章 · 承接与运行方案'))
    #27 knowledge overview
    vals=texts('3.1.3 核心业务知识沉淀与知识库建设',0,4)
    body='<div class="cols"><div class="card">'+text_html(vals)+'</div><div class="card soft"><div class="index">知识库六类对象</div><div class="matrix"><div class="matrix-cell"><b>业务规则</b><p>适用条件、生效期间与例外</p></div><div class="matrix-cell"><b>系统功能</b><p>入口、流程与状态</p></div><div class="matrix-cell"><b>程序实现</b><p>规则位置、调用链与版本</p></div><div class="matrix-cell"><b>数据关系</b><p>合同、计划、核销、计提</p></div><div class="matrix-cell"><b>测试案例</b><p>输入、规则、计划版本、预期明细</p></div><div class="matrix-cell green"><b>运维经验</b><p>异常、恢复、跟踪与待办</p></div></div></div></div>'
    SLIDES.append(slide('核心业务知识体系：围绕六类对象组织维护依据','知识库建设与人员交接、程序分析、测试验证及日常运维同步开展，使资料能够服务于实际工作',body,'03 · 知识体系','第3章 · 承接与运行方案'))
    #28 knowledge tabs
    rent=texts('3.1.3 核心业务知识沉淀与知识库建设',8,16); coll=texts('3.1.3 核心业务知识沉淀与知识库建设',20,28); penalty=texts('3.1.3 核心业务知识沉淀与知识库建设',32,40)
    tabs='<div class="knowledge-tabs"><button class="knowledge-tab active" data-tab="rent">租金表专题</button><button class="knowledge-tab" data-tab="coll">收款核销专题</button><button class="knowledge-tab" data-tab="pen">罚息专题</button></div>'
    panes=f'<div class="knowledge-pane active" data-pane="rent"><div class="cols"><div class="card"><div class="index">租金表 · 八类规则</div>{bullets(rent)}</div><div class="card soft"><h3>代表性计算样本</h3><p>保留计算输入、关键计算过程、各期计算结果及相关程序位置，使研发能够分析差异，测试能够依据明确预期结果开展验证。</p><div class="chip-row" style="margin-top:15px"><span class="chip">报价方案</span><span class="chip">合同信息</span><span class="chip">计算程序</span><span class="chip green">历史样本</span></div></div></div></div>'
    panes+=f'<div class="knowledge-pane" data-pane="coll"><div class="cols"><div class="card"><div class="index">收款核销 · 八类规则</div>{bullets(coll)}</div><div class="card amber"><h3>当前规则与未来需求分离</h3><p>重点保留现有匹配规则适用范围、程序判断条件和历史特殊处理依据。尚未正式实施的优化需求单独记录，避免与当前生产规则混淆。</p></div></div></div>'
    panes+=f'<div class="knowledge-pane" data-pane="pen"><div class="cols"><div class="card"><div class="index">罚息 · 八类规则</div>{bullets(penalty)}</div><div class="card amber"><h3>按合同与历史时期区分</h3><p>分别记录不同合同约定、不同历史时期处理方式的适用范围与生效条件，不以单一历史结果推定全部合同规则。</p></div></div></div>'
    SLIDES.append(slide('三项核心规则专题：租金表、收款核销与罚息','首批知识沉淀围绕高频且影响资金、核算与客户结果的关键规则展开，形成适用条件、处理分支和可复现样本',tabs+panes,'03 · 核心规则','第3章 · 承接与运行方案'))
    #29 integration
    vals=texts('3.1.3 核心业务知识沉淀与知识库建设',42,48)
    body='<div class="cols"><div class="card"><div class="index">跨模块连贯场景</div><div class="flow"><div class="flow-item"><span class="step-no">1</span><b>利率调整</b><p>生效期次、新旧计划</p></div><div class="flow-item"><span class="step-no">2</span><b>部分收款</b><p>应收项目与核销</p></div><div class="flow-item"><span class="step-no">3</span><b>剩余应收</b><p>罚息条件判断</p></div><div class="flow-item"><span class="step-no">4</span><b>核销冲正</b><p>计划与结果变化</p></div></div><div class="callout" style="margin-top:15px">保留业务依据、程序入口、关键数据关系、处理结果及异常排查方法。</div></div><div class="card soft">'+text_html(vals)+'</div></div>'
    SLIDES.append(slide('关联业务场景整合：让知识服务开发、测试与运维','用一份脱敏合同串联利率调整、重算、部分收款、核销、剩余应收、罚息与核销冲正',body,'03 · 知识应用','第3章 · 承接与运行方案'))
    #30 docs
    vals=texts('3.1.4 交接文档管理与独立维护能力验证');t=tables('3.1.4 交接文档管理与独立维护能力验证')[0]
    body='<div class="cols"><div class="card">'+text_html(vals[:6])+'</div><div class="table-card">'+table_html(t,'dense')+'</div></div><div class="chip-row" style="margin-top:12px"><span class="chip">可独立使用</span><span class="chip amber">部分覆盖</span><span class="chip red">未覆盖</span><span class="chip violet">待验证</span></div>'
    SLIDES.append(slide('交接文档管理与覆盖程度核查','以实际运行系统为依据核对资料覆盖，不以文档数量作为交接质量的主要标准',body,'03 · 文档核对','第3章 · 承接与运行方案'))
    #31 validation
    vals=texts('3.1.4 交接文档管理与独立维护能力验证')[6:];t=tables('3.1.4 交接文档管理与独立维护能力验证')[1]
    body='<div class="cols"><div class="card"><div class="index">交叉检查与独立操作</div>'+text_html(vals)+'</div><div class="chart-box"><div id="chartRadar" class="chart radar-box"></div></div></div><div class="table-card dense" style="margin-top:12px">'+table_html(t,'dense')+'</div>'
    SLIDES.append(slide('独立维护能力验证与交接成果交叉检查','产品、研发、测试和测试运维从规则、程序、结果与运行环境四个视角核查，验证优先在受控环境开展',body,'03 · 能力验证','第3章 · 承接与运行方案'))
    #32 switch
    vals=texts('3.1.5 维护责任切换与运行观察')
    checks=[x.replace('▪','').strip() for x in vals if x.lstrip().startswith('▪')]
    body='<div class="cols"><div class="card"><div class="index">切换前联合复核</div>'+bullets(checks)+'</div><div class="card soft"><div class="index">切换结论与观察</div>'+text_html([x for x in vals if not x.lstrip().startswith('▪')][:3])+'</div></div><div class="callout-row" style="margin-top:13px"><b>首次重点跟踪</b><div class="sep"></div><span>集中收租 · 日终处理 · 月末核算 · 重要报表 · 独立版本发布</span><div class="sep"></div><span>季度与年度任务在首次实际运行时复核</span></div>'
    SLIDES.append(slide('维护责任切换与切换后运行观察','项目经理与技术经理共同复核，尚不具备安全切换条件的关键事项落实临时保障和后续安排',body,'03 · 责任切换','第3章 · 承接与运行方案'))

    #33 daily flow
    body='<div class="flow"><div class="flow-item"><span class="step-no">1</span><b>统一受理</b><p>保留原单号、背景、影响岗位与业务时点</p></div><div class="flow-item"><span class="step-no">2</span><b>复现分诊</b><p>区分缺陷、参数、操作路径与规则调整</p></div><div class="flow-item"><span class="step-no">3</span><b>变更评审</b><p>定位公共程序、历史分支与关联入口</p></div><div class="flow-item"><span class="step-no">4</span><b>逐级验证</b><p>SIT、UAT、PRE使用同一制品</p></div><div class="flow-item"><span class="step-no">5</span><b>发布观察</b><p>授权执行，核对首笔业务与批次</p></div><div class="flow-item"><span class="step-no">6</span><b>结果回流</b><p>更新知识、样本与操作说明</p></div></div><div class="grid-3" style="margin-top:18px"><div class="card"><div class="index">原事项责任</div><p>无论最终需要修改程序、核实参数还是联系外部平台，业务人员沿原事项查询进度。</p></div><div class="card"><div class="index">生产优先</div><p>生产异常与计划发布冲突时，先安排人员恢复受影响业务。</p></div><div class="card amber"><div class="index">历史影响闭环</div><p>程序修复与历史资金、合同或外部结果处理分别跟踪。</p></div></div>'
    SLIDES.append(slide('日常开发与应用运维方案：以业务事项形成闭环','项目组协调后续处理并跟踪至结果明确，运行经验反向更新规则、样本和程序说明',body,'03 · 日常运行','第3章 · 承接与运行方案'))
    #34 inspection sim
    vals=texts('3.2.1 应用巡检与批处理保障');t=tables('3.2.1 应用巡检与批处理保障')[0]
    chart='<div id="chartBatch" class="chart" style="height:150px"></div>'
    main='<div class="sim-metrics"><div class="sim-metric"><small>当前批次</small><strong>RUN-112</strong><em>执行中</em></div><div class="sim-metric"><small>已完成任务</small><strong>107</strong><em>95.5%</em></div><div class="sim-metric"><small>异常重试</small><strong>3</strong><em style="color:#cf8410">待核</em></div><div class="sim-metric"><small>下游积压</small><strong>1</strong><em style="color:#c53f49">前置未完成</em></div></div><div class="sim-row"><div class="sim-panel"><h4>批次耗时与重试趋势</h4>'+chart+'</div><div class="sim-panel"><h4>依赖核查</h4><p style="font-size:12px;line-height:1.55">报表取数在计提结果生成前启动，即使两个任务均显示成功，报表仍可能缺少当期数据。优先调整前置条件。</p></div></div>'
    body='<div class="cols" style="grid-template-columns:.58fr 1.42fr"><div><article class="card">'+text_html(vals)+'</article><div class="table-card dense" style="margin-top:10px">'+table_html(t,'dense')+'</div></div>'+sim('批处理与接口运行监控',main,('运行总览','调度任务','批次依赖','异常重试','接口反馈','业务结果'),'核心系统运维')+'</div>'
    SLIDES.append(slide('应用巡检与批处理保障','测试运维岗按业务日历核对应运行程序，重点查看前批完成、结果齐备和外部反馈积压',body,'03 · 仿真产品界面','第3章 · 承接与运行方案'))
    #35 incident
    vals=texts('3.2.2 生产事件处置与恢复核查')
    main='<div class="sim-metrics"><div class="sim-metric"><small>事件编号</small><strong>INC-026</strong><em>处理中</em></div><div class="sim-metric"><small>受影响单据</small><strong>32</strong><em>已定位</em></div><div class="sim-metric"><small>已执行动作</small><strong>5</strong><em>只读记录</em></div><div class="sim-metric"><small>禁止重复操作</small><strong>2</strong><em style="color:#c53f49">强制提示</em></div></div><div class="sim-row"><div class="sim-panel"><h4>事件处置链</h4><p style="font-size:12px;line-height:1.8">发现与登记 → 判断同源问题 → 限制影响范围 → 恢复服务 → 核验业务结果 → 跟踪下次时点 → 复盘与用例补充</p></div><div class="sim-panel"><h4>恢复状态</h4><table class="sim-table"><tr><th>对象</th><th>程序</th><th>原事项</th><th>结果</th></tr><tr><td>电子签署</td><td>可用</td><td>文件待取</td><td>逐笔核查</td></tr><tr><td>收款核销</td><td>可用</td><td>批次部分完成</td><td>核对范围</td></tr></table></div></div>'
    body='<div class="cols" style="grid-template-columns:.62fr 1.38fr"><article class="card">'+text_html(vals)+'</article>'+sim('生产事件处置与恢复核查',main,('事件中心','影响分析','恢复操作','结果核验','跟踪待办','复盘知识'),'事件保障中心')+'</div>'
    SLIDES.append(slide('生产事件处置与恢复核查','程序恢复不等同于原事项办结，跨岗位接续必须记录已执行动作、未定结果、下次核查时点和禁止重复操作',body,'03 · 事件处置','第3章 · 承接与运行方案'))
    #36 branch
    vals=texts('3.2.3 编码规范、分支管理与代码评审')
    branches=[('feature/*','分项开发','从dev建立，按需求隔离'),('dev','开发集成','评审后集成'),('release/*','候选范围','按本轮需求清单确定'),('master','正式基线','验证后归档并关联标签'),('hotfix/*','生产急修','从投产标签建立'),('bugfix/*','缺陷修复','合回受影响版本并同步dev')]
    body='<div class="grid-3">'+''.join(f'<div class="card"><div class="index">{i+1:02d}</div><h3>{a}</h3><p><b>{b}</b><br>{c}</p></div>' for i,(a,b,c) in enumerate(branches))+'</div><div class="cols" style="margin-top:14px"><div class="card">'+text_html([vals[0],vals[1],vals[-1]])+'</div><div class="card soft"><div class="index">发布与缺陷规则</div><p>SIT对应系统集成测试，UAT对应用户验收测试，PRE对应预生产验证。需求延期时核查共用程序、脚本和其他需求依赖后再调整范围。</p><div class="callout" style="margin-top:12px">公共分支限制直接推送和历史改写，合并申请关联原单号、修改范围、自测与复核。</div></div></div>'
    SLIDES.append(slide('编码规范、分支管理与代码评审','日常以dev作为开发集成分支，以master维护正式发布基线，候选制品从release/*构建并逐级验证',body,'03 · 工程质量','第3章 · 承接与运行方案'))
    #37 release
    vals=texts('3.2.4 上线组织与版本恢复')
    body='<div class="flow"><div class="flow-item"><span class="step-no">1</span><b>变更清单</b><p>包含与排除事项、应用、配置、脚本、模板、接口</p></div><div class="flow-item"><span class="step-no">2</span><b>制品构建</b><p>代码版本、制品标识、校验值</p></div><div class="flow-item"><span class="step-no">3</span><b>逐级验证</b><p>SIT、UAT、PRE沿用同一制品</p></div><div class="flow-item"><span class="step-no">4</span><b>上线评审</b><p>窗口、人员、顺序、恢复路径</p></div><div class="flow-item" style="background:#0c64b8;color:#fff"><span class="step-no">5</span><b>发布核验</b><p>实例、功能、业务规则、批次结果</p></div></div><div class="cols" style="margin-top:16px"><div class="card">'+text_html(vals[0:1]+vals[2:])+'</div><div class="card amber"><div class="index">恢复前必须回答</div><ul class="source-list"><li>旧版本能否读取变更后产生的数据</li><li>已生效的外部签署、资金处理和业务结果如何核查</li><li>旧任务实例是否已停止领取新任务</li><li>异常能否只隔离新启用功能</li></ul></div></div>'
    SLIDES.append(slide('上线组织与版本恢复','一次上线以同一份变更清单组织开发、测试和部署，异常处置先控制影响，再核清已生效结果',body,'03 · 版本发布','第3章 · 承接与运行方案'))
    #38 quality overview
    body='<div class="grid-3"><div class="card navy"><div class="index">接收阶段</div><h3>能力验证</h3><p>人员能否依资料独立维护，规则是否有依据，版本、配置与运行环境是否可解释。</p></div><div class="card blue"><div class="index">变更阶段</div><h3>影响控制</h3><p>本批修改及其关联影响、公共程序、数据脚本、制品一致性与恢复方法。</p></div><div class="card cyan"><div class="index">运行阶段</div><h3>结果复核</h3><p>真实业务结果验证原有判断，遗留问题与原单持续跟踪。</p></div></div><div class="flow" style="margin-top:20px"><div class="flow-item"><b>人员安全</b><p>岗位与权限匹配，最小授权，凭据隔离，外部辅助工具受控</p></div><div class="flow-item"><b>数据安全</b><p>构造或脱敏样本，敏感材料不进入通用案例库</p></div><div class="flow-item"><b>生产操作</b><p>授权、记录、实际范围与复核结果一致</p></div><div class="flow-item"><b>报表权限</b><p>查询、导出、订阅分别校验机构和岗位范围</p></div></div>'
    SLIDES.append(slide('质量保障体系与安全合规总体框架','质量管理贯穿接收、变更和运行三个阶段，安全控制同时覆盖人员授权、资料使用和生产操作',body,'03 · 质量安全','第3章 · 承接与运行方案'))
    #39 test
    vals=texts('3.3.1 测试依据与回归范围');t=tables('3.3.1 测试依据与回归范围')[0]
    body='<div class="cols"><div class="card">'+text_html(vals)+'</div><div class="table-card">'+table_html(t,'dense')+'</div></div><div class="callout-row" style="margin-top:13px"><b>样例重点</b><div class="sep"></div><span>同日两笔同额美元流水保留各来源标识</span><div class="sep"></div><span>分别检查候选流水、手续费、实际分配与未核余额</span><div class="sep"></div><span>再追溯押金冲抵、红冲与原核销关系</span></div>'
    SLIDES.append(slide('测试依据与回归范围','从最难判断结果的租金表、收款核销和罚息开始，历史结果与有效规则不一致时列为待查事项，不直接推定旧规则',body,'03 · 测试回归','第3章 · 承接与运行方案'))
    #40 quality control & safety
    vq=texts('3.3.2 版本质量控制与问题复查');sec=texts('3.3.3 人员、数据与生产操作安全')
    body='<div class="cols"><div class="card"><div class="index">版本质量控制</div>'+text_html(vq)+'</div><div class="card amber"><div class="index">安全合规要求</div>'+text_html(sec)+'</div></div>'
    SLIDES.append(slide('版本质量控制、问题复查与安全合规','关键金额差异无依据、生产脚本范围不清或核心交易缺少恢复办法时暂缓发布，安全要求覆盖研发辅助与智能体调用',body,'03 · 质量安全','第3章 · 承接与运行方案'))
    #41 architecture
    layers=[('统一入口','业务办理 · 审批 · 报表 · 授权访问','outer'),('应用与业务职责','客户与项目｜合同与租金｜收款与核算｜租后与资产','core'),('接口与公共服务','调度 · 文件 · 消息 · 访问控制 · 统一调用入口',''),('报表模块','核心内置ABI · 授权取数 · 统一指标 · 模板发布',''),('外围与演进','外部协作｜独立服务候选｜智能应用接入','outer'),('运行环境','信创适配 · 监控 · 审计 · 恢复','outer')]
    body='<div class="cols" style="grid-template-columns:1.1fr .9fr"><div class="layer-stack">'+''.join(f'<div class="layer {c}" data-tip="{esc(t)}"><div class="layer-title"><span>{a}</span><span>⌄</span></div><div class="layer-tags">'+''.join(f'<span class="tag-box">{esc(x.strip())}</span>' for x in t.split('｜'))+'</div></div>' for a,t,c in layers)+'</div><div class="card"><div class="index">从业务规则确定边界</div><div class="source-text">'+text_html(texts('3.4.1 从业务规则确定软件边界')[:1])+'</div><div class="callout" style="margin-top:15px">“结清”在合同管理中可能指提前结清审批完成，在收款处理中关注款项是否分配完毕，在资金接口中还要判断外部标识是否已更新。</div><div class="chip-row" style="margin-top:15px"><span class="chip">同一含义不明的状态不可跨职责复用</span><span class="chip green">共同生效更新保留原事务范围</span></div></div></div>'
    SLIDES.append(slide('目标逻辑架构：保留现有框架，按规则职责逐步整理','目标架构优先解决规则变化牵动多套程序、接口异常影响其他功能、局部修改需整套发布等问题',body,'03 · 目标架构','第3章 · 承接与运行方案'))
    #42 boundaries table
    t=tables('3.4.1 从业务规则确定软件边界')[0]
    body='<div class="table-card dense" style="height:100%">'+table_html(t,'dense')+'</div>'
    SLIDES.append(slide('按业务规则确定软件边界与统一状态归属','从典型需求、程序调用关系和历史变更中识别需要共同维护的规则，软件职责与用户功能允许一对多或多对一',body,'03 · 软件边界','第3章 · 承接与运行方案'))
    #43 rent calc
    vals=texts('3.4.2 租金计算的局部重构')
    body='<div class="cols"><div class="card"><div class="index">四个计算入口</div><div class="flow"><div class="flow-item"><b>报价试算</b></div><div class="flow-item"><b>正式制表</b></div><div class="flow-item"><b>合同变更</b></div><div class="flow-item"><b>批量调息</b></div></div><div class="source-text" style="margin-top:15px">'+text_html(vals)+'</div></div><div class="card soft"><div class="index">按期对照维度</div><div class="matrix"><div class="matrix-cell"><b>本金</b><p>逐期比较</p></div><div class="matrix-cell"><b>利息</b><p>逐期比较</p></div><div class="matrix-cell"><b>起止日</b><p>生效期次</p></div><div class="matrix-cell"><b>剩余金额</b><p>未清余额</p></div></div><div class="callout" style="margin-top:14px">试算结果可重复生成，正式计划启用还需核实合同版本与已履行期次。</div></div></div>'
    SLIDES.append(slide('租金计算局部重构：规则集中、历史条件保留、按期比对','在隔离环境使用同一脱敏输入分别运行原程序与改造程序，任何变化均说明属于规则调整、缺陷修正或适配差异',body,'03 · 租金重构','第3章 · 承接与运行方案'))
    #44 microservice
    vals=texts('3.4.3 微服务试点与独立运行');vals2=texts('3.4.4 资产对接与报表模块的架构安排')
    body='<div class="flow"><div class="flow-item"><span class="step-no">1</span><b>原工程内整理</b><p>梳理不同入口，补齐对照样本</p></div><div class="flow-item"><span class="step-no">2</span><b>统一调用入口</b><p>规则与状态归属，兼容历史调用</p></div><div class="flow-item"><span class="step-no">3</span><b>有限范围试点</b><p>独立部署、监控、故障隔离</p></div><div class="flow-item"><span class="step-no">4</span><b>按收益扩展</b><p>评估发布影响与运行成本</p></div></div><div class="cols" style="margin-top:15px"><div class="card"><div class="index">首批候选：非阻断性提醒</div>'+text_html(vals[:3])+'</div><div class="card soft"><div class="index">资产接口与ABI架构安排</div>'+text_html(vals2)+'</div></div><div class="callout" style="margin-top:12px">仍需共同写入同一批表、必须同时发布和恢复的功能优先保留模块化实现。</div>'
    SLIDES.append(slide('微服务渐进改造：先模块化，再按独立价值试点','首批候选选择业务边界清楚、变更较频繁、外部依赖相对独立的功能，扩大前验证独立变更、故障隔离、重复送达与单独回退',body,'03 · 架构演进','第3章 · 承接与运行方案'))
    #45 asset/report architecture already partly used; but plan expects. Use detailed two lanes.
    vals2=texts('3.4.4 资产对接与报表模块的架构安排');t=tables('3.5.1 基础环境及应用依赖适配')[0]
    body='<div class="cols"><div class="card"><div class="index">资产接口稳定出口</div>'+text_html(vals2[:1])+'<div class="chip-row" style="margin-top:16px"><span class="chip">公告对象</span><span class="chip">有效版本</span><span class="chip">请求关联</span><span class="chip amber">反馈待查</span><span class="chip green">防旧回执覆盖</span></div></div><div class="card soft"><div class="index">ABI核心内置模块</div>'+text_html(vals2[1:])+'</div></div><div class="table-card dense" style="margin-top:14px;max-height:290px;overflow:auto">'+table_html(t,'dense')+'</div>'
    SLIDES.append(slide('资产接口与报表模块的架构安排','资产接口先建立稳定变更出口，ABI沿用统一入口与运维安排，报表迁移可在现有框架上推进',body,'03 · 接口报表','第3章 · 承接与运行方案'))
    #46 Xinchuang table
    vals=texts('3.5.1 基础环境及应用依赖适配');t=tables('3.5.1 基础环境及应用依赖适配')[0]
    body='<div class="cols"><div class="card">'+text_html(vals)+'<div class="callout" style="margin-top:14px">查询语句执行成功只能说明基本兼容。排序条件不足时，同日同额收款的先后顺序仍可能变化。</div></div><div class="table-card">'+table_html(t,'dense')+'</div></div>'
    SLIDES.append(slide('信创基础环境与应用依赖适配','厂商兼容说明之外，仍按实际版本组合验证业务场景，保留原业务标识和明细，避免总额掩盖对象变化',body,'03 · 信创适配','第3章 · 承接与运行方案'))
    #47 optimization/migration
    v1=texts('3.5.2 受限资源下的应用优化');v2=texts('3.5.3 迁移验证、切换与恢复')
    body='<div class="cols"><div class="card"><div class="index">受限资源下的应用优化</div>'+text_html(v1)+'</div><div class="card soft"><div class="index">迁移验证、切换与恢复</div>'+text_html(v2)+'</div></div><div class="callout-row" style="margin-top:13px"><b>三个对照版本</b><div class="sep"></div><span>原环境稳定版</span><span>·</span><span>目标环境适配版</span><span>·</span><span>局部重构版</span><div class="sep"></div><span>新交易产生后先查明新增结果及关联记录</span></div>'
    SLIDES.append(slide('受限资源优化与信创迁移切换','优化重点分析调息、日终计提、大批量导出与在线办理并发时的瓶颈，切换未达条件时继续沿用既有方式',body,'03 · 迁移恢复','第3章 · 承接与运行方案'))

    #48 report current
    vals=texts('3.6.1 现状与承接目标');t=tables('3.6.1 现状与承接目标')[0]
    body='<div class="cols"><div class="card">'+text_html(vals)+'</div><div class="table-card">'+table_html(t,'dense')+'</div></div>'
    SLIDES.append(slide('报表模块现状与统一目标','在用帆软报表继续按现有方式维护，迁移以全部存量报表为目标，不影响业务使用且结果可验证、可回退',body,'03 · 报表统一','第3章 · 承接与运行方案'))
    #49 ABI designer sim
    v=texts('3.6.2 统一报表模块：亿信华辰 ABI');t=tables('3.6.2 统一报表模块：亿信华辰 ABI')[0]
    simmain='<div class="sim-metrics"><div class="sim-metric"><small>当前报表</small><strong>监管报表</strong><em>设计模式</em></div><div class="sim-metric"><small>数据集</small><strong>租赁合同</strong><em>语义层</em></div><div class="sim-metric"><small>参数</small><strong>4</strong><em>机构/日期/产品/状态</em></div><div class="sim-metric"><small>验证</small><strong>一致</strong><em>行数与汇总通过</em></div></div><div class="sim-row"><div class="sim-panel"><h4>类Excel报表设计画布</h4><table class="sim-table"><tr><th>项目</th><th>租赁余额</th><th>本期租金</th><th>利息收入</th></tr><tr><td>设备租赁</td><td>12,840</td><td>1,240</td><td>386</td></tr><tr><td>车辆租赁</td><td>8,620</td><td>910</td><td>241</td></tr><tr><td>合计</td><td>21,460</td><td>2,150</td><td>627</td></tr></table></div><div class="sim-panel"><h4>属性与引用</h4><p style="font-size:12px;line-height:1.6">模板：中国式复杂报表<br>指标：公共指标 12 个<br>组件：多级表头 / 分组汇总 / 套打<br>导出：Excel / CSV / PDF / PNG</p></div></div>'
    body='<div class="cols" style="grid-template-columns:.6fr 1.4fr"><div><div class="card"><div class="index">ABI产品定位</div><p style="font-size:15px">'+esc(v[0])+'</p></div><div class="table-card dense" style="margin-top:10px;max-height:360px;overflow:auto">'+table_html(t,'dense')+'</div></div>'+sim('亿信华辰ABI · 报表设计器',simmain,('报表首页','模板设计','语义模型','数据准备','调度发布','权限管理'),'报表设计中心')+'</div>'
    SLIDES.append(slide('ABI报表设计：复杂报表、交互分析与导出打印','覆盖类Excel设计、多级表头、分组汇总、套打、统计图、20余种参数控件、联动与脚本扩展',body,'03 · 仿真产品界面','第3章 · 承接与运行方案'))
    #50 ABI modeling/platform
    tbs=tables('3.6.2 统一报表模块：亿信华辰 ABI')[1:]
    body='<div class="cols" style="grid-template-columns:.58fr 1.42fr"><div>'+''.join('<div class="table-card dense" style="margin-bottom:10px;">'+table_html(t,'dense')+'</div>' for t in tbs[:1])+'<div class="card amber"><h3>实施支撑</h3><p>报表设计、语义层建模、权限与调度为本期核心。数据填报、分析报告与可视化看板按业务需要分步启用。</p></div></div><div><div class="table-card dense" style="margin-bottom:10px;">'+ (table_html(tbs[1],'dense') if len(tbs)>1 else '') +'</div><div class="callout-row"><b>适配能力</b><div class="sep"></div><span>国产数据库</span><div class="sep"></div><span>国产浏览器</span><div class="sep"></div><span>迁移实施</span><div class="sep"></div><span>培训服务</span></div></div></div>'
    SLIDES.append(slide('ABI数据准备、语义建模与平台能力','主题表、维表和公共指标组成语义层，为存量迁移、新增报表和后续分析建立统一取数基础',body,'03 · 报表统一','第3章 · 承接与运行方案'))
    #51 migration
    vals=texts('3.6.3 存量报表承接与迁移');t=tables('3.6.3 存量报表承接与迁移')[0]
    body='<div class="flow"><div class="flow-item"><span class="step-no">1</span><b>报表盘点</b><p>资产清册</p></div><div class="flow-item"><span class="step-no">2</span><b>分类处置</b><p>迁移清单</p></div><div class="flow-item"><span class="step-no">3</span><b>语义层</b><p>统一取数基础</p></div><div class="flow-item"><span class="step-no">4</span><b>报表迁移</b><p>核心系统内报表</p></div><div class="flow-item"><span class="step-no">5</span><b>数据比对</b><p>行数、汇总、明细</p></div><div class="flow-item"><span class="step-no">6</span><b>切换回退</b><p>完整出报周期</p></div></div><div class="cols" style="margin-top:14px"><div class="table-card">'+table_html(t,'dense')+'</div><div class="card">'+text_html(vals)+'<div class="callout" style="margin-top:12px">新旧并行期间旧报表只读保留，并行观察至少覆盖一个完整出报周期。</div></div></div>'
    SLIDES.append(slide('存量报表承接与迁移：先盘点、再分类、后迁移','监管报送、高频使用和影响面大的报表优先，分类处置由业务与项目组共同确认，差异可回退',body,'03 · 报表迁移','第3章 · 承接与运行方案'))
    #52 new + governance
    v=texts('3.6.4 新增报表开发能力');t=tables('3.6.5 报表治理机制')[0]
    body='<div class="cols"><div class="card"><div class="index">新增报表开发能力</div>'+text_html(v)+'<div class="chip-row" style="margin-top:14px"><span class="chip">统一受理</span><span class="chip">模板复用</span><span class="chip">语义层引用</span><span class="chip green">权限与调度</span></div></div><div class="table-card">'+table_html(t,'dense')+'</div></div>'
    SLIDES.append(slide('新增报表开发与全生命周期治理','新报表围绕业务域统一受理、统一登记、统一排期，模板和拖拽开发替代重复编码，同时控制权限与变更',body,'03 · 报表治理','第3章 · 承接与运行方案'))
    #53 implement effects
    t=tables('3.6.6 实施安排')[0];v=texts('3.6.7 预期效果')
    body='<div class="cols"><div class="table-card">'+table_html(t,'dense')+'</div><div class="card soft"><div class="index">预期效果</div>'+text_html(v)+'<div class="metric-grid" style="margin-top:15px"><div class="metric green"><strong>统一</strong><span>报表入口与口径</span></div><div class="metric"><strong>提升</strong><span>新报表交付效率</span></div><div class="metric amber"><strong>下降</strong><span>重复报表维护成本</span></div><div class="metric"><strong>适配</strong><span>信创迁移基础</span></div></div></div></div>'
    SLIDES.append(slide('报表实施安排与预期效果','报表专项以第一季度部署及试点上线为目标，前提是实施授权、许可、环境和发布窗口具备，未具备时先清册与口径验证',body,'03 · 报表价值','第3章 · 承接与运行方案'))
    #54 smart rent sim
    body='<div class="cols" style="grid-template-columns:.64fr 1.36fr"><div><div class="card amber"><div class="index">首批AI建设原则</div><p>进入现有报价、核算查询和批复办理页面，经办人无需另行整理数据。优先选择重复录入多、核对耗时长、结果可独立验证的工作。</p></div><div class="card" style="margin-top:11px"><div class="index">智能租金表试算</div><p>提取融资金额、起租日、期限、支付频率和利率条件。对“按季支付”但首期不足一季，提示核实首期收租日与计息方式。智能体调用现有试算程序，逐期列出计息天数、应收金额和尾差。</p></div></div>'
    simmain='<div class="sim-metrics"><div class="sim-metric"><small>融资金额</small><strong>5,000万</strong><em>已提取</em></div><div class="sim-metric"><small>租赁期限</small><strong>60期</strong><em>按季</em></div><div class="sim-metric"><small>首期不足一季</small><strong>需确认</strong><em style="color:#cf8410">计息方式</em></div><div class="sim-metric"><small>正式计划</small><strong>未写入</strong><em>仅试算</em></div></div><div class="sim-row"><div class="sim-panel"><h4>方案差异 · 调整首期收租日</h4><table class="sim-table"><tr><th>期次</th><th>调整前应收</th><th>调整后应收</th><th>差异</th></tr><tr><td>第1期</td><td>286,000</td><td>241,300</td><td>-44,700</td></tr><tr><td>第2期</td><td>286,000</td><td>286,000</td><td>0</td></tr><tr><td>期末尾差</td><td>120</td><td>-82</td><td>-202</td></tr></table></div><div class="sim-panel"><h4>计算依据</h4><p style="font-size:12px;line-height:1.65">材料提取<br>条件补齐<br>调用租表试算<br>差异期次查看<br><span class="chip green">保留原方案</span> <span class="chip">结果分开保存</span></p></div></div>'
    body+=sim('智能租金表试算与方案比较',simmain,('报价方案','材料解析','条件确认','试算比较','差异依据','正式计划'),'融资租赁智能助手')+'</div>'
    SLIDES.append(slide('AI场景一：租金表智能试算与方案比较','正式金额由计租程序计算，试算结果与已生效计划分开保存，每次只变更指定条件并保留原方案',body,'03 · 仿真产品界面','第3章 · 承接与运行方案'))
    #55 accounting sim
    text='智能核算与差异分析。针对“本月计提金额为何与上月不同”，先按合同与期间调取有效租金计划、合同变更、核销记录和计提明细。若同时存在调息与部分收款，分别列示生效日期、计提基数和计息区间，标明差异单据，无法解释的差额列为待查，不自动调账或替代财务记账。'
    simmain='<div class="sim-metrics"><div class="sim-metric"><small>本期计提</small><strong>386.2万</strong><em>+4.8%</em></div><div class="sim-metric"><small>利率调整</small><strong>+7.6万</strong><em>已解释</em></div><div class="sim-metric"><small>部分收款</small><strong>-2.8万</strong><em>已解释</em></div><div class="sim-metric"><small>待查差异</small><strong>0</strong><em>可追溯</em></div></div><div class="sim-row"><div class="sim-panel"><h4>差异归因</h4><table class="sim-table"><tr><th>因素</th><th>生效日</th><th>计提基数</th><th>计息区间</th></tr><tr><td>利率调整</td><td>11-18</td><td>合同本金</td><td>18日—月末</td></tr><tr><td>部分收款</td><td>11-22</td><td>剩余本金</td><td>冲减后区间</td></tr></table></div><div class="sim-panel"><h4>单据穿透</h4><p style="font-size:12px;line-height:1.7">有效租金计划 · 合同变更 · 核销记录 · 计提明细<br><span class="chip amber">待查项不自动调账</span><br><span class="chip">金额取自核心程序</span></p></div></div>'
    body='<div class="cols" style="grid-template-columns:.6fr 1.4fr"><div><div class="card"><div class="index">智能核算与差异分析</div><p>'+esc(text)+'</p></div><div class="card soft" style="margin-top:11px"><div class="index">人工边界</div><p>模型负责调取、解释和列示。无法解释的差额列为待查项，不据此自动调账或替代财务系统记账。</p></div></div>'+sim('智能核算与差异分析',simmain,('核算首页','差异分析','明细穿透','规则依据','待查事项','知识库'),'核算分析助手')+'</div>'
    SLIDES.append(slide('AI场景二：智能核算与差异分析','按合同和期间调取核心程序结果，将调息、部分收款、计提基数与计息区间分别列示',body,'03 · 仿真产品界面','第3章 · 承接与运行方案'))
    #56 approval sim
    v=texts('3.7.1 融资租赁核心系统智能化应用建设')
    simmain='<div class="sim-row"><div class="sim-panel"><h4>批复原文与结构化字段</h4><p style="font-size:12px;line-height:1.65">项目主体 ✓　额度 ✓　期限 ✓　担保条件 ✓<br>放款前提 ✓　放款后落实要求 ✓<br><span class="chip amber">保留“除非 / 不得”限制性表述</span></p></div><div class="sim-panel"><h4>审批辅助与自动办理</h4><p style="font-size:12px;line-height:1.65">明确审批结论 → 编制批复草案 → 逐项核对决议与文本 → 规则引擎核验条件 → 流程引擎按权限办理 → 例外转人工</p></div></div><div class="callout" style="margin-top:12px;font-size:13px">模型生成文字不产生审批效力。材料冲突、条件例外或涉及信用判断时转交审批岗位。</div>'
    body='<div class="cols" style="grid-template-columns:.63fr 1.37fr"><div><div class="card"><div class="index">批复解析与结构化管理</div><p style="font-size:15px">'+esc(v[3])+'</p></div><div class="card soft" style="margin-top:11px"><div class="index">智能审批辅助与自动批复</div><p style="font-size:15px">'+esc(v[4])+'</p></div></div>'+sim('批复解析与审批辅助',simmain,('项目审批','批复登记','原文解析','条件核验','批复草案','自动办理'),'批复智能办理')+'</div>'
    SLIDES.append(slide('AI场景三：批复解析、审批辅助与自动批复','逐项关联原文、保留限制性表述并复用已核实字段，自动办理仅限制度允许、授权明确且条件可逐项核验的标准事项',body,'03 · 仿真产品界面','第3章 · 承接与运行方案'))
    #57 volcengine & ai dev
    v1=texts('3.7.2 火山引擎智能体开发与运维承接');v2=texts('3.7.3 AI辅助研发与交付效率提升')
    body='<div class="cols"><div class="card"><div class="index">火山引擎智能体开发与运维承接</div>'+text_html(v1)+'</div><div class="card soft"><div class="index">AI辅助研发与交付效率提升</div>'+text_html(v2)+'<div class="chip-row" style="margin-top:14px"><span class="chip">工程检索</span><span class="chip">代码编写</span><span class="chip">自动化测试</span><span class="chip amber">缺陷定位</span><span class="chip green">评审与回归</span></div></div></div>'
    SLIDES.append(slide('火山引擎智能体承接与AI辅助研发交付','按已投用、在建、演示验证三类梳理业务入口、模型、工作流、提示词、知识库、工具接口与权限，持续复测金额单位、否定条款和例外条件',body,'03 · 智能体保障','第3章 · 承接与运行方案'))

def add_chapter4():
    SLIDES.append(chapter(4,'项目实施计划与资源保障','以2027年1月至12月为计划周期，围绕立项、交接、接管运行、需求实施、资产联调、报表迁移、信创试点和年终保障配置资源。','IMPLEMENTATION'))
    #59 gantt
    body='<div class="chart-box" style="height:455px"><div id="chartGantt" class="chart"></div></div><div class="callout-row" style="margin-top:13px"><b>关键里程碑</b><div class="sep"></div><span>3月 立项材料</span><div class="sep"></div><span>6月 服务交接</span><div class="sep"></div><span>Q3 资产联调与运行复核</span><div class="sep"></div><span>Q4 报表切换与年终保障</span></div>'
    SLIDES.append(slide('2027年度总体计划：上半年接稳、下半年验证改进','正式服务起点按项目生效执行，专项中具备条件的工作可提前准备，涉及生产变更的事项单独核实实施条件',body,'04 · 年度总览','第4章 · 实施计划与资源'))
    #60 table first 6 months
    t=tables('4.1 总体计划')[0]; body='<div class="table-card">'+table_html([t[0]]+t[1:7])+'</div><div class="callout" style="margin-top:13px">'+text_html(texts('4.1 总体计划')[:2])+'</div>'
    SLIDES.append(slide('上半年月度计划：准备立项、组织交接、完成切换','1至3月核清维护对象、规则样本与资源依据，4至5月集中跟岗和独立验证，6月完成服务切换',body,'04 · 上半年','第4章 · 实施计划与资源'))
    #61 second half
    t=tables('4.1 总体计划')[0]; body='<div class="table-card">'+table_html([t[0]]+t[7:])+'</div><div class="callout" style="margin-top:13px">生产异常与计划发布冲突时优先恢复业务。报表全量切换按专项进度和逐张核验结果执行，不以固定日期替代切换条件。</div>'
    SLIDES.append(slide('下半年月度计划：运行复核、专项验证与年末接续','7月跟踪首个完整周期，8至9月推进资产联调、问题治理和适配验证，10至12月按条件切换并保障年终运行',body,'04 · 下半年','第4章 · 实施计划与资源'))
    #62 org
    vals=texts('4.2.1 项目组织及人员配置');t=tables('4.2.1 项目组织及人员配置')[0]
    body='<div class="grid-6" style="display:grid;grid-template-columns:repeat(6,1fr);gap:12px">'+''.join(f'<div class="card {"blue" if i==0 else ""}" style="min-height:185px"><div class="index">{r[1]}</div><h3>{r[0]}</h3><p>{r[2]}</p></div>' for i,r in enumerate(t[1:]))+'</div><div class="cols" style="margin-top:13px"><div class="card"><div class="index">常态编制12人</div>'+text_html(vals[:2])+'</div><div class="card soft"><div class="index">产品经理衔接</div>'+text_html(vals[2:])+'</div></div>'
    SLIDES.append(slide('项目组织及人员配置：常态编制12人','项目经理、产品、技术、6名全栈研发、2名测试和1名测试运维按同一版本计划协同，过渡交接人员不重复计入',body,'04 · 组织资源','第4章 · 实施计划与资源'))
    #63 module allocation
    vals=texts('4.2.2 模块分工与生产支持');t=tables('4.2.2 模块分工与生产支持')[0]
    body='<div class="cols"><div class="table-card">'+table_html(t,'dense')+'</div><div class="card amber"><div class="index">月末核销异常 + 当日发布</div>'+text_html(vals)+'<div class="chip-row" style="margin-top:14px"><span class="chip">测试运维保留现场</span><span class="chip">核算研发核查范围</span><span class="chip">接口研发追踪反馈</span><span class="chip green">2名测试并行</span></div></div></div>'
    SLIDES.append(slide('模块分工与生产支持：主责清晰、交叉备份','每个方向均有交叉熟悉人员，备份关系在实际交接中用修改和排查任务检验，一个岗位可维护多个边界清楚模块',body,'04 · 模块协作','第4章 · 实施计划与资源'))
    #64 backup
    vals=texts('4.2.3 关键岗位备份与专项支持')
    body='<div class="cols"><div class="card"><div class="index">备份能力阶梯</div><div class="timeline"><div class="time-card"><b>产品</b><strong>解释规则</strong><p>依据有效资料解释一项调息规则</p></div><div class="time-card"><b>核算</b><strong>定位核销</strong><p>根据单号定位一次部分核销</p></div><div class="time-card"><b>发布</b><strong>找到制品</strong><p>从版本记录找到正确制品</p></div><div class="time-card"><b>生产</b><strong>说明恢复</strong><p>理解恢复顺序并另行取得授权</p></div></div></div><div class="card soft"><div class="index">专项支持与人员变化</div>'+text_html(vals)+'</div></div>'
    SLIDES.append(slide('关键岗位备份与专项支持','备份以能够独立完成具体工作为标准，备份人员不沿用原岗位个人凭据，专业支持明确问题、窗口与交还内容',body,'04 · 备份保障','第4章 · 实施计划与资源'))
    #65 Q1
    vals=texts('4.3 2027年第一季度计划');t=tables('4.3 2027年第一季度计划')[0]
    body='<div class="timeline"><div class="time-card"><b>1月</b><strong>确定对象与范围</strong><p>运行程序、版本、配置、补丁、生产工单与业务日历</p></div><div class="time-card"><b>2月</b><strong>建立工作量依据与样本</strong><p>需求、进度、资产接口、报表清册、火山智能体</p></div><div class="time-card"><b>3月</b><strong>提交立项支撑材料</strong><p>服务范围、工作量资源、实施安排、成果核验</p></div></div><div class="cols" style="margin-top:14px"><div class="table-card">'+table_html(t,'dense')+'</div><div class="card">'+text_html(vals[:3])+'</div></div>'
    SLIDES.append(slide('2027年第一季度计划：核范围、建依据、备立项','投入测算区分日常服务、集中交接和增量建设，不按需求条数简单折算人月，具备条件的范围列明影响因素',body,'04 · 第一季度','第4章 · 实施计划与资源'))
    #66 April
    vals=texts('4.4.1 4月：确定交接窗口和文档覆盖范围');t=tables('4.4.1 4月：确定交接窗口和文档覆盖范围')[0]
    body='<div class="cols"><div class="card">'+text_html(vals)+'<div class="chip-row" style="margin-top:14px"><span class="chip">主责接收人</span><span class="chip">复核人</span><span class="chip green">备份人员</span><span class="chip amber">资料覆盖等级</span></div></div><div class="table-card">'+table_html(t,'dense')+'</div></div>'
    SLIDES.append(slide('4月：确定交接窗口、主备人员与文档覆盖范围','按实际退出日期倒排资料交付、跟岗、独立操作和补正复验，公共实现只登记一次，各入口仍分别核对适用条件',body,'04 · 第二季度','第4章 · 实施计划与资源'))
    #67 May
    vals=texts('4.4.2 5月：交叉检查与独立验证');t=tables('4.4.2 5月：交叉检查与独立验证')[0]
    body='<div class="cols"><div class="card"><div class="index">重点场景：调息后部分核销</div>'+text_html(vals[:3])+'</div><div class="table-card">'+table_html(t,'dense')+'</div></div><div class="callout" style="margin-top:12px">演练在隔离环境开展，不向外部系统发送真实业务指令。报表验证与维护能力验证分别记录。</div>'
    SLIDES.append(slide('5月：交叉检查、独立验证与缺口补正','接收人员依据资料操作，原维护人员观察补充，产品、技术、测试和运维按职责独立判定验证结果',body,'04 · 第二季度','第4章 · 实施计划与资源'))
    #68 June
    vals=texts('4.4.3 6月：核对增量并完成责任切换');t=tables('4.4.3 6月：核对增量并完成责任切换')[0]
    body='<div class="proof-grid">'+''.join(f'<div class="proof {"primary" if i==0 else ""}"><div class="gate">GATE 0{i+1}</div><h3>{r[0]}</h3><p>{r[1]}</p><p style="margin-top:12px"><b>缺口安排</b><br>{r[2]}</p></div>' for i,r in enumerate(t[1:]))+'</div><div class="callout" style="margin-top:12px">'+esc(vals[-1])+'</div>'
    SLIDES.append(slide('6月：核对增量并完成维护责任切换','应用可维护、知识可使用、生产有人接续、工作可继续，6月形成交接范围、生效时点、知识库首版、验证记录和未结事项',body,'04 · 第二季度','第4章 · 实施计划与资源'))
    #69 observation
    vals=texts('4.4.4 首次运行观察与跨季接续')
    body='<div class="calendar-grid" style="grid-template-columns:110px repeat(5,1fr);margin-bottom:15px"><div class="calendar-label">观察节点</div><div class="calendar-head">首个工作日</div><div class="calendar-head">日终批次</div><div class="calendar-head">集中收租</div><div class="calendar-head">月结/季度出报</div><div class="calendar-head">低频任务</div><div class="calendar-label">切换观察</div><div class="calendar-cell hot">在线</div><div class="calendar-cell hot">批次</div><div class="calendar-cell hot">收款</div><div class="calendar-cell warm">报表</div><div class="calendar-cell warm">实际日期</div></div><div class="card">'+text_html(vals)+'</div><div class="callout-row" style="margin-top:13px"><b>原则</b><div class="sep"></div><span>按真实业务日期观察，不为取得验证记录提前触发</span><div class="sep"></div><span>6月未到期事项转入7月跟踪</span></div>'
    SLIDES.append(slide('首次运行观察与跨季接续','每批责任切换后观察首个工作日、日终批次与近期发布，真实窗口与演练不同的情况补入知识库',body,'04 · 运行观察','第4章 · 实施计划与资源'))
    #70 Q3
    vals=texts('4.5 2027年第三季度计划')
    body='<div class="timeline" style="grid-template-columns:repeat(3,1fr)"><div class="time-card"><b>7月</b><strong>检查接管效果</strong><p>首个完整周期、临时依赖再操作、首个独立版本、AI辅助编码试用与发布反查</p></div><div class="time-card"><b>8月</b><strong>资产联调与问题治理</strong><p>新增、部分变更、迟到反馈、重复推送、失败恢复、共同原因治理</p></div><div class="time-card"><b>9月</b><strong>形成下一阶段依据</strong><p>信创与局部优化效果、新增报表、培训、试算与批复结构化验证</p></div></div><div class="card" style="margin-top:15px">'+text_html(vals)+'</div>'
    SLIDES.append(slide('2027年第三季度计划：运行复核、联调治理与试点验证','季度末分别说明运行改进、资产接口真实联调与未测范围、报表迁移新增、信创差异和需求版本进展',body,'04 · 第三季度','第4章 · 实施计划与资源'))
    #71 Q4
    vals=texts('4.6 2027年第四季度计划')
    body='<div class="timeline" style="grid-template-columns:repeat(3,1fr)"><div class="time-card"><b>10月</b><strong>效果与备份复核</strong><p>接管前后工作对比、重复问题、下游可用性、备份岗位独立处理</p></div><div class="time-card"><b>11月</b><strong>重点专项切换准备</strong><p>报表逐张结论、信创微服务试点、智能场景分批开放、避开年终窗口</p></div><div class="time-card"><b>12月</b><strong>年终运行与跨年交付</strong><p>年度参数、跨年作业、证书、报表时间、外部日历与持续任务</p></div></div><div class="card" style="margin-top:15px">'+text_html(vals)+'</div>'
    SLIDES.append(slide('2027年第四季度计划：效果复核、专项切换与年终保障','年度成果按已交接、已投产、试点或联调通过、仍待验证分别列示，下一年度从实际遗留和已验证收益确定优先顺序',body,'04 · 第四季度','第4章 · 实施计划与资源'))
    #72 demand overview + rows 1-3
    vals=texts('4.7 已知需求规划');t=tables('4.7 已知需求规划')[0]
    simmain='<div class="sim-row" style="grid-template-columns:.42fr .58fr"><div class="sim-panel"><h4>需求状态分布</h4><div id="chartDemand" class="chart" style="height:240px"></div></div><div class="sim-panel"><h4>待确认需求 · 优先核实</h4>'+table_html([t[0]]+t[1:4],'dense')+'</div></div>'
    body='<div class="cols" style="grid-template-columns:.58fr 1.42fr"><div class="card"><div class="index">需求台账总体情况</div>'+text_html(vals[:2])+'<div class="chip-row" style="margin-top:10px"><span class="chip red">优先：明确监管或业务时点</span><span class="chip">共用收款/调息/征信样本</span><span class="chip green">外部接口提前准备</span></div><div class="callout" style="margin-top:11px;font-size:13px;padding:11px 14px">建议季度用于组织资源准备，不代表固定上线日期。待确认事项在范围明确后继续安排。</div></div>'+sim('融资租赁系统需求台账 · 总览',simmain,('需求总览','待确认','未开始','年度排期','专项需求','交付记录'),'需求管理中心')+'</div>'
    SLIDES.append(slide('已知需求总览与待确认优先事项','现有《需求清单》共20项，其中3项待确认、17项未开始，严格保留原单号、标题、来源状态、建议周期与核验重点',body,'04 · 需求规划','第4章 · 实施计划与资源'))
    #73 rows 4-8
    simmain='<div class="sim-panel">'+table_html([t[0]]+t[4:9],'dense')+'</div>'
    body=sim('需求台账 · #99921 至 #94917',simmain,('需求总览','征信接口','付款与核销','合同税务','年度排期','专项需求'),'需求管理中心')
    SLIDES.append(slide('已知需求规划：征信、付款、外币核销、合同与税务','#99921 征信查询接口 · #99416 租赁业务付款 · #98067 外币业务核销 · #97667 合同管理 · #94917 税额补偿',body,'04 · 需求规划','第4章 · 实施计划与资源'))
    #74 rows 9-14
    body=sim('需求台账 · #93881 至 #67491','<div class="sim-panel">'+table_html([t[0]]+t[9:15],'dense')+'</div>',('需求总览','租金通知','国别限额','风险查询','合同征信','年度排期'),'需求管理中心')
    SLIDES.append(slide('已知需求规划：调息通知、风险查询与流程联动','覆盖不规则美元调息、国别限额、企业预警通标签、LPR利率调整、企查查接口切换和查询申请时间补充',body,'04 · 需求规划','第4章 · 实施计划与资源'))
    #75 rows 15-20 + special note
    body=sim('需求台账 · #63833 至 #20902','<div class="sim-panel" style="margin-bottom:9px">'+table_html([t[0]]+t[15:],'dense')+'</div><div class="callout" style="font-size:12px;padding:10px 14px">新资产对接、信创重构、报表迁移和智能体能力建设按专项记录，不增加原清单条数。#48146涉及资金系统结清和逾期标识，#49350涉及放款后落实事项，均不能以新资产接口验证结果代替。</div>',('需求总览','合同联动','签章回访','资金提醒','年度排期','专项需求'),'需求管理中心')
    SLIDES.append(slide('已知需求规划：流程联动、授权签章与资金提醒','按原单号保留拆分后的页面、接口和报表关联，年度汇总避免同一事项重复计算，专项需求另按交付结果验收',body,'04 · 需求规划','第4章 · 实施计划与资源'))

def add_chapter5():
    SLIDES.append(chapter(5,'结束语','服务调整能否顺利完成，最终体现在每天的业务办理中。让一笔款项可查、一期差异可解释、一个跨系统问题有人接续。','LONG-TERM SERVICE'))
    SLIDES.append(f'''<section class="slide slide-end" data-title="服务承诺与致谢" data-chapter="第5章 · 结束语"><div class="slide-wrapper"><div class="slide-inner"><div class="end-wrap"><div class="cover-grid"></div><div class="end-content"><div class="chapter-kicker" style="color:#72dcff">SERVICE COMMITMENT · THANK YOU</div><h1 class="end-title">让系统<span>稳定运行</span><br>让能力持续生长</h1><p class="end-sub">以关键程序可维护、业务规则可验证、生产事项有人负责为交接判断。<br>每次需求变更和异常处理都留下可用的版本、样本与操作记录。</p><div class="proof-grid" style="margin-top:26px"><div class="proof" style="min-height:125px;padding:15px"><b>集中收租</b><p>款项处理进度能够查明</p></div><div class="proof" style="min-height:125px;padding:15px"><b>合同变更</b><p>一期租金差异能够解释</p></div><div class="proof" style="min-height:125px;padding:15px"><b>跨系统事项</b><p>原单有人接续、结果有据可查</p></div><div class="proof" style="min-height:125px;padding:15px"><b>长期运行</b><p>报表、接口、架构与信创以可比结果检验</p></div></div><div class="end-logo"><img src="../assets/huaxia.png" alt="华夏金融租赁"><span class="sep"></span><img src="../assets/logo-esen.svg" alt="亿信华辰"></div></div></div></div></div></section>''')

def build():
    add_cover();add_chapter1();add_chapter2();add_chapter3();add_chapter4();add_chapter5()
    assert len(SLIDES)==77, f'expected 77 slides, got {len(SLIDES)}'
    head=f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>华夏金融租赁 · 融资租赁核心业务系统开发与运维承接方案</title><link rel="icon" href="data:,"><style>{CSS}</style><script src="../assets/vendor/echarts.min.js"></script><script src="../assets/vendor/three.min.js"></script></head><body><div class="deck-bg"></div>'''
    top='''<header class="topbar"><div class="nav-idx" id="navIdx" onclick="toggleNav()"><b id="navCurr">01</b><span>目录</span><span class="arrow">▼</span></div><div class="topbar-center"><div class="topbar-title" id="topbarTitle">封面</div></div><div class="topbar-logo" style="margin-left:auto"><img class="logo-huaxia" src="../assets/huaxia.png" alt="华夏金融租赁"><span class="sep"></span><img src="../assets/logo-esen.svg" alt="亿信华辰"></div></header><div id="prog"></div><div class="nav-drop" id="navDrop"></div>'''
    deck='<main id="deck">'+''.join(SLIDES)+'</main><div class="ftr"><div class="ftr-l">华夏金融租赁有限公司 · 融资租赁核心业务系统开发与运维承接方案</div><div class="ftr-r"><button id="prevBtn" onclick="shiftSlide(-1)" disabled>‹</button><span class="ftr-page"><span id="ftrCurr">1</span> / 77</span><button id="nextBtn" onclick="shiftSlide(1)">›</button></div></div>'
    tail=f'<script>{JS}</script></body></html>'
    htmlout=head+top+deck+tail
    out=ROOT/'public/slides/huaxia-core-system-v2.html';out.write_text(htmlout)
    print(out, 'slides',len(SLIDES),'bytes',out.stat().st_size)

if __name__=='__main__': build()

