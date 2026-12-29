#!/usr/bin/env python3
"""Build the 46-slide Huaxia Financial Leasing HTML presentation.

All business content is embedded in the generated HTML. The source DOCX is only
used as the editorial reference and is not required at presentation runtime.
"""

from __future__ import annotations

from html import escape
from pathlib import Path


OUT = Path(__file__).resolve().parents[1] / "public" / "slides" / "huaxia-finance-lease-2027.html"


def h(value: str) -> str:
    return escape(value, quote=True)


def ul(items: list[str], cls: str = "") -> str:
    return f'<ul class="tight {cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def pills(items: list[str], cls: str = "") -> str:
    return '<div class="pills">' + "".join(f'<span class="pill {cls}">{x}</span>' for x in items) + "</div>"


def table(headers: list[str], rows: list[list[str]], cls: str = "") -> str:
    head = "".join(f"<th>{c}</th>" for c in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="table-wrap {cls}"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def flow(items: list[str], cls: str = "") -> str:
    return '<div class="flow ' + cls + '">' + '<i>›</i>'.join(f'<span>{x}</span>' for x in items) + '</div>'


def card(title: str, body: str, cls: str = "") -> str:
    return f'<section class="card {cls}"><h3>{title}</h3>{body}</section>'


def metric(value: str, label: str, note: str = "", cls: str = "") -> str:
    return f'<div class="metric {cls}"><b>{value}</b><span>{label}</span><small>{note}</small></div>'


def layers(items: list[tuple[str, str]], cls: str = "") -> str:
    return '<div class="layer-stack ' + cls + '">' + ''.join(
        f'<details class="layer"><summary><b>{title}</b><span>{desc}</span></summary><div class="layer-detail">{detail}</div></details>'
        for title, desc, detail in items
    ) + '</div>'


def page(n: int, chapter: str, section: str, title: str, lead: str, body: str, cls: str = "", chart: str = "") -> dict:
    return dict(n=n, chapter=chapter, section=section, title=title, lead=lead, body=body, cls=cls, chart=chart)


SLIDES: list[dict] = []

# 01 Cover
SLIDES.append(dict(n=1, chapter="封面", section="2027 年度", title="融资租赁核心业务系统<br><em>开发与运维承接方案</em>", lead="面向华夏金融租赁有限公司的项目汇报", body="""
<div class="cover-orbit"><div class="orbit o1"></div><div class="orbit o2"></div><div class="orbit o3"></div></div>
<div class="cover-facts">
  <div><b>2027</b><span>年度服务</span></div><div><b>6 月</b><span>约定范围交接</span></div><div><b>V6.0</b><span>2026.12.26</span></div>
</div>
<div class="cover-sign">北京亿信华辰软件有限责任公司</div>
""", cls="cover"))

# 02 Agenda
agenda = [
    ("01", "项目背景与承接目标", "3—8", "为什么接、接什么、如何判断接管有效"),
    ("02", "乙方服务内容与责任范围", "9—13", "需求、开发、测试、发布、运维与专项边界"),
    ("03", "项目承接、运行保障与持续改进", "14—34", "落实连续性、质量、架构、信创、报表与 AI"),
    ("04", "项目实施计划与资源保障", "35—45", "年度计划、人员分工、季度行动与已知需求"),
    ("05", "结束语", "46", "以可检查的业务结果完成服务接续"),
]
SLIDES.append(dict(n=2, chapter="导航", section="年度主线", title="从稳定接续走向持续改进", lead="3 月形成立项依据 · 6 月完成责任切换 · 下半年以真实运行检验交付", body='<div class="agenda-grid">' + ''.join(f'<button class="agenda-item" data-goto="{[2,8,13,34,45][i]}"><b>{num}</b><div><strong>{name}</strong><span>{pages} 页 · {desc}</span></div></button>' for i,(num,name,pages,desc) in enumerate(agenda)) + '</div><div class="principle-strip"><span>业务照常办理</span><span>在建版本接续</span><span>专项分别验证</span><span>变更窗口隔离</span><span>实施前后可比</span></div>', cls="agenda"))


# 03 Chapter 1
SLIDES.append(page(3,"第一章","1.1 项目背景","承接缘起与项目制价值","复杂规则跨越多年，承接必须同时保留版本、样本和业务判断。", f"""
<div class="two-col wide-left">
  {card("一份合同的长期维护", ul(["签约时的计租条件可能在调息、提前结清或合同变更中再次使用。","一笔收款必须找到合同和有效租金计划，并保留核算、查询与报表取数记录。","维护人员既要理解当前版本，也要解释历史合同为何沿用当时条件。","系统还保留车辆、船只、储能设备等标物入口，以及保理业务衔接功能。"]),"accent")}
  {card("现有多方协作",'<div class="stakeholder-map"><b>华夏金租</b><i>项目管理</i><span>用友软件</span><span>亿信华辰</span><span>法本信息</span><em>产品 · 研发 · 测试 · 运维</em></div>'+ul(["一项需求可能由不同人员完成页面、程序、批处理和发布。","原成员在场时可快速说明前因后果，职责调整后仅靠需求标题和代码目录难以还原。"]))}
</div>
<div class="bottom-band"><b>项目制承接</b><span>现有技术经理和全栈人员从在办需求、故障与版本入手</span><i>→</i><span>保留经运行验证的处理方法、历史例外来由、有效协作渠道</span><i>→</i><span>同一事项由项目经理跟踪至结果明确</span></div>
""", cls="dense"))

# 04 Metrics
SLIDES.append(page(4,"第一章","1.2 系统运行与服务现状","运行规模、后台负荷与数据基础","规模指标与运行方法共同决定交接重点。", """
<div class="metric-row five">
  <div class="metric"><b>400+</b><span>系统用户</span><small>项目经理、客户主办、财务及管理</small></div>
  <div class="metric"><b>350+</b><span>年均有效合同</span><small>月均不足 30 笔</small></div>
  <div class="metric"><b>110+</b><span>调度任务</span><small>部分时段重叠，异常较频繁</small></div>
  <div class="metric"><b>20+ 分钟</b><span>平均执行时间</span><small>现场初步统计</small></div>
  <div class="metric hot"><b>15—20 h</b><span>每周运维支持</span><small>部分维护人员，负担不均</small></div>
</div>
<div class="two-col metric-panels">
  <section class="card chart-card"><h3>工程与数据现状</h3><div id="chartScale" class="chart"></div></section>
  <section class="card"><h3>指标之外必须核对的运行逻辑</h3>
    <div class="logic-list">
      <div><b>双执行路径</b><span>同一功能由页面提交和夜间任务触发时，路径可能不同。</span></div>
      <div><b>耗时拆解</b><span>计划等待、实际执行、异常重试分别统计，并核对是否访问相同合同、计划或中间结果。</span></div>
      <div><b>动态观察</b><span>30,103 MB、1,190 张表是 2026-11-01 样本。31 张表超 100 MB、148 张表超 100 字段，两类统计交叉。</span></div>
      <div><b>工程复杂度</b><span>5,000 余个 Java 文件、约 200 万行代码，个别方法超过 5,000 行。</span></div><div><b>业务范围</b><span>除通用租赁外，车辆、船只、储能设备等标物入口及保理衔接功能均在维护视野。</span></div>
    </div>
  </section>
</div>
""", cls="dashboard", chart="scale"))

# 05 Module map
module_groups = [
  ("客户与项目", ["客户管理","尽调与准入","项目与审批"]),
  ("合同与租金", ["报价与试算","合同管理","租金计划"]),
  ("放款与收款", ["放款管理","到账处理","收款核销"]),
  ("核算与租后", ["计息计提","发票税务","租后检查","资产处置"]),
]
SLIDES.append(page(5,"第一章","1.2 业务功能结构","现有核心系统 13 个主要模块","按使用场景分组，同时保留后台作业、流程定义、共用计算程序和外部接口。", '<div class="module-map">' + ''.join(f'<section class="module-group g{i}"><h3>{g}</h3><div>'+''.join(f'<button>{m}</button>' for m in ms)+'</div></section>' for i,(g,ms) in enumerate(module_groups,1)) + '</div><div class="foundation-row"><span>后台作业</span><span>流程定义</span><span>共用计算程序</span><span>外部接口</span></div><div class="callout"><b>图 1-1 重绘范围</b><span>13 个主要模块之外，后台作业、流程定义、共用计算程序和外部接口同样列入交接范围。</span></div>', cls="diagram"))

# 06 Ecosystem
SLIDES.append(page(6,"第一章","1.2 上下游协作","协作生态与报表数据出口","按用途归类，不把系统拓扑误当成业务责任边界。", """
<div class="ecosystem">
  <div class="eco-col"><h3>业务办理</h3><button>签署平台<small>结果 + 文件 + 正确合同版本</small></button><button>征信 / 外部查询<small>受理结果与异常反馈</small></button></div>
  <div class="eco-core"><b>融资租赁<br>核心业务系统</b><span>客户 · 项目 · 合同 · 资金 · 核算 · 租后</span></div>
  <div class="eco-col"><h3>资产与外部服务</h3><button>华夏网关 / 中登网<small>可能经网关访问，不区分实际路由</small></button><button>新资产系统<small>合同 · 租赁物 · 抵质押物</small></button></div>
  <div class="eco-col report"><h3>报表服务</h3><button>帆软 FineReport<small>模板 · 取数逻辑 · 调度 · 访问权限</small></button><em>第一季度逐张盘点数量、频率和依赖</em></div>
</div>
<div class="two-col compact"><div class="callout"><b>同一条提示，不同处理</b><span>文件暂时无法下载、回调尚未到达、签署未完成，必须分别核对。</span></div><div class="callout"><b>接口范围先核实</b><span>区分原有功能维护、尚未完成的联调和新增要求，从运行接口与目标端实际接收结果入手。</span></div></div>
""", cls="ecosystem-page"))

# 07 Problems
problem_cards = [
 ("规则缺少维护依据","未见 2023 年 6 月以前原始需求；数据库设计资料未完整反映后续表字段变化。", "首期计租天数案例｜先核实适用范围、例外原因、可复现合同样本"),
 ("局部改动影响难判断","核对到账、合同、收款计划和多入口。自动匹配能查子合同，手动匹配或手工核销仍可能范围不同。", "代付人核销｜不能只验证提出需求的页面"),
 ("自动化回归资产不足","测试主要依靠人工，缺少完整自动化、覆盖率和可重复回归集。低频合同变更、跨期冲正难自然遇到。", "先保留能判断结果对错的样本"),
 ("异常与人工处理相互牵连","一次上游中断会引出多项下游告警，逐笔处理可能遗漏同一原因影响的其他记录。", "部分人员每周 15—20 工时用于运维支持"),
]
SLIDES.append(page(7,"第一章","1.3 主要问题与影响","风险、案例与处理顺序","交接前排除阻断项，长期问题结合版本逐步改进。", '<div class="problem-grid">' + ''.join(f'<section class="problem-card"><span>0{i+1}</span><h3>{t}</h3><p>{d}</p><em>{e}</em></section>' for i,(t,d,e) in enumerate(problem_cards)) + '</div><div class="priority-bar"><section><b>交接前优先处理</b><span>资金处理结果无法查明</span><span>重要任务无人接续</span><span>生产版本缺少可用维护路径</span></section><section><b>结合版本持续改进</b><span>已有稳定替代方法的重复查询</span><span>批次耗时</span><span>代码整理</span></section></div>', cls="problem-page"))

# 08 Goals
SLIDES.append(page(8,"第一章","1.4 承接目标与实施原则","责任边界与接管验收方式","6 月用一项实际需求和一个典型异常说明接管结果。", """
<div class="boundary"><div class="keep"><h3>保持不变</h3><span>业务审批权限</span><span>会计判断</span><span>资金操作</span><span>数据管理职责</span></div><div class="change"><h3>本次调整</h3><b>应用软件开发与运维服务</b><small>不更换整套系统 · 不重做历史业务 · 不全面迁移生产环境</small></div></div>
<div class="acceptance-grid">
  <section><h3>实际需求验收</h3><div class="flow"><span>当前投产版本定位</span><i>›</i><span>受控构建</span><i>›</i><span>完成测试</span><i>›</i><span>说明发布</span><i>›</i><span>说明恢复</span></div></section>
  <section><h3>典型异常验收</h3><div class="flow"><span>依据运行记录</span><i>›</i><span>分清已处理范围</span><i>›</i><span>明确可继续功能</span><i>›</i><span>列明暂缓操作</span><i>›</i><span>组织恢复核查</span></div></section>
</div>
<div class="asset-chain"><div><b>已验证合同样本</b><i>→</i><span>业务回归与信创对照</span></div><div><b>实际运行记录</b><i>→</i><span>调度优化依据</span></div><div><b>稳定接口边界</b><i>→</i><span>后续服务改造</span></div><div><b>实施前后结果</b><i>→</i><span>判断投入方向</span></div></div>
""", cls="goals"))

# 09 Handover
t1 = table(["服务对象","我方接续内容","形成的维护依据"],[
 ["在用软件","从运行版本核对源代码、构建条件、关键配置与依赖","按应用可查的版本关系及重建说明"],
 ["正在办理的事项","逐项核实现状、已采取动作、剩余依赖和接替岗位","原编号下的进度、联系人与下次检查安排"],
 ["关键业务规则","核实规则来源、适用版本、计算入口和历史例外","可重现的业务样本和对应知识条目"],
 ["运行支持","接续告警、例行作业、故障处置及必要协查路径","主备岗位、恢复方法与待观察事项"],
],"handover-table")
SLIDES.append(page(9,"第二章","2.1 项目过渡与交接服务","从运行程序和正在办理的事项两方面接收","过渡期投入用于接续职责、核实软件资产和验证维护能力。", f"""
<div class="two-col wide-right">{t1}<section class="card"><h3>岗位接续规则</h3>{ul(["原有维护功能保留原责任人员和有效记录，并补充备份岗位。","多人共同维护的功能查清三件事：谁解释公共程序、谁判断变更影响、谁执行生产操作。","预计离场岗位由接收人员跟随真实事项，在共同工作期完成一次独立复现。","正在办理事项包含未投产需求、近期补丁、未关闭事件、外部待查结果和已安排未执行的生产操作。"],"check")}</section></div>
""", cls="dense"))

# 10 Requirement and development
SLIDES.append(page(10,"第二章","2.2—2.3 产品与开发承接","从需求判断到应用、接口与专项改进","需求、共用程序、接口和专项依赖在同一工作流中管理。", """
<div class="two-lane">
  <section class="lane"><h3><b>产品支持与需求管理</b></h3>
    <div class="lane-flow">"""+flow(["保留原单号与背景","复现","区分缺陷 / 参数 / 操作 / 规则","形成范围说明"])+"""</div>
    <div class="case-box"><b>重签后调整利率生效日</b><span>明确适用项目、重签条款与执行起点；研发核对合同变更、租金重算、通知书取值；测试选择应变化合同和不变化的对照合同。</span></div>
    <div class="mini-grid"><div><b>跨系统需求</b><span>核心字段、触发事件、预期反馈先行；可本系统验证的工作与必须联调的工作分开排期。</span></div><div><b>未决需求</b><span>保留不同方案对功能、工作量和既有数据的影响；调整后标明版本差异及旧开发成果能否复用。</span></div></div>
  </section>
  <section class="lane dev"><h3><b>应用开发与接口</b></h3>
    """+ul(["覆盖页面、业务逻辑、审批流程、计算规则、数据访问、批处理、报表和接口适配。","合同、核销等共用程序同步检查其他调用功能；历史分支保留依据与回归样本。"])+"""
    <div class="case-box hot"><b>新资产系统对接</b><span>核对合同、租赁物、抵质押物的关联。先查清已推送对象、人工补充变更和核心侧无法查明反馈，再完善字段转换、状态更新、异常记录与补发控制。</span></div>
    """+flow(["合同多车辆","只变更一辆","核对合同标识 / 车辆标识 / 变更时间","目标端验证其余车辆未被覆盖"])+"""
    <div class="alert-line">接口返回成功不等于目标端完成；网络中断未取得反馈时，先查原请求处理结果，再决定是否补发。</div>
  </section>
</div>
<div class="bottom-band compact"><b>专项依赖单列</b><span>基础设施扩容、外部系统内部改造、产品许可、新平台服务</span><i>→</i><span>优先复用已有接口、样本和工具，避免重复投入</span></div>
""", cls="two-lane-page"))

# 11 Test release
SLIDES.append(page(11,"第二章","2.4 测试验证与版本交付","测试覆盖、版本资料与生产验证","测试范围由本次实际修改决定，交付说明保留未验证条件。", """
<div class="three-col">
  <section class="card"><h3>测试对象与预期来源</h3>"""+ul(["新增功能验证正常办理和必要异常提示。","缺陷修复保留原复现条件。","共用程序改动增加关联模块回归。","金额、日期和状态变化列明预期值来源。","测试资料记录用例、执行结果、缺陷复测和未验证部分。"],"check")+"""</section>
  <section class="card"><h3>外部环境受限的四类核心验证</h3><div class="state-grid"><b>正常</b><b>超时</b><b>拒绝</b><b>重复返回</b></div><p>只完成模拟测试的功能，交付说明保留未验证的外部条件，模拟结论与真实联合验证分别记录。</p></section>
  <section class="card"><h3>每个版本的交付包</h3><div class="package"><span>程序包</span><span>配置差异</span><span>数据库脚本</span><span>操作顺序</span><span>验证说明</span><span>恢复说明</span></div></section>
</div>
<div class="release-check"><b>生产发布后</b><span>实际版本 vs 目标版本</span><span>首笔代表性业务</span><span>相关后台任务</span><span>跨日观察时点与跟踪人员</span></div>
<div class="callout"><b>发布当天未触发的跨日内容</b><span>继续保留在观察记录中，不因部署完成而自动关闭。</span></div>
""", cls="dense"))

# 12 Operations
SLIDES.append(page(12,"第二章","2.5 应用运维与生产保障","日常支持、财务接口与外部协查","运行检查同时关注“服务在线”和“当天应完成的结果是否形成”。", """
<div class="ops-wheel">
  <section><h3>运行支持</h3>"""+pills(["应用可用性","调度执行","接口处理","文件访问","报表生成","用户咨询"])+"""<p>业务已受影响时先说明：涉及岗位和单据、可继续使用的功能、应暂缓的操作。</p></section>
  <section><h3>财务与资金相关接口</h3><div class="interface-rule"><b>到账数据</b><span>接收或获取已提供数据 → 核心侧核销与对账</span></div><div class="interface-rule"><b>差异依据</b><span>到账标识 · 收款计划 · 核销记录</span></div><div class="interface-rule warn"><b>另行开发验证</b><span>应收款标识、结清与逾期提醒，不与银行到账或资产推送混同</span></div></section>
  <section><h3>异常数据与外部协查</h3>"""+ul(["先保留版本、处理时间、原始关联关系，分析可能影响范围。","软件缺陷安排修复回归；已产生业务结果需给出影响清单、处理办法与核对方式。","历史影响单独追踪，不随程序修复自动结项。","平台问题提供调用时间、请求标识、程序状态和脱敏错误信息。","外部恢复后验证应用功能、待处理事项并反馈原受理岗位。"],"check")+"""</section>
</div>
""", cls="ops-page"))

# 13 Knowledge/training/specialties
t2 = table(["专项","核心侧承担的工作","成果判断"],[['报表统一','维护帆软；以 ABI 承接存量迁移与新增报表；整理共用指标和权限','逐张保留处置结论，迁移报表有比对与切换依据'],['资产接口','完善合同与资产关联、增量推送、回执识别及异常跟踪','区分核心侧完成、联合验证和生产启用'],['信创配套改造','定位目标环境兼容差异，调整程序、组件和数据访问方式','提供适配范围、差异说明、复验与恢复结果'],['架构优化与渐进式重构','整理共用规则，验证局部重构与独立部署条件','对照业务结果、发布范围和恢复方式'],['智能体承接与业务应用','接续火山引擎侧开发运维；按需接入智能辅助','能复现已有流程；新场景有样本、核验结果和原入口']],'')
SLIDES.append(page(13,"第二章","2.6 知识、培训与持续改进","知识使用、能力训练与五类专项协同","专项与日常服务共用发布和运行保障安排。", f"""
<div class="two-col wide-right">
  <section class="card"><h3>一套知识，四类岗位</h3><div class="roles"><span><b>业务</b>按办理事项查规则</span><span><b>研发</b>按功能定位程序和依赖</span><span><b>测试</b>取得已核实输入与预期</span><span><b>运维</b>按异常查处理记录</span></div><p class="note">不同岗位通过统一功能编号查看权限范围内的资料。</p><div class="training"><b>业务培训</b><span>入口变化 · 办理条件 · 常见提示 · 异常反馈时需保留的信息</span><b>维护培训</b><span>备份岗位独立操作，原主责复核，敏感样本受控</span></div><div class="repeat-loop">重复问题 → 汇总触发条件与人工量 → 程序修复 / 提示调整 / 参数规范 / 培训 → 跟踪再次发生</div></section>
  {t2}
</div>
""", cls="dense knowledge-specialty"))

# 14 Transition stages
stage_data = [
 ("01","系统摸底与交接准备","系统功能、程序、工程、环境、接口、调度、在建需求与遗留问题形成基础清单。优先识别经验依赖高、业务影响大、实现复杂模块。"),
 ("02","联合工作与知识转移","承接人员参与真实需求、开发、排查、发布和运维。围绕租金、合同变更、核销、罚息开展讲解，理解正常逻辑和特殊处理。"),
 ("03","独立操作与交叉验证","依据资料、运行记录独立复现场景、定位程序、修改功能、测试和异常处置。原维护人员补充，多岗位交叉检查，缺口补正后重验。"),
 ("04","责任切换与运行观察","按实际范围切换职责。核查在办需求、未完成测试、上线计划、未关闭问题和在跑任务，首次独立处理事项重点跟踪。"),
]
SLIDES.append(page(14,"第三章","3.1 过渡期业务连续性与交接保障","四阶段交接与并行工作原则","运行业务、在建版本和岗位调整共用一份维护清单。", '<div class="stage-rail">' + ''.join(f'<details class="stage-card"><summary><b>{num}</b><h3>{t}</h3><i>展开</i></summary><p>{d}</p></details>' for num,t,d in stage_data) + '</div><div class="transition-principles"><div><b>稳定优先</b><span>具备稳定条件的模块保持原方式，在真实工作中验证独立维护。</span></div><div><b>变更隔离</b><span>人员调整、系统交接与重大技术改造不同时叠加。</span></div><div><b>结果对照</b><span>核心计算和交易状态改造先取得现行结果，再安排切换。</span></div><div><b>职责不按单位划界</b><span>按实际维护范围交接，公共程序、规则、接口和任务逐一明确。</span></div></div>', cls="stages"))

# 15 continuity 3 lines
SLIDES.append(page(15,"第三章","3.1.2 关键业务连续性","业务、任务、版本与异常三条保障线","既保系统运行，也保问题有人处理、需求持续推进、历史结果可以解释。", """
<div class="continuity-grid">
  <section><header><b>A</b><h3>业务窗口</h3></header><div class="calendar-strip"><span>集中收租</span><span>日终</span><span>月末核算</span><span>重要出报</span></div>"""+ul(["梳理审批、签约、测算、放款、核销、调息、罚息、核算和监管报送的运行条件、入口、依赖、时点和异常影响。","关键窗口提前核查程序、任务、接口和环境。","控制非必要程序、库表和集中发布变更。"] )+"""</section>
  <section><header><b>B</b><h3>后台任务与接口</h3></header>"""+ul(["掌握处理对象、执行条件、正常完成标志、异常判断和恢复限制。","运行中断不等于全部未生效：部分流水可能已匹配、部分合同已核销。","结合日志、业务单据、批次和程序记录确认已处理与未处理范围。","财务接口保留原请求与反馈，先查原处理结果，避免重复发起。"] )+"""</section>
  <section><header><b>C</b><h3>版本与生产异常</h3></header>"""+ul(["保留原编号、背景、设计、分支、测试与发布范围。","临时补丁核查是否同步到后续开发版本，防止发布覆盖。","过渡期新增需求、修改和变更同步记入交接记录。","异常明确技术负责人和授权执行人；程序恢复后仍核对资金、合同状态和外部反馈。"],"check")+"""</section>
</div>
<div class="bottom-band"><b>共同底线</b><span>仍可办理的业务继续</span><i>·</i><span>可能重复或扩散的操作先限制影响</span><i>·</i><span>外部服务恢复后核对存量待办</span><i>·</i><span>程序恢复与业务恢复分别判断</span></div>
""", cls="continuity"))

# 16 Rent and writeoff knowledge
rent_rules = ["不同计算方案的适用条件与依据","期限、起租日、支付频率与期次","固定利率、浮动利率与调息","不规则租金计划和特殊安排","金额精度、舍入与尾差","变更、调息、提前结清影响","试算、正式制表、后台批算关联","历史计划与当前有效计划识别"]
write_rules = ["到账与客户、合同、计划的匹配","自动核销、手动匹配、手工核销条件","代付人与主合同、子合同关系","部分收款、多笔收款、应收分配","外币、手续费、同日同额流水","预收款、押金冲抵及相关款项","核销撤销、红冲和单据状态","异常、重复反馈与不一致排查"]
SLIDES.append(page(16,"第三章","3.1.3 知识沉淀","首批核心专题：租金表与收款核销","同一知识结构：业务依据、程序入口、数据关系、测试样本、异常排查。", f"""
<div class="knowledge-head"><div><b>知识库目标</b><span>让产品、研发、测试、运维通过同一功能编号找到各自权限内、可支撑实际工作的依据。</span></div><div class="kb-schema">"""+pills(["业务依据","程序入口","数据关系","测试案例","运维经验"])+"""</div></div>
<div class="knowledge-two">
  <section class="topic rent"><header><span>专题 01</span><h3>租金表</h3><small>连接报价、签约、收款、调息和核算</small></header><div class="rule-list">"""+''.join(f'<div><b>{i+1:02d}</b><span>{x}</span></div>' for i,x in enumerate(rent_rules))+"""</div><div class="sample-box"><b>复杂计算样本</b><span>保留输入、规则、关键过程、逐期结果和相关程序位置</span></div></section>
  <section class="topic writeoff"><header><span>专题 02</span><h3>收款核销</h3><small>到账、合同、计划与业务单据的状态变化</small></header><div class="rule-list">"""+''.join(f'<div><b>{i+1:02d}</b><span>{x}</span></div>' for i,x in enumerate(write_rules))+"""</div><div class="entry-flow">"""+flow(["自动核销","手动匹配","手工核销"])+"""<span>分别记录候选范围、历史特殊依据；未来优化不与当前生产规则混淆。</span></div></section>
</div>
""", cls="knowledge-two-page"))

# 17 Penalty and cross scenario
penalty = ["逾期认定与罚息适用条件","计算基数及适用利率依据","起息日、截止日与宽限条件","部分收款后的剩余应收处理","跨期、多段及历史期间计算","撤销、红冲、合同变更影响","罚息预测、实际计算与调度关系","历史结果核查与异常排查"]
SLIDES.append(page(17,"第三章","3.1.3 知识沉淀","罚息专题与跨模块业务场景","不以单一历史结果推定全部合同，差异要记录适用范围和生效条件。", f"""
<div class="two-col"><section class="card penalty-rules"><h3>罚息知识清单</h3><div class="rule-grid">"""+''.join(f'<span><b>{i+1:02d}</b>{x}</span>' for i,x in enumerate(penalty))+"""</div></section><section class="card scenario-card"><h3>一条脱敏合同贯穿三类专题</h3><div class="scenario-line"><div><b>1</b><span>利率调整</span></div><i>→</i><div><b>2</b><span>重算后续租金</span></div><i>→</i><div><b>3</b><span>部分收款核销</span></div><i>→</i><div><b>4</b><span>剩余应收</span></div><i>→</i><div><b>5</b><span>罚息条件</span></div><i>→</i><div><b>6</b><span>撤销 / 冲正</span></div></div><p>依次核实：调息生效期次 · 新旧计划关系 · 收款对应应收项目 · 部分核销余额 · 罚息条件 · 冲正后的变化范围。</p></section></div>
<div class="bottom-band"><b>场景成果</b><span>业务依据</span><span>程序入口</span><span>关键数据关系</span><span>处理结果</span><span>异常排查方法</span><i>→</i><span>产品评影响 · 研发定位 · 测试回归 · 运维排障</span></div>
""", cls="penalty-page"))

# 18 handover categories and verification
t3 = table(["交接类别","重点内容","核查与验证"],[['业务功能','用途、流程、条件、特殊规则、历史差异','解释业务处理和特殊场景'],['程序代码','工程、核心实现、公共组件、调用、版本分支','独立定位、分析影响、完成构建'],['数据关系','核心表、字段、关联、状态变化','解释数据来源与流转'],['外部接口','调用、报文、返回、异常、联调','识别异常、判断结果、组织协查'],['调度任务','时间、范围、依赖、结果、恢复限制','判断状态与恢复条件'],['部署运行','部署、配置、依赖、发布、恢复','受控环境部署验证恢复'],['历史问题','故障、缺陷、特殊处理、临时措施','识别同类问题与适用性'],['在建事项','背景、开发、测试、未决问题、发布计划','继续完成后续交付'],['智能体应用','流程、提示词、模型、知识库、接口、权限','脱敏复现、定位异常、恢复版本']],'nine-table')
verify = ["业务规则","功能修改","测试回归","接口异常","调度异常","版本发布","生产问题分析"]
SLIDES.append(page(18,"第三章","3.1.4 资料覆盖与独立验证","九类交接对象与七类能力证据","覆盖程度以实际维护对象为准，不以文档数量判断交接质量。", f"""
<div class="two-col wide-left">{t3}<section class="card verify-panel"><h3>独立维护能力验证</h3><div class="radar-wrap"><div id="chartRadar" class="chart"></div></div><div class="verify-tags">"""+pills(verify)+"""</div>"""+ul(["产品核对规则与边界，研发从程序反查资料，测试依据历史预期，测试运维核对版本、配置与恢复。","公共功能由相关模块共同检查。","验证优先在开发、测试或受控环境开展；生产场景采用脱敏案例、运行记录和演练。","模拟外部系统的证明范围与真实联合验证分别记录。"] )+"""</section></div>
<div class="coverage-levels"><span>可独立使用</span><span>部分覆盖</span><span>未覆盖</span><span>待验证</span></div>
""", cls="handover-grid-page", chart="radar"))

# 19 Switch and observation
SLIDES.append(page(19,"第三章","3.1.5 维护责任切换","切换门禁与首次运行观察","能用文件、程序、样本和授权证明具备独立维护能力。", """
<div class="gate-grid">
  <div><b>01</b><span>运行程序与源代码、发布版本、环境配置关系明确</span></div><div><b>02</b><span>关键规则和特殊处理具有后续可用依据</span></div><div><b>03</b><span>可独立修改、测试和排查典型问题</span></div><div><b>04</b><span>重要应用、接口、调度明确主责和备份</span></div><div><b>05</b><span>在建需求、遗留问题、近期发布可持续推进</span></div><div><b>06</b><span>关键风险已处理或有经验证的备用保障</span></div>
</div>
<div class="three-col compact-gap">
  <section class="card"><h3>缺口处置</h3>{ul(["关键缺口优先利用原维护人员在窗口内补说明、分析和复验。","人员已离场时通过代码、版本、配置、业务样本和问题记录还原。","无明确依据内容保留差异说明和待核实标记，不把推测作为依据。"],"check")}</section>
  <section class="card"><h3>6 月交付基础</h3>{pills(["交接范围清单","业务与技术知识库","资料覆盖结果","独立验证记录","在建与遗留清单"])}</section>
  <section class="card"><h3>切换后观察</h3>{ul(["首次集中收租、日终、月末、重要出报、独立发布重点跟踪。","尚未到执行时点的季度性、年度性任务保留验证依据，首次实际运行复核。","新需求、优化和异常同步更新规则、程序、案例与经验。"],"check")}</section>
</div>
""", cls="switch-page"))

# 20 Daily ops + events
t5 = table(["运行现象","首先查明","后续处置依据"],[['任务显示成功但结果不完整','业务日期、实际对象、异常明细、下游读取时点','区分条件排除、局部失败与取数过早'],['多个作业同时变慢','任务时间、数据库等待、连接占用、外部耗时','资源冲突错峰或分批；前置缺失调整依赖'],['外部回执迟到','用业务单号和原请求核实目标端受理','确认原处理后再补取反馈或按授权重发'],['文件已生成但无法查看','附件索引、合同版本、访问权限、存储路径','恢复正确关联和授权，不重复签署或生成原件']],'')
SLIDES.append(page(20,"第三章","3.2 日常开发与应用运维","以业务事项为线索的巡检与事件恢复","程序恢复、事项办结和业务结果恢复分别判断。", f"""
<div class="two-col wide-left">{t5}<section class="card"><h3>两个典型判断</h3><div class="case-box"><b>租金通知书金额与页面不一致</b><span>先查两者引用的计划版本和生成时间。文件早于调息生效，核实是否需更新；同版本取值仍不同再进入缺陷排查。</span></div><div class="case-box hot"><b>报表取数早于计提完成</b><span>两个任务都显示成功，报表仍可能缺数。先调整前置依赖；单纯推迟几分钟无法应对月末处理量变化。</span></div></section></div>
<div class="event-flow"><section><b>发现</b><span>时间 · 业务现象 · 单据标识</span></section><i>→</i><section><b>限制影响</b><span>防重复单据、重复外部操作、错误结果向下传递</span></section><i>→</i><section><b>恢复</b><span>程序可用与原事项办结分别判断</span></section><i>→</i><section><b>接续</b><span>已执行动作 · 待定结果 · 复查时点 · 禁止重复操作</span></section></div>
<div class="callout"><b>电子签署恢复案例</b><span>服务恢复后，已完成签署但未返回文件的合同仍需逐笔核查。原请求有有效结果的优先恢复文件与关联；状态未明继续追踪，不要求用户重新签署来验证服务。</span></div>
""", cls="daily-ops-page"))

# 21 branch release test
t6 = table(["变更对象","重点验证","保留依据"],[['合同与租金计划','生效日前后、已履行期次、不规则期间、精度','同合同新旧计划逐期差异及原因'],['流程与权限','暂存、提交、退回重提、代理审批、无权限','流转节点、记录时点、允许岗位'],['接口与批次','超时、重复反馈、部分成功、跨日、中断续办','原请求、批次明细、最终状态与下游结果'],['报表与导出','同一时点明细、汇总、机构权限、导出内容','数据范围、参数、版本、差异结论']],'test-mini')
SLIDES.append(page(21,"第三章","3.2.3—3.2.4 编码、分支、发布与测试","从需求分支到生产验证的一条交付链","主分支受保护，同一制品贯穿测试环境，外部生效结果不随程序版本撤销。", f"""
<div class="delivery-chain">
  <section class="branch-panel"><h3>分支与环境</h3><div class="branch-tree"><span class="master">master 正式基线</span><span class="dev">dev 开发集成</span><span class="feature">feature/* 按需求</span><span class="release">release/* 本批候选</span><span class="env">sit → uat → pre</span><span class="bugfix">bugfix/* 合回版本并同步 dev</span><span class="hotfix">hotfix/* 从投产标签独立发布</span></div><p>公共分支禁止直接推送和改写历史；分支合并、正式标签、生产发布分别授权。</p></section>
  <section class="release-panel"><h3>制品与发布</h3>"""+flow(["同一变更清单","候选提交","构建并记录校验值","sit / uat / pre 同制品","按已验证标识部署","分层验证"])+"""<p>项目/技术经理安排窗口和依赖；环境参数独立；前后端联合发布保留旧浏览器资源兼容；新任务入口启用前确认旧实例停止领取。</p></section>
</div>
<div class="review-grid"><div><b>编码</b><span>金额单位、精度、舍入时点；业务生效日与执行日分开</span></div><div><b>库表</b><span>建台账、脚本随评审、执行顺序、旧版兼容、恢复条件；大表另评估</span></div><div><b>评审</b><span>原单号与范围；产品核规则、测试比样本、技术经理核冲突与回归</span></div><div><b>上线后</b><span>程序配置、功能、业务规则分层验证；回退前检查旧版能否读取新数据</span></div></div>
<div class="two-col compact test-row">{t6}<section class="card test-case"><h3>接管初期从最难判断结果的业务开始</h3><p><b>历史结果不等于正确标准。</b>正常、边界、历史异常样本需记录输入、有效规则、计划版本和预期明细；与规则不一致时列为待查。</p><p><b>同日同额美元流水：</b>保留两笔来源标识，分别检查候选流水、手续费、分配和未核余额，并追溯押金冲抵与红冲关联。</p><p>优先将输入输出稳定的规则、接口处理和复发缺陷转自动化；外部平台场景保留人工联调和业务复核。</p></section></div>
""".replace("{t6}", t6), cls="delivery-page"))

# 22 Quality security
SLIDES.append(page(22,"第三章","3.3 质量保障与安全合规","版本质量门禁与全链路安全控制","质量覆盖接收、变更和运行三个阶段，安全覆盖人员、数据和生产操作。", """
<div class="shield-grid">
  <section class="shield quality"><header><b>Q</b><h3>版本质量</h3></header>"""+ul(["研发说明变更与自测，测试独立说明已验证和存疑内容。","金额差异无依据、脚本适用范围不清、核心交易缺恢复办法时暂缓发布。","SonarQube 建立重复代码、复杂度、可维护性基线；结合组件许可证和调用关系排序。","先治理本次新增问题；高频共用长方法先补样本和调用说明，再拆分。","投产后按同一单号记录表现；首个调息日、出报周期和重复问题触发用例修订。"] )+"""</section>
  <section class="shield security"><header><b>S</b><h3>人员、数据与生产操作</h3></header>"""+ul(["岗位权限以实际工作为限；接收与退出权限分开核查，账号、口令、个人凭据不随资料移交。","开发、测试、生产按安全边界使用；构造或批准脱敏样本保留业务对应关系。","客户身份、账户、征信报告、批复原件、签署文件不进入通用案例库。","生产操作绑定授权、执行人、版本、影响范围和复核；批量对象范围不符即停止扩大，保留已完成记录并重评。","报表查询、导出、订阅分别验证权限；模型、模板、脚本纳入版本管理。","未经授权不向外部模型发送源代码、客户资料、批复原件；智能体按当前用户、岗位和对象校验。"],"check")+"""</section>
</div>
<div class="bottom-band"><b>安全底线</b><span>最小权限</span><i>·</i><span>脱敏使用</span><i>·</i><span>授权操作</span><i>·</i><span>复核留痕</span><i>·</i><span>版本可追</span></div>
""", cls="security-page"))

# 23 Architecture
SLIDES.append(page(23,"第三章","3.4 目标架构与渐进改造","目标逻辑架构与软件边界","先把相同名称背后的业务含义解释清楚，再决定服务边界。", """
<div class="arch-layers">
  <div class="arch-side"><h3>现有成熟能力</h3><span>服务注册</span><span>配置管理</span><span>工作流</span><span>异步处理</span></div>
  <div class="arch-main"><section><h4>业务能力层</h4>"""+pills(["客户与项目","合同与租金","收款与核算","租后与资产"])+"""</section><section><h4>领域规则与状态</h4><div class="domain-grid"><b>客户与项目</b><span>项目版本 · 审批条件</span><b>合同与租金</b><span>计租条件 · 调息期次</span><b>收款与核算</b><span>分配 · 核销 · 冲正</span><b>租后与资产</b><span>关联对象 · 变更事件</span></div></section><section><h4>公共服务与接口</h4>"""+pills(["通道接入","请求关联","文件消息","任务执行"])+"""</section><section><h4>数据与运行基础</h4>"""+pills(["核心业务库","只读视图","任务调度","监控告警"])+"""</section></div>
  <div class="arch-side right"><h3>演进方向</h3><span>职责清晰</span><span>故障隔离</span><span>独立构建</span><span>按需扩容</span><span>独立恢复</span></div>
</div>
<div class="callout ddd"><b>“结清”的多重含义</b><span>合同管理中可能指提前结清审批完成；收款处理关注是否分配完毕；资金接口还要判断外部标识是否更新。必须在一次处理中共同生效的更新，先保留在同一事务范围。</span></div>
""", cls="architecture-page"))

# 24 Responsibilities and rent refactor
t7 = table(["软件职责","集中维护","对外结果"],[['客户与项目','客户引用、参与方、尽调、审批条件和流程状态','可供签约使用的项目版本及生效条件'],['合同与租金','合同版本、计租条件、调息生效期、租金计划','明确适用期间的有效计划和试算结果'],['收款与核算','款项分配、核销冲正、计息、罚息、计提','已核金额、未清范围、可追溯明细'],['租后与资产','租赁物关联、登记、租后、风险、资产变更','资产变更事件、有效对象、外协依据'],['接口与公共服务','接入、请求关联、文件、消息、任务','传送、接收、异常状态；业务生效由规则判定']],'')
SLIDES.append(page(24,"第三章","3.4.1—3.4.2 软件边界与租金计算","软件职责与利率重定价局部重构","一处维护计算规则，保留审批、生效和历史合同差异。", f"""
<div class="two-col wide-left">{t7}<section class="card refactor"><h3>四个入口，一套可验证计算</h3>"""+pills(["报价试算","正式制表","合同变更","批量调息"])+"""<div class="compare-fields"><span>所取利率</span><span>业务日期</span><span>适用期次</span><span>舍入位置</span><span>计划保存</span></div><div class="compare-grid"><b>逐期对照</b><span>本金 · 利息 · 起止日 · 剩余金额</span><b>差异归因</b><span>获准规则调整 · 既有缺陷修正 · 适配差异</span><b>对照程序限制</b><span>只产生比较结果；不写有效计划，不触发收款、征信和外部通知</span></div><p class="note">试算可重复生成；正式计划还需核实合同版本和已履行期次。</p></section></div>
""", cls="dense"))

# 25 Microservice and asset/report arch
SLIDES.append(page(25,"第三章","3.4.3—3.4.4 微服务与专项架构","演进路径、资产出口与报表模块","具备独立价值和维护条件的能力先服务化，报表迁移不必等待交易拆分。", """
<div class="evolution"><span>应用内清晰模块</span><i>→</i><span>独立构建与验证</span><i>→</i><span>独立部署与运行</span><i>→</i><span>按边界扩大试点</span></div>
<div class="three-col arch-cards">
  <section class="card"><h3>首批试点：非阻断提醒</h3><p>原模块决定何时提醒、提醒谁；通知服务负责接收、发送和反馈。通道短时不可用时保留待发送状态，主业务继续。</p><div class="checks"><b>试点验证</b><span>旧调用方使用新服务</span><span>服务短时不可用</span><span>同一消息重复送达</span><span>服务单独回退</span><span>不重新发布核心应用即可完成实际变更</span></div><p class="warn-text">需共同写同一批表、同时发布和恢复的功能优先保留模块化。</p></section>
  <section class="card"><h3>资产稳定出口</h3>"""+ul(["合同生效或资产变更后明确对象和有效版本。","保留请求、反馈和待查记录。","多标的物分批反馈时按对象核实。","旧回执晚于新回执不得覆盖后续变更。","接口适配是否独立部署按联调频次、故障隔离和维护成本决定。"],"check")+"""</section>
  <section class="card"><h3>ABI 报表模块</h3>"""+ul(["统一入口、统一部署、统一运行、统一运维。","公共指标在语义层定义；合同和资金规则仍由核心维护。","只读账号或视图控制访问范围。","并发限制、错峰、数据准备或独立查询资源另行验证对在线交易影响。","可在现有框架推进，不等待核心交易服务拆分。"],"check")+"""</section>
</div>
""", cls="micro-page"))

# 26 Xinchuang and optimization
t8 = table(["适配对象","重点核实","代表场景"],[['处理器与操作系统','架构、运行时、本地库、字体、文件路径、时间','启动、合同文件、跨日任务'],['数据库与驱动','金额精度、日期、空值、排序分页、序列、事务、批量写','重算、同日同额匹配、冲销、日终计提'],['中间件与调度','连接复用、事务边界、消息确认、任务归属、会话、节点重启','批次中断、消息迟到、节点切换、重复请求'],['浏览器与终端','脚本、控件、签署、上传下载、预览、打印','审批、上上签、套打、报表导出'],['报表与外围','ABI 连接、模板字体、调度订阅、文件挂载、接口','同日期出报、权限差异、文件可读性']],'')
SLIDES.append(page(26,"第三章","3.5 信创适配与配套重构","五层适配与受限资源优化","先确认目标环境能否运行且结果一致，再决定兼容调整与局部改造。", f"""
<div class="two-col wide-left">{t8}<section class="card resource"><h3>资源约束下的优化顺序</h3><div class="resource-metrics"><span>查询耗时</span><span>等待</span><span>连接占用</span><span>内存峰值</span><span>批次完成点</span></div>"""+ul(["集中调息、日终计提、批量导出和在线办理同时发生时识别主要限制。","大量合同逐笔查询改为按稳定业务键分批；长外部调用核查能否移出事务。","大报表分段生成、限制并行任务数量。","分批保护同一合同共同生效的操作，识别中断前已完成范围。","软件调整仍不足时提出容量和部署建议，不长期延后任务维持运行。"],"check")+"""</section></div>
<div class="callout"><b>典型兼容风险</b><span>查询能执行不代表结果一致。排序条件不足时，同日同额收款先后顺序可能改变，核验必须保留原业务标识和明细。</span></div>
""", cls="dense xinchuang-page"))

# 27 Migration validate
SLIDES.append(page(27,"第三章","3.5.3 迁移验证、切换与恢复","三个可比版本与两类恢复路径","没有解释的金额差异、不可用组件或未验证恢复路径时，继续沿用既有运行方式。", """
<div class="version-compare"><section><b>原环境稳定版</b><span>业务结果与性能参照</span></section><section class="target"><b>目标环境适配版</b><span>只含迁移所需兼容调整</span></section><section class="refactor"><b>局部重构版</b><span>同目标环境验证资源与维护收益</span></section></div>
<div class="migration-grid">
  <div><h3>同一输入比较</h3>"""+pills(["相同业务日期","相同合同组合","相同输入规模"])+"""<p>分别记录结果、资源和性能差异。</p></div>
  <div><h3>演练范围</h3>"""+pills(["部署","配置切换","数据核对","任务启停","外部连接"])+"""<p>新旧并存时明确哪一侧可写入和对外发送。</p></div>
  <div><h3>恢复决策</h3><div class="decision"><b>尚未产生新交易</b><span>按验证过的回退步骤恢复</span><b>已产生新交易</b><span>先查明新增结果与关联记录，防止简单切回遗漏</span></div></div>
</div>
<div class="bottom-band"><b>生产迁移</b><span>另选业务影响可控窗口</span><i>→</i><span>已验证局部优化可独立版本交付</span><i>→</i><span>无需绑定全部环境切换</span></div>
""", cls="migration-page"))

# 28 Report current + target architecture
report_goals = [("统一模块","ABI 以模块化方式融入核心，形成核心业务系统内统一报表模块"),("平稳承接","ABI 承接帆软，存量全部迁移；本期不做核心系统大规模重构"),("统一数据","主题表、维表、指标构成语义层，报表统一从语义层取数"),("统一规范","目录、命名、模板样式、权限、发布、变更、下线统一"),("平滑迁移","分类处置、逐张验证、并行切换，不影响业务"),("信创适配","完成国产数据库、中间件、浏览器环境验证")]
SLIDES.append(page(28,"第三章","3.6 报表模块统一方案","从帆软存量资产到统一报表模块","报表是监管、经营、财务和租后数据服务的主要出口。", '<div class="report-arch"><section class="stock"><h3>现状资产</h3><b>帆软 FineReport</b><span>模板 · 取数逻辑 · 发布安排</span><p>第一季度盘点数量、分布、频率、依赖，形成报表资产清册</p></section><i>→</i><section class="semantic"><h3>统一语义层</h3><b>主题表 · 维表 · 指标</b><span>公共口径一次定义，多张报表引用</span><p>通过只读账号或视图访问核心库</p></section><i>→</i><section class="module"><h3>核心系统内 ABI 模块</h3><div>'+''.join(f'<span>{x}</span>' for x in ['页面浏览','导出打印','订阅推送','看板展现'])+'</div><p>统一部署 · 统一运行 · 统一运维</p></section></div><div class="goal-grid">'+''.join(f'<div><b>{i+1:02d} {t}</b><span>{d}</span></div>' for i,(t,d) in enumerate(report_goals))+'</div><div class="bottom-band"><b>负载隔离</b><span>报表查询与在线交易分离</span><i>→</i><span>并发限制 · 错峰调度 · 数据准备 · 独立查询资源</span></div>', cls="report-current-page"))

# 29 ABI capabilities and evidence
cap_design = [("类 Excel 设计器","组件式、多表体、选项卡；工字型 / 田字型 / 上下 / 左右 / 自定义布局；在线分析编辑"),("中国式复杂报表","多级表头、多重浮动、分组汇总、合并单元格、斜线表元；多数据源、区域绑定、单元格计算"),("分析表格","固定、分组、嵌套分组、交叉、同环比、TopN / Top%、预警分析"),("统计图","柱状、线状、饼、仪表盘、雷达、气泡、瀑布、桑基、甘特、词云、地图；支持 ECharts 自定义"),("参数与交互","按钮、下拉、日期、起止日期、勾选、过滤、数据期、时间滑动轴等 20 余种；上钻、下钻、跳转、外链、联动"),("导出与打印","Excel、CSV、PDF、PNG；纯 Web 无插件打印、分栏排版、精准套打"),("脚本扩展","客户端 JS，服务端 Groovy / Java；可定制运算和交互；公共取数口径仍放语义层")]
cap_data = [("多数据源","MySQL、Oracle、SQL Server、DB2；ClickHouse、StarRocks、Doris、Greenplum；达梦、GaussDB、人大金仓、OceanBase、TiDB；Excel、CSV；WebService、RESTful"),("语义层","主题域、主题集、主题表、维表；库表、文件、接口、SQL 创建；虚拟主题表、高速主题表"),("指标","原子、派生、复合指标；血缘、版本、预警"),("整合调度","拖拽 ETL、任务流、定时；增量、清洗、脱敏、加解密、变更检测"),("填报分析展示","Excel / Word 表样导入、在线填报、审核公式、审批流程；Word / WPS 报告、幻灯片报告；敏捷看板、酷屏")]
SLIDES.append(page(29,"第三章","3.6.2 统一报表模块","亿信华辰 ABI 能力体系与实践证据","报表设计、语义建模、权限调度是核心范围，填报、报告和看板按业务分步启用。", '<div class="capability-layout"><nav class="cap-tabs"><button class="active" data-tab="design">报表设计</button><button data-tab="data">数据准备与体验</button><button data-tab="support">安全、运行与信创</button><button data-tab="proof">原厂与实践证据</button></nav><div class="cap-pane active" data-pane="design">'+''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t,d in cap_design)+'<div class="cap-bottom"><b>本期核心范围</b><span>报表设计 · 语义层建模 · 权限与调度</span><b>按需分步启用</b><span>数据填报 · 分析报告 · 可视化看板</span></div></div><div class="cap-pane" data-pane="data">'+''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t,d in cap_data)+'</div><div class="cap-pane" data-pane="support"><div><b>权限与安全</b><span>多租户、机构、用户、角色；按机构和角色配置数据权限；脱敏、水印、日志</span></div><div><b>运行支撑</b><span>定时调度、结果订阅、导出打印；模型、模板、脚本版本管理</span></div><div><b>部署与信创</b><span>云原生、微服务、容器化、多节点无状态、弹性扩展；达梦、GaussDB、人大金仓、OceanBase、TiDB</span></div><div><b>脚本边界</b><span>脚本只做样式、交互和定制运算，不承载公共取数口径；Excel 导入只复用样式</span></div></div><div class="cap-pane" data-pane="proof"><div class="proof-note"><b>亿信华辰 ABI 原厂</b><span>深耕 BI 二十余年，2018 年提出 ABI 概念；具备研发、实施、培训完整团队。</span></div><div class="proof-grid"><div><b>产品完整</b><span>设计、准备、填报、报告、可视化、权限同一体系</span></div><div><b>复杂报表</b><span>类 Excel、多级表头、斜线、套打适配租赁报送</span></div><div><b>迁移方法</b><span>盘点、分类、比对、并行切换、培训与知识转移</span></div></div><div class="case-wall">'+''.join(f'<span>{x}</span>' for x in ['江苏金融租赁','浦银租赁','招商局租赁','南航租赁','民生金融租赁'])+'</div><div id="chartProof" class="chart proof-chart"></div></div></div>', cls="abi-page", chart="proof"))

# 30 Report migration
migration_steps = [("01 报表盘点","按业务域记录名称、用途、来源、取数逻辑、部门、频率、责任人、依赖接口","报表资产清册"),("02 分类处置","直接迁移 / 优化重构 / 合并下线；确定优先级，业务和项目共同确认","报表迁移清单"),("03 语义层建设","主题表、维表、公共指标和计算口径统一","主题表、维表、指标清单"),("04 报表迁移","按原表样复刻；复杂表样可导入 Excel 仅复用样式；取数统一引用语义层","核心系统内报表"),("05 数据比对","新旧并行，按行数、汇总数、抽样明细逐张比对","比对记录与确认单"),("06 切换与回退","分批切换，完整出报周期并行；差异回退旧报表，停用前保留只读备份","切换记录与回退预案")]
SLIDES.append(page(30,"第三章","3.6.3 存量报表承接与迁移","先盘点、再分类、后迁移","监管报送、高频使用和影响面大的报表优先，迁移不中断业务使用。", '<div class="migration-steps">'+''.join(f'<details class="mstep"><summary><b>{a}</b><span>{c}</span></summary><p>{d}</p></details>' for a,c,d in migration_steps)+'</div><div class="special-rules"><div><b>直接迁移</b><span>取数清晰、样式稳定</span></div><div><b>优化重构</b><span>重复取数、口径不一致、性能问题一并梳理</span></div><div><b>合并下线</b><span>长期不用或功能重复，经业务确认</span></div><div><b>特殊样式</b><span>自定义组件或脚本仅处理样式交互，不承载公共口径</span></div></div><div class="callout"><b>并行观察</b><span>至少覆盖一个完整出报周期；口径确认和结果验证由业务部门参与；旧报表只读备份用于回退。</span></div>', cls="report-migration-page"))

# 31 New report and governance
gov = [("归口管理","统一受理、登记、排期，避免多头开发"),("目录与命名","按业务域建目录，统一命名与编号"),("权限管理","按机构、角色配置数据权限，敏感数据脱敏、加水印"),("变更与发布","统一版本管理，保留变更记录和回退方式"),("运行管理","定时调度、结果订阅、异常提醒、性能跟踪"),("生命周期","新建 → 评审 → 发布 → 运行 → 评估 → 下线")]
SLIDES.append(page(31,"第三章","3.6.4—3.6.5 新增报表与治理","新增开发流水线与六项治理机制","在语义层和 ABI 模块上，由重复编码转为复用模型和拖拽设计。", '<div class="two-col"><section class="card new-report"><h3>新增报表八步流程</h3>'+flow(["需求受理","口径确认","数据准备","报表设计","评审","测试","发布","效果评价"])+'<div class="design-rules"><b>复用优先</b><span>已有主题表、维表、指标直接复用；无模型先建语义层</span><b>设计交付</b><span>拖拽设计、模板库、组件库、主题样式；复杂表样导入 Excel</span><b>测试发布</b><span>统一清单数据比对与评审，进入统一发布流程</span><b>自助分析</b><span>授权用户可使用敏捷看板和数据准备</span></div><div class="compare-old-new"><div><b>传统方式</b><span>写 SQL + 写页面，重复编码</span></div><i>→</i><div><b>ABI 方式</b><span>复用模型、拖拽设计，口径与样式统一</span></div></div></section><section class="card governance"><h3>六项治理</h3>'+''.join(f'<div class="gov-row"><b>{i+1:02d} {t}</b><span>{d}</span></div>' for i,(t,d) in enumerate(gov))+'</section></div>', cls="report-gov-page"))

# 32 report rollout and effect
t15 = table(["阶段","主要工作","阶段成果"],[['2027 Q1','ABI 部署、报表盘点、语义层梳理、试点迁移','报表资产清册、试点报表上线'],['2027 Q2','存量批量迁移、比对验证','第一批存量报表完成迁移'],['2027 Q3','新增报表统一开发、推广使用','按统一规范上线、培训交付'],['2027 Q4','全量切换、旧报表下线、效果评价','报表统一完成、效果评价报告']],'')
SLIDES.append(page(32,"第三章","3.6.6—3.6.7 实施安排与预期效果","季度落地节奏与六项可检查收益","Q1 试点依赖实施授权、产品许可、环境和发布窗口。", f"""<div class="two-col wide-left">{t15}<section class="card preconditions"><h3>启动与切换条件</h3>{ul(["条件尚未齐备时，先完成报表清册、口径梳理和受控样本验证，再据实调整上线窗口。","6 月交接同时包含仍在使用的帆软报表和已启用 ABI 报表的维护。","Q4 全量切换按专项进度和逐张核验执行。","低频监管报表如未覆盖必要周期，保留有效出报办法并说明后续停用条件。"],"check")}</section></div>
<div class="benefit-grid"><div><b>业务不中断</b><span>存量逐张迁移与并行切换</span></div><div><b>入口统一</b><span>各类报表收拢到核心系统</span></div><div><b>口径统一</b><span>公共指标一处定义、多处引用</span></div><div><b>效率提升</b><span>模板、拖拽和模型复用缩短交付</span></div><div><b>成本下降</b><span>旧报表与重复报表下线，范围清晰</span></div><div><b>信创基础</b><span>沉淀数据库、浏览器和运行适配</span></div></div>
""", cls="report-effect-page"))

# 33 Core AI scenarios
ai_cases = [
 ("租金表智能试算与方案比较","从已选材料提取金额、起租日、期限、频率和利率。材料只写“按季支付”而首期不足一季时，提示核实首期收租日和计息方式。补齐后调用已有计租程序。", "调整首期收租日前后方案：保留原方案，只改指定条件，逐期列出计息天数、应收金额和尾差；点选差异期次看依据。正式金额由计租程序计算，试算与生效计划分开保存。"),
 ("智能核算与差异分析","针对计提金额变化，按合同和期间调取有效计划、合同变更、核销记录和计提明细。同时有调息和部分收款时，分别列出生效日、计提基数、计息区间并标明单据。", "核对金额取自核心程序；无法解释的差额列为待查项，不据此自动调账，也不替代财务系统记账。"),
 ("批复解析与结构化管理","提取项目主体、额度、期限、担保、放款前提及放款后落实要求，逐项关联原文。新增条款并列显示新旧依据，保留“除非”“不得”等限制表述。", "核实后的字段复用于合同录入和放款核验。批复要求每次放款后补交资料时，按实际批次分别生成待办。"),
 ("智能审批辅助与自动批复","有明确结论的项目按有效模板生成草案，逐项核对决议与文本中的金额、期限和附加条件。标准事项可由规则引擎验条件、流程引擎按权限办理并留存依据。", "材料冲突、条件例外或涉及信用判断转人工。模型生成文字本身不产生审批效力。"),
]
SLIDES.append(page(33,"第三章","3.7.1 业务智能化改造","四个优先场景与人工控制边界","首批选择重复录入多、核对耗时、结果可独立验证的工作。", '<div class="ai-grid">'+''.join(f'<section class="ai-case"><span>0{i+1}</span><h3>{t}</h3><p><b>输入与动作</b>{a}</p><p class="result"><b>输出与控制</b>{b}</p></section>' for i,(t,a,b) in enumerate(ai_cases))+'</div><div class="ai-human-line"><b>人机边界</b><span>模型生成草案</span><i>→</i><span>规则和流程校验</span><i>→</i><span>授权岗位确认</span><i>→</i><span>保留调用版本与依据</span></div>', cls="ai-page"))

# 34 Agents and AI dev
SLIDES.append(page(34,"第三章","3.7.2—3.7.3 智能体与 AI 研发","智能体承接收口与 AI 辅助交付","先复现、再修改、可恢复；把有效检查沉淀为可复用资产。", """
<div class="two-col"><section class="card agent-panel"><h3>火山引擎智能体承接</h3><div class="agent-status"><span><b>已投用</b>从脱敏样本出发</span><span><b>在建</b>核对版本与资料</span><span><b>演示验证</b>明确验证范围</span></div>"""+ul(["核对业务入口、模型、工作流、提示词、知识库、工具接口和权限。","沿页面追查输入、检索依据、接口返回和展示，确认运行版本与资料一致。","接收人员在受控环境独立改一项规则或映射，比较修改前后，再恢复原版本。","差异区分资料版本、模型理解、流程编排和业务程序。","模型或知识库更新前复测历史样本和反例，重点金额单位、否定条款、例外条件。","关键内容遗漏或服务不可用时单独停用辅助功能，保留原录入、试算和审批路径，恢复前核清范围并复验。"] )+"""<p class="note">已接收配置、依赖、测试样本随版本维护；新增场景优先复用已验证接口。</p></section>
<section class="card dev-ai"><h3>AI 辅助研发与交付</h3><div class="dev-case"><b>案例 #99765 代付人子合同核销</b>"""+flow(["对照自动 / 手动 / 手工三入口","找候选合同差异","产品确认纳入与排除范围","编码智能体修改查询与调用","补边界校验和回归用例","运行构建测试","评审与独立样本复核"])+"""</div>"""+ul(["测试岗检查应匹配与不应匹配两组结果，并复测原单据，避免三个入口沿用同一错误。","投产后更新页面说明和核销知识库。","选取复杂度相近需求，比较定位、开发与测试准备用时，同时核查返工、遗漏场景和投产后缺陷。","有效检查方法沉淀为项目测试脚本，后续版本复用。"] )+"""<div id="chartAIDev" class="chart ai-chart"></div></section></div>
""", cls="agent-page", chart="aidev"))

# 35 Annual Gantt
SLIDES.append(page(35,"第四章","4.1 总体计划","2027 年度总体实施节奏","上半年服务接续，下半年以运行结果验证交接并分批交付专项。", """
<div class="annual-line"><span><b>3 月</b>立项支撑</span><i>→</i><span class="hot"><b>6 月</b>维护责任切换</span><i>→</i><span><b>Q3</b>首个完整运行周期</span><i>→</i><span><b>Q4</b>条件成熟事项切换</span></div>
<section class="card gantt-card"><div id="chartGantt" class="chart"></div></section>
<div class="three-col compact-gap annual-rules"><div><b>正式起点</b><span>立项前依托现有人员和已授权范围梳理，正式服务起点按项目生效安排执行。</span></div><div><b>变更条件</b><span>具备条件专项可提前准备，涉及生产变更单独核实实施条件。</span></div><div class="warn"><b>冲突处理</b><span>生产异常优先恢复业务；发布窗口内由项目、技术经理决定继续、缩范围或延后。</span></div></div>
""", cls="annual-page", chart="gantt"))

# 36 H1 monthly
m1 = [
 ["1 月","核对现网应用、接口、重要批次、待办事项和实际维护岗位","维护对象初表；识别提前交接岗位和重要运行时点"],
 ["2 月","核实核心规则、存量报表、资产接口、智能体及已知需求","估算依据、首批样本、外部依赖，供 3 月立项"],
 ["3 月","配合立项；按专项条件推进 ABI 部署和试点","立项支撑、交接底表、试点结果；安排 4 月交出接收"],
 ["4 月","集中岗位交接与跟岗；处理知识缺口；启动首批报表迁移","主备关系、资料覆盖初查、待复现案例"],
 ["5 月","独立修改、恢复演练、验证智能体和报表样本","交叉核查知识库、版本和验证记录；补正关键缺口"],
 ["6 月","核对增量变更和在办事项；完成切换；检查首批报表","交接范围、知识库首版、责任生效记录、首次观察安排"],
]
SLIDES.append(page(36,"第四章","4.3 第一季度、4.4 上半年第二季度","1—6 月月度执行计划与关键规则","月度表定义交付成果，正文规则决定如何取得可信结果。", f"""{table(["月份","工作重点","当月成果及后续用途"],m1,"month-table")}
<div class="month-rules"><div><b>1 月｜现网回查</b><span>从近期部署记录选前端、后端、独立作业和报表，核对工程、实际版本、配置；找不到仓库记录的补丁先保存制品与发布线索；沿生产工单回查共同维护关系，并把合同生效、核销、日终、征信、出报标在同一日历。</span></div><div><b>2 月｜样本边界</b><span>整理需求单据、进度、开发成果、资产接口、报表清册、目标环境和智能体版本；首批样本优选多入口且近期仍变更场景；个别合同历史结果先核依据和期间，不直接变统一测试标准。</span></div><div><b>3 月｜投入口径</b><span>日常服务参考应用范围、工作记录和重要窗口；交接考虑资料缺口、岗位变化和验证难度；增量结合复杂度与外部依赖。已用于交接的样本进入回归时只计新增验证，不按需求条数折算人月。</span></div></div>
""", cls="month-page"))

# 37 H2 monthly
m2 = [
 ["7 月","跟踪首个完整周期；复核临时补丁、遗留事件和首批独立发布","核实交接结论，确定可实施改进和需求版本"],
 ["8 月","推进资产接口联合验证、重复异常治理、ABI 新增报表和信创基础适配","接口差异、目标环境限制、版本验证结果"],
 ["9 月","核查资产增量，比较适配结果，开展报表培训和智能应用验证","可推广范围、待补测项、Q4 实施建议"],
 ["10 月","安排条件成熟联动需求和报表切换；复核备份；智能辅助试用","新旧结果、例外清单、后续切换次序"],
 ["11 月","复核剩余报表；目标环境恢复演练；跨年配置和低频任务","验证后切换、未满足条件处置建议、年终保障计划"],
 ["12 月","保障年终运行，核定报表迁移和全年交付，衔接跨年事项","年度结果、在途版本、下一年度优先工作"],
]
SLIDES.append(page(37,"第四章","4.5 第三季度、4.6 第四季度","7—12 月月度执行计划与关键规则","用真实运行、实际切换和跨年保障检验全年成果。", f"""{table(["月份","工作重点","当月成果及后续用途"],m2,"month-table")}
<div class="month-rules half"><div><b>7 月｜首个周期</b><span>统一受理开发运维；重点追踪二季度仅模拟验证的事项；临时依赖某人的工作由备份再次操作。首个独立版本选规则明确、回归可靠、可恢复的需求，试用 AI 编码并反查需求、代码、测试、制品和配置。</span></div><div><b>8 月｜资产场景</b><span>覆盖新增、多标的部分变更、反馈迟到、重复推送和失败恢复；历史差异先分统计口径、对象关联或信息缺失，不能全部重发。重复人工事项按故障、批次和版本找共因；提示和培训能解决的不过度技术化。</span></div><div><b>9 月｜推广依据</b><span>复验信创和局部优化，开发培训新增报表，验证租金试算和批复结构；季末分别说明运行收益、真实联调与未测范围、报表、信创差异和需求版本，只把有可比结果且可恢复的改造纳入生产建议。</span></div><div><b>10—12 月｜收获与跨年</b><span>以相近日期、负荷和版本对比接管前后；备份岗位用最新版知识库独立判断。Q4 专项避开年终窗口；12 月检查年度参数、跨年作业、证书、报表时间取值和外部日历。未发生低频场景结合历史样本检验；跨年任务保留原批次，不提前关闭。</span></div></div>
""", cls="month-page"))

# 38 Organization & modules
t17 = table(["岗位","人数","主要职责","备份重点"],[['项目经理','1','统筹范围、进度、交接窗口、跨方协作，汇总确认意见','未决事项、风险、协调路径可接续'],['技术经理','1','架构、技术路线、代码评审、发布风险、疑难故障','跨模块评审、架构决策与恢复依据'],['产品经理','1','需求分析、规则梳理、产品方案、业务知识库','核查退出人员资料与功能、需求对应'],['全栈研发','6','前后端、公共组件、流程、报表、接口、调度、缺陷','交叉走查、按模块主备、验证定位能力'],['测试岗','2','测试分析、用例、功能与接口测试、回归和复测','独立核结果、维护回归资产和未覆盖场景'],['测试运维岗','1','巡检、调度告警、部署恢复，并承担环境验证和测试','生产优先，与测试岗衔接，关键操作复核']],'org-table')
t18 = table(["方向","人数","主责","协作与备份"],[['合同与资金核算','2','报价、租金表、调息、收款核销、计息罚息','两人交叉计算与交易路径；技术经理复核关键规则'],['客户与项目','1','客户、尽调、立项、审批、征信','与租后方向交叉熟悉流程和权限'],['租后与资产','1','租赁物、抵质押、登记、预警、资产变化','与接口方向核对关联对象和反馈'],['报表与税务','1','发票税务、帆软存量、ABI 模型与模板','与核算复核指标，与测试核验范围'],['接口与公共组件','1','外部适配、调度、文件、消息、公共组件','模块承担业务结果核实；技术经理协调平台备份']],'mod-table')
SLIDES.append(page(38,"第四章","4.2.1—4.2.2 组织与模块分工","12 人统一运行编制与五条研发方向","同一版本计划协同，人员分工与部署单元可以不同。", f"""<div class="org-layout"><section class="org-tree"><h3>统一运行组织</h3><div class="org-count"><i>12</i><span>人 · 含继续参与的本方人员</span></div><div class="org-nodes"><b>项目经理 ×1</b><b>技术经理 ×1</b><b>产品经理 ×1</b><b>全栈研发 ×6</b><b>测试 ×2</b><b>测试运维 ×1</b></div><p>过渡期原协作方人员不重复计入常态编制；人员安排结合本人意愿、协作关系和到岗手续。</p></section><section class="org-tables">{t17}{t18}</section></div>
<div class="callout conflict-case"><b>冲突案例｜月末核销异常 + 当日需求发布</b><span>测试运维优先保留批次与现场；核算研发核已处理范围；接口研发追到账或反馈；两名测试分别做原版本回归和故障复现；技术经理判断是否同程序；项目经理决定是否调整发布范围。</span></div>
""", cls="org-page"))

# 39 Backups and specialist support
SLIDES.append(page(39,"第四章","4.2.3 关键岗位备份与专项支持","从独立完成一项具体工作开始培养备份","专项支持不作为固定在岗人力，人员变化时完整移交。", """
<div class="backup-ladder"><section><b>产品备份</b><span>依据有效资料解释一项调息规则</span></section><section><b>核算备份</b><span>依据单号定位一次部分核销</span></section><section><b>发布备份</b><span>从版本记录找到正确制品并说明恢复顺序</span></section><section class="warn"><b>生产执行</b><span>另核实当次授权和复核，不沿用个人凭据</span></section></div>
<div class="support-grid"><section class="card"><h3>何时引入专项支持</h3><p>报表集中迁移、国产数据库适配或公共组件升级，项目经理按实际工作量协调产品、数据库及基础平台专业支持。</p><div class="support-flow">"""+flow(["说明需解决的问题","明确投入窗口","约定交还内容","持续跟进厂商协查"])+"""</div></section><section class="card"><h3>人员变化的完整移交</h3><div class="handoff-cards"><span>正在处理的事件</span><span>尚未合并的代码</span><span>待核实的外部结果</span><span>临近的生产窗口</span></div><p>原主责恢复后，按相同范围核对代理期间已作出的修改和未结事项。</p></section></div>
<div class="bottom-band"><b>产品经理衔接</b><span>拟优先衔接现协作方产品经理，计入 1 名编制</span><i>→</i><span>历史需求、在建版本、租金表、核销、罚息背景</span><i>→</i><span>时点不一致则由骨干与测试负责人先整理依据，安排代理</span></div>
""", cls="backup-page"))

# 40 Q1 evidence
t19 = table(["材料","主要内容","供立项评审判断"],[['服务范围说明','按已在维护、需正式接收、在建事项、新增专项分列','项目覆盖应用及外部协作界面'],['工作量及资源依据','岗位投入、日常支持、集中交接、联调与测试','持续服务与一次性建设是否分清，有无重复投入'],['项目实施安排','关键人员窗口、6 月接续条件、业务时点与专项依赖','现有服务是否持续，关键岗位变化如何处理'],['成果核验建议','在用版本、规则样本、独立修改、恢复演练、交付记录','如何判断服务能力已经形成'],['专项计划','ABI 试点迁移、资产对接、信创、智能体接续与应用','哪些可同步开展，哪些需单独保障窗口']],'evidence-table')
SLIDES.append(page(40,"第四章","4.3—4.4 第一季度准备","第一季度形成的五类立项证据","一季度末把应用岗位清单转成交接底表，把样本转成 5 月验证起点。", f"""{t19}
<div class="q1-rules"><div><b>1 月｜先保存现场</b><span>找不到仓库记录的补丁先保存制品和发布线索；产品组件核实产品支持与应用维护分工；生产工单和同一业务日历识别共同负责与例外。</span></div><div><b>2 月｜把待接收与新增分列</b><span>按业务入口盘点火山引擎智能体，标明版本、维护人员、接口依赖；样本优先多入口且近期变更，预期由产品和测试依据可用记录形成。</span></div><div><b>3 月｜投入测算</b><span>日常服务、交接和增量建设分别估算；尚不具备估算条件的范围写明影响因素，不按需求条数简单折算人月；立项期有新版本时记录起始版本和新增差异。</span></div></div>
<div class="bottom-band"><b>3 月提交</b><span>服务范围</span><span>工作量与资源</span><span>实施安排</span><span>成果核验</span><span>专项计划</span><i>→</i><span>支撑立项评审与 4 月交出接收安排</span></div>
""", cls="q1-page"))

# 41 April May
t20 = table(["覆盖对象","4 月材料或线索","5 月验证"],[['关键业务规则','有效依据、历史例外、适用合同、程序入口、维护人','独立解释并复现计算或状态变化'],['应用及公共组件','投产标签、制品、分支、配置、构建依赖、补丁','独立构建、受控部署、补丁同步'],['接口及批处理','任务依赖、执行记录、原始关联号、异常和恢复限制','识别范围，给出恢复复核步骤'],['报表及模板','当前版本、参数、数据时点、调度、使用范围','按实际样张查取数与权限'],['在用智能体','流程、模型、知识库、接口、权限、脱敏样本','改一项规则，核对前后结果，恢复版本'],['未结事项','原单号、进度、已执行动作、外部待查内容','说明下一步和不应重复的操作']],'apr-table')
t21 = table(["验证环节","独立操作","其他岗位核实"],[['计划版本','找调息前后计划，识别生效与保留期次','适用依据、各期金额、尾差、未变结果'],['部分核销','从一笔收款定位合同、计划和单据','已核与剩余对应同一对象，重复反馈未再分配'],['罚息影响','定位日期、基数、利率、历史规则，解释计算原因','预期有依据，不把个别条件扩大'],['维护能力','隔离分支演示条件调整，说明入口并回归','覆盖应变与不应变合同，可恢复原版']],'may-table')
SLIDES.append(page(41,"第四章","4.4.1—4.4.2 4—5 月计划","四月覆盖交接，五月交叉验证","从“资料是否取得”推进到“接收人员能否独立完成”。", f"""<div class="two-col">{t20}{t21}</div>
<div class="q2-rules"><div><b>4 月｜倒排与去重</b><span>按实际退出日期倒排资料交付、跟岗、独立操作和补正复验。每个对象明确主责、复核、备份；公共实现只登记一次但各入口核对条件；立即影响资金或出报的缺口单列。</span></div><div><b>5 月｜关键场景</b><span>调息后部分核销：保留调息前计划、依据和生效日，定位入口并说明试算或正式计划，再核实际分配期次、未收范围和罚息重算。报表同数据时点、参数和权限比较帆软 / ABI，分别记录。</span></div><div><b>隔离环境</b><span>演练使用允许的脱敏合同，不向外部系统发送真实业务指令；验证未通过在原窗口补正，再由接收岗位重新操作。</span></div></div>
""", cls="q2-page"))

# 42 June and observation
t22 = table(["交接判断","可供核对的结果","存在缺口时"],[['应用可维护','运行程序对应维护版本，接收人完成受控修改与构建','补查临时发布和依赖，未验证关键程序不统计'],['知识可使用','关键规则有来源、样本和复核，非原作者可重复操作','补遗漏入口；争议注明范围并保留有效方式'],['生产有人接续','告警可达、主备明确，在跑作业和待查有跟踪人','优先备用支持和授权，避免同一动作两个执行主体'],['工作可继续','在建需求、事件、待发布版本沿用原编号，后续明确','可办事项由接收人接续，阻断事项专项处理']],'')
SLIDES.append(page(42,"第四章","4.4.3—4.4.4 6 月与首次观察","增量补验后完成责任切换","资料取得时间与实际接管时间分开登记，6 月未到期观察转入 7 月。", f"""<div class="two-col wide-left">{t22}<section class="card june-rules"><h3>6 月切换控制</h3>{ul(["技术经理再次比较计划接收版本与实际投产版本。","5 月后新增急修、配置、接口、智能体工作流和新报表按影响补验。","项目经理核实接收岗位、授权路径、未结工单和近期重要时点，明确每批职责生效时间。","保留接管范围、生效时点、知识库首版、交叉验证记录、未结事项；资料取得和接管分别登记。"],"check")}</section></div>
<div class="observation-line"><section><b>首个工作日</b><span>受理入口与职责</span></section><i>→</i><section><b>日终批次</b><span>完成标志与异常</span></section><i>→</i><section><b>近期发布</b><span>版本与恢复</span></section><i>→</i><section><b>集中收租 / 月结 / 季度出报</b><span>按真实日期，不提前触发</span></section><i>→</i><section><b>7 月接续</b><span>触发条件、应核结果、负责岗位</span></section></div>
<div class="callout"><b>继续运行的帆软报表</b><span>切换后仍按原流程使用时，保留相应维护安排。</span></div>
""", cls="june-page"))

# 43 Q3 Q4 plans
SLIDES.append(page(43,"第四章","4.5—4.6 第三、第四季度","以真实运行推进治理和条件成熟切换","用可比结果决定推广和投产，不为完成验证记录提前触发业务。", """
<div class="quarter-grid">
  <section><header><b>Q3</b><h3>验证与形成实施依据</h3></header>
    <div class="quarter-month"><b>7 月</b><span>首个完整周期；优先检查二季度仅模拟验证事项；备份复做临时依赖工作；首个独立版本试用 AI 编码测试，反查需求、代码、测试、制品、配置和原生产修复。</span></div>
    <div class="quarter-month"><b>8 月</b><span>资产联调覆盖新增、多标的物部分变更、反馈迟到、重复推送、失败恢复；历史差异先分统计口径、关联或缺失，不全量重发。重复人工事项找共因，提示培训可解决则不复杂改造。</span></div>
    <div class="quarter-month"><b>9 月</b><span>复验信创与局部优化；开发培训新增报表；验证租金试算和批复结构，抽查限制条款、记录人工修订和用时；仅将可比且可恢复改造纳入下阶段建议。</span></div>
  </section>
  <section><header><b>Q4</b><h3>效果复核与跨年交付</h3></header>
    <div class="quarter-month"><b>10 月</b><span>按相近业务日期、负荷和版本比较接管前后；看重复问题、任务下游可用性、关键需求是否仍依赖个人；耗时未缩短但减少人工干预也记录收益。备份岗位用最新知识库独立处理，资料陈旧则查发布未同步版本。</span></div>
    <div class="quarter-month"><b>11 月</b><span>报表按清册逐张处理，低频监管报表提前比对；信创和微服务按负荷、独立部署、恢复演练安排；智能场景分批开放，验证试算一致性、条款遗漏、办理耗时、差异解释和批复草案；避开年终关键窗口。</span></div>
    <div class="quarter-month"><b>12 月</b><span>检查年度参数、跨年作业、证书有效期、报表时间取值和外部日历；未发生低频场景用历史样本检验；跨年任务保留原批次与跟踪，不在年度结项提前关闭；成果按已交接、已投产、试点/联调、待验证分列。</span></div>
  </section>
</div>
<div class="bottom-band"><b>未完成事项</b><span>原单号</span><span>当前版本</span><span>已完成工作</span><span>剩余依赖</span><span>后续建议</span><i>→</i><span>下一年度从实际遗留和已验证收益排序</span></div>
""", cls="quarters-page"))

# 44 Requirements 1-10
req_head = ["编号 / 状态","原需求标题","工作计划","重点核验"]
req1 = [
 ["#105015<br>待确认","不良项目相关优化需求","Q2 核实口径，Q3—Q4 分步验证渠道费、月中计提及呆账核销","不良期间渠道费、结清补提、核销后停计、财务末节点本金余额及减值公式"],
 ["#101372<br>待确认","建立独立逾期上报模块","Q2 明确范围，Q3 验证独立上报与自动跑批","原查询保留；报送时点、失败接续及重复上报控制"],
 ["#99765<br>待确认","租金核销逻辑优化","Q2 准备代付样本，Q3 核实调整子合同关联范围","对照自动、手动、手工入口；检查 -dc、-bdc 等子合同"],
 ["#99921<br>未开始","征信查询接口改造","Q2 核角色绑定与中征码字段，Q3 联调","客户角色、场景和查询原因匹配；承租人必填中征码"],
 ["#99416<br>未开始","租赁业务付款","Q3 按付款类型调整附言录入与传递","租赁业务保留原附言；其他类型核对输入限制与接口取值"],
 ["#98067<br>未开始","外币业务核销优化","Q3 验证美元当月流水与手续费，Q4 条件成熟联测冲抵红冲","同日同额不合并；押金冲抵超额提示、后续记录范围、冲正关联"],
 ["#97667<br>未开始","合同管理功能需求","Q3 梳理模板授权与版本，Q4 核对法审统计","部门和人员下载权限、现行模板、审核类型；经营租赁侧单列"],
 ["#94917<br>未开始","其他收支计划增加税额补偿","Q3 核实口径，Q4 验证报价明细与凭证联动","由收支计划追至凭证规则，核对历史方案结果"],
 ["#93881<br>未开始","改进需求提报","Q2 复现不规则美元调息，Q3 验证租金通知书","重算有效计划、通知书取值与重复生成控制"],
 ["#92924<br>未开始","国别限额流程优化","Q3 明确节点，Q4 安排直租签约及放款联调","已有申请引用、新申请发起与重复审批控制"],
]
SLIDES.append(page(44,"第四章","4.7 已知需求规划（一）","20 项已知需求｜上篇","现有清单 3 项待确认、17 项未开始；20—30 项为整体规模估计，建议季度不是固定上线日期。", f"""<div class="req-note"><span><b>优先级</b>监管或明确业务时点优先；三项待确认仍需提前核规则和影响范围。</span><span><b>计划性质</b>核实、联调、实施分属不同阶段；更早监管或业务期限可调整优先级。</span><span><b>工作起点</b>Q1 核依据，Q2 随模块交接明确实际起点；已有工作按当前版本接续。</span></div>{table(req_head,req1,'req-table')}<div class="req-foot">需求、页面、接口、报表拆分后用原单号汇总，防止同一事项重复计算。</div>""", cls="req-page"))

# 45 Requirements 11-20
req2 = [
 ["#89028<br>未开始","工作助手舆情提醒重要标签（企业预警通）","Q3 联调重要等级与舆情提醒","主体映射、缺值处理、现有风险标签并存方式"],
 ["#88841<br>未开始","利率调整方式","Q2 核重签条款，Q3 验证指定项目 LPR 生效日期","兴义市阳光电力投资、贵州金州电力 5 亿元项目按公布日起调整；其他项目不受影响"],
 ["#88386<br>未开始","外部风险查询切换为企查查","Q2 确认数据授权，Q3 验证替换风报后的查询范围","报审与变更中承租人、担保人和合作方展示；区分无记录与查询失败"],
 ["#67491<br>未开始","企业查询表增加查询申请发起时间","Q3 补充申请发起时间与风险预警审批场景","取提交领导审批的时间；区分暂存、首次提交、退回重提"],
 ["#63833<br>未开始","合同变更与征信更新流程串联","Q3 核审批节点，Q4 联测变更与征信更新","以变更完成和有效租金计划为据，防止重复创建子流程"],
 ["#55693<br>未开始","各业务系统调用被授权人手签章","Q3 核签章授权，Q4 优先联调上上签","签署人、被授权手签章、文件版本关联；其他系统分别验证"],
 ["#49763<br>未开始","变更客户回访单内容","Q3 按现有回访单及关联问卷调整","保存、查看、问卷版本与历史记录展示"],
 ["#49350<br>未开始","分次放款批复落实事项待办提醒","Q3 核起算规则，Q4 联调提醒与核验","各批次到期时间、落实状态；租赁物审核系统待办去重"],
 ["#48146<br>未开始","应收租赁款明细增加资金标识及结清提醒","Q3 整理资金标识与单据号，Q4 联调结清和逾期提醒","部分/全部结清、审批岗位、逾期通知对象、资金标识与回执"],
 ["#20902<br>未开始","全局：返回或关闭列表页不刷新","Q3 选取代表页面验证，再分批推广","放弃操作保留分页筛选；保存成功或权限变化时正确刷新"],
]
SLIDES.append(page(45,"第四章","4.7 已知需求规划（二）","20 项已知需求｜下篇","专项分别记录，不增加原清单条数；跨系统事项分别标明核心完成、外部进度和真实联合结果。", f"""{table(req_head,req2,'req-table lower')}<div class="req-boundary-grid"><div><b>专项不混入清单</b><span>新资产、信创重构、报表迁移、智能体建设分别按专项记录。</span></div><div><b>#48146 边界</b><span>涉及资金系统结清与逾期标识，不能以新资产接口验证结果代替。</span></div><div><b>#49350 边界</b><span>涉及放款后落实事项，不能以新资产接口验证结果代替。</span></div><div><b>年度汇总</b><span>沿用原单号，拆分页面、接口、报表任务后仍不重复计算。</span></div></div>""", cls="req-page lower-page"))

# 46 Closing
SLIDES.append(dict(n=46, chapter="第五章", section="结束语", title="让服务调整体现在每天的业务办理中", lead="稳定接续 · 平滑切换 · 持续改进", body="""
<div class="closing-grid">
  <section><span>集中收租</span><b>一笔款项的处理进度能够查明</b></section><section><span>合同变更</span><b>一期租金的差异能够解释</b></section><section><span>跨系统问题</span><b>原事项有人接续、结果有据可查</b></section><section><span>人员不在现场</span><b>接替人员能从现行版本和维护记录找到办法</b></section>
</div>
<div class="closing-judge"><div><b>6 月交接</b><span>关键程序可维护 · 业务规则可验证 · 生产事项有人负责</span></div><div><b>持续维护</b><span>每次变更和异常留下可复用的版本、样本与操作记录</span></div></div>
<div class="closing-special"><span><b>报表迁移</b>以出报结果为依据</span><span><b>资产对接</b>以双方可核实状态为依据</span><span><b>架构与信创</b>以业务结果一致、关键时点稳定为依据</span></div>
<div class="closing-line">保留既有系统使用价值 <i>→</i> 持续获得支持业务变化的能力</div>
""", cls="closing", chart=""))


assert len(SLIDES) == 46, f"expected 46 slides, got {len(SLIDES)}"


CSS = r"""
:root{--navy:#07172e;--blue:#0b5cff;--cyan:#10b9d6;--teal:#0fa88c;--gold:#d5a94e;--red:#d64a59;--ink:#12243d;--muted:#65748a;--line:#d7e3f2;--paper:#f7faff;--white:#fff;--shadow:0 12px 34px rgba(10,53,112,.11)}
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#030b17;color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","PingFang SC","Microsoft YaHei",sans-serif}button{font:inherit}.viewport{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;overflow:hidden;background:radial-gradient(circle at 70% 10%,#15396c 0,#07172e 38%,#030b17 100%)}.canvas{position:relative;width:1600px;height:900px;flex:none;overflow:hidden;transform-origin:center;background:linear-gradient(135deg,#f7fbff 0%,#eef6ff 58%,#e6f2ff 100%);box-shadow:0 30px 100px rgba(0,0,0,.48)}.canvas:before{content:"";position:absolute;inset:0;pointer-events:none;background-image:linear-gradient(rgba(17,82,160,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(17,82,160,.035) 1px,transparent 1px);background-size:40px 40px}.topbar{position:absolute;z-index:80;left:0;top:0;right:0;height:64px;display:flex;align-items:center;gap:18px;padding:0 24px;background:rgba(255,255,255,.88);border-bottom:1px solid var(--line);backdrop-filter:blur(16px)}.brands{display:flex;align-items:center;gap:14px;height:44px}.brands img:first-child{height:38px;width:196px;object-fit:contain;background:#0b3c75;padding:7px 12px;border-radius:7px}.brands i{width:1px;height:26px;background:#cbd9e9}.brands img:last-child{height:30px;width:145px;object-fit:contain}.nav-btn{border:1px solid #c7d8ed;border-radius:8px;background:#eff6ff;color:var(--blue);font-weight:800;padding:8px 13px;cursor:pointer}.top-title{position:absolute;left:50%;transform:translateX(-50%);max-width:610px;font-size:16px;font-weight:700;color:#29425f;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.chapter-chip{margin-left:auto;border-left:3px solid var(--blue);background:#edf5ff;color:#27517e;padding:7px 12px;border-radius:0 7px 7px 0;font-size:13px;font-weight:700;max-width:300px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nav-drop{position:absolute;z-index:90;left:24px;top:70px;width:460px;max-height:780px;overflow:auto;background:rgba(255,255,255,.98);border:1px solid var(--line);border-radius:14px;box-shadow:0 20px 60px rgba(7,31,67,.22);padding:10px;display:none}.nav-drop.open{display:block}.nd-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}.nd-item{display:flex;gap:8px;align-items:center;border:0;background:transparent;border-radius:7px;padding:8px;text-align:left;cursor:pointer;color:#2c3f58}.nd-item:hover,.nd-item.active{background:#eaf3ff;color:#0b5cff}.nd-item b{font-size:12px;color:#8292a8;min-width:22px}.nd-group{grid-column:1/-1;color:#8292a8;font-size:11px;font-weight:800;letter-spacing:1px;padding:8px 6px 2px;border-top:1px solid #e4edf8}.nd-group:first-child{border-top:0}.progress{position:absolute;z-index:70;top:64px;left:0;height:3px;background:linear-gradient(90deg,#0b5cff,#10b9d6);transition:width .35s ease}.page{position:absolute;z-index:5;left:0;top:67px;width:1600px;height:795px;padding:34px 54px 52px;display:none;overflow:hidden}.page.active{display:block;animation:pageIn .48s cubic-bezier(.2,.7,.2,1)}@keyframes pageIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}.footer{position:absolute;z-index:75;left:0;bottom:0;width:1600px;height:38px;padding:0 24px;display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.9);border-top:1px solid var(--line);color:#6b7c92;font-size:12px}.footer-controls{display:flex;align-items:center;gap:10px}.footer button{border:0;background:#edf5ff;color:#2c5d99;border-radius:6px;width:30px;height:25px;cursor:pointer}.footer button:disabled{opacity:.25}.page-head{height:93px;display:grid;grid-template-columns:auto 1fr auto;align-items:start;gap:17px;border-bottom:1px solid #ccdbed;margin-bottom:16px}.chapter-flag{min-width:92px;color:#fff;background:linear-gradient(145deg,#0b5cff,#0b78d1);border-radius:8px;padding:8px 11px;line-height:1.15}.chapter-flag b{display:block;font-size:16px}.chapter-flag span{display:block;font-size:10px;opacity:.78;margin-top:4px}.head-copy h1{font-size:31px;line-height:1.15;margin:0 0 7px;color:#0c2542;letter-spacing:-.5px}.head-copy p{font-size:15px;margin:0;color:#62758c}.section-tag{align-self:start;color:#315b8c;background:#e8f2ff;border:1px solid #cfe0f6;border-radius:7px;padding:7px 11px;font-size:12px;font-weight:700}.page-body{height:621px;min-height:0}.page.cover{top:0;height:900px;padding:0;display:none;background:radial-gradient(circle at 72% 34%,#19477f 0,#0a2344 38%,#061529 70%,#030b17 100%);color:#fff}.page.cover.active{display:flex;align-items:center;justify-content:center}.cover .topbar,.cover+.footer{position:absolute}.page.cover:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(94,167,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(94,167,255,.06) 1px,transparent 1px);background-size:48px 48px;mask-image:linear-gradient(to bottom,black,transparent)}.cover-orbit{position:absolute;inset:0}.orbit{position:absolute;border:1px solid rgba(80,168,255,.22);border-radius:50%;animation:rotate 22s linear infinite}.o1{width:640px;height:640px;right:-90px;top:100px}.o2{width:430px;height:430px;right:55px;top:205px;animation-direction:reverse}.o3{width:230px;height:230px;right:155px;top:305px;border-style:dashed}@keyframes rotate{to{transform:rotate(360deg)}}.cover .head-copy{position:relative;z-index:2;text-align:left;margin-left:96px;max-width:990px}.cover .head-copy h1{font-size:54px;line-height:1.25;margin:0;color:#fff;letter-spacing:-1px}.cover .head-copy h1 em{font-style:normal;color:#66d7ff}.cover .head-copy p{font-size:21px;color:#b9cbe2;margin-top:20px}.cover-facts{position:absolute;left:96px;bottom:118px;display:flex;gap:14px;z-index:2}.cover-facts div{width:170px;padding:15px 17px;border:1px solid rgba(111,177,255,.32);border-radius:11px;background:rgba(10,41,78,.56);backdrop-filter:blur(10px)}.cover-facts b{display:block;font-size:22px;color:#64dbff}.cover-facts span{font-size:12px;color:#a8bed8}.cover-sign{position:absolute;left:96px;bottom:62px;color:#7792b3;font-size:13px}.chapter-flag,.section-tag{display:none}.page.cover .top-title{color:#fff}.page.cover .chapter-chip{background:rgba(22,70,126,.65);color:#bfe8ff;border-color:#5fd5ff}.page.cover .brands i{background:rgba(255,255,255,.25)}.page.cover .brands img:last-child{filter:brightness(0) invert(1);opacity:.95}.two-col{display:grid;grid-template-columns:1fr 1fr;gap:18px;height:100%}.wide-left{grid-template-columns:1.06fr .94fr}.wide-right{grid-template-columns:.92fr 1.08fr}.three-col{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;height:100%}.card{background:rgba(255,255,255,.9);border:1px solid var(--line);border-radius:13px;padding:17px 18px;box-shadow:var(--shadow);min-height:0}.card.accent{border-top:4px solid var(--blue)}.card h3,.lane h3,.shield h3,.module-group h3,.quarter-grid h3{font-size:18px;margin:0 0 12px;color:#16395f}.tight{list-style:none;margin:0;padding:0}.tight li{position:relative;padding:6px 0 6px 18px;font-size:14px;line-height:1.48;color:#42546b;border-bottom:1px dashed #e2ebf5}.tight li:before{content:"";position:absolute;left:2px;top:14px;width:6px;height:6px;border-radius:50%;background:var(--blue)}.tight.check li:before{content:"✓";background:transparent;color:var(--teal);font-weight:900;top:5px}.tight li:last-child{border-bottom:0}.pills{display:flex;flex-wrap:wrap;gap:7px}.pill,span.pill{background:#eaf3ff;border:1px solid #cde0f7;color:#255986;border-radius:16px;padding:5px 10px;font-size:12px;font-weight:700}.callout,.bottom-band,.alert-line{border-left:4px solid var(--blue);background:rgba(232,243,255,.9);border-radius:9px;padding:11px 14px;display:flex;align-items:center;gap:10px;color:#40536a;font-size:13px;line-height:1.45}.callout b,.bottom-band b,.alert-line b{color:#0b5cff;flex:none}.bottom-band{position:absolute;left:54px;right:54px;bottom:20px}.bottom-band i,.flow i,.annual-line i,.asset-chain i,.observation-line i{font-style:normal;color:#4c8edc;font-weight:900}.flow{display:flex;align-items:center;gap:7px;flex-wrap:wrap}.flow span{background:#eff6ff;border:1px solid #d1e1f4;border-radius:7px;padding:7px 10px;font-size:12px;font-weight:700;color:#2b527d}.metric-row{display:grid;gap:12px}.metric-row.five{grid-template-columns:repeat(5,1fr)}.metric{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 15px;box-shadow:var(--shadow)}.metric b{display:block;color:#0b5cff;font-size:27px;line-height:1.1}.metric span{display:block;color:#253c58;font-size:14px;font-weight:800;margin-top:5px}.metric small{display:block;color:#7a899b;font-size:11px;line-height:1.35;margin-top:3px}.metric.hot{border-color:#f0c7cc;background:#fff8f8}.metric.hot b{color:var(--red)}.metric-panels{height:438px;margin-top:14px}.chart{width:100%;height:100%;min-height:180px}.chart-card{padding-bottom:8px}.metric-panels .chart{height:365px}.logic-list{display:grid;gap:10px}.logic-list div,.gov-row,.quarter-month{display:grid;grid-template-columns:105px 1fr;gap:10px;padding:10px 0;border-bottom:1px dashed #dfe8f4}.logic-list b,.gov-row b,.quarter-month b{color:#1c5f98}.logic-list span,.gov-row span,.quarter-month span{font-size:13px;line-height:1.45;color:#4b5e75}.agenda-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.agenda-item{height:92px;display:flex;align-items:center;gap:16px;border:1px solid var(--line);background:#fff;border-radius:13px;padding:13px 18px;cursor:pointer;text-align:left;box-shadow:var(--shadow)}.agenda-item:last-child{grid-column:1/-1}.agenda-item b{font-size:28px;color:#8fb1db}.agenda-item strong{display:block;font-size:18px;color:#173756}.agenda-item span{display:block;font-size:12px;color:#77879a;margin-top:4px}.principle-strip{position:absolute;left:54px;right:54px;bottom:22px;display:flex;justify-content:space-between;background:#0b3c76;color:#d6e9ff;border-radius:11px;padding:15px 22px;font-weight:700}.stakeholder-map{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:10px}.stakeholder-map b,.stakeholder-map i,.stakeholder-map span,.stakeholder-map em{border-radius:7px;padding:8px;font-size:12px;text-align:center}.stakeholder-map b{background:#0b5cff;color:#fff}.stakeholder-map i{background:#e9f3ff;color:#315e91;font-style:normal}.stakeholder-map span{background:#f2f6fb;border:1px solid var(--line)}.stakeholder-map em{grid-column:1/-1;background:#eaf8f4;color:#147865;font-style:normal}.module-map{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;height:400px}.module-group{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;box-shadow:var(--shadow);position:relative;overflow:hidden}.module-group:before{content:"";position:absolute;left:0;top:0;right:0;height:5px;background:var(--blue)}.module-group.g2:before{background:#6757dd}.module-group.g3:before{background:#0fa88c}.module-group.g4:before{background:#d5a94e}.module-group button{width:100%;margin:8px 0;border:1px solid #d9e5f3;background:#f7faff;border-radius:8px;padding:12px 10px;font-weight:800;color:#264867}.module-group button:hover{border-color:#69a4f5;background:#edf6ff}.foundation-row{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:14px}.foundation-row span{background:#0d3a6f;color:#dceeff;border-radius:8px;text-align:center;padding:12px;font-weight:700}.diagram .callout{position:absolute;left:54px;right:54px;bottom:20px}.ecosystem{height:470px;display:grid;grid-template-columns:1fr 1.08fr 1fr 1fr;gap:16px;align-items:center}.eco-col{display:grid;gap:12px}.eco-col h3{font-size:15px;color:#59718c;text-align:center}.eco-col button{border:1px solid var(--line);border-radius:12px;background:#fff;padding:18px 14px;font-weight:800;color:#1e4268;box-shadow:var(--shadow);text-align:left}.eco-col button small{display:block;font-size:11px;color:#74859a;font-weight:400;margin-top:5px;line-height:1.35}.eco-col em{font-style:normal;font-size:12px;color:#687b92;text-align:center}.eco-core{height:200px;background:linear-gradient(145deg,#0b5cff,#083b80);border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;box-shadow:0 22px 55px rgba(11,92,255,.3)}.eco-core b{font-size:24px;line-height:1.3}.eco-core span{font-size:11px;margin-top:8px;color:#c3dcff}.ecosystem-page .two-col{position:absolute;left:54px;right:54px;bottom:18px;height:80px}.problem-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;height:392px}.problem-card{position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;box-shadow:var(--shadow);overflow:hidden}.problem-card>span{position:absolute;right:12px;top:5px;font-size:46px;font-weight:900;color:#e8f1fc}.problem-card h3{position:relative;font-size:18px;margin:18px 0 13px;color:#163a61}.problem-card p{font-size:13px;line-height:1.55;color:#42556d;min-height:128px}.problem-card em{display:block;font-style:normal;background:#eef6ff;border-radius:7px;padding:11px;font-size:12px;line-height:1.45;color:#24558a}.priority-bar{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:15px}.priority-bar section{display:flex;align-items:center;gap:8px;background:#0d3a6f;border-radius:10px;padding:12px;color:#d6e9ff;font-size:11px}.priority-bar section:last-child{background:#e7eff8;color:#3a526d}.priority-bar b{font-size:14px;margin-right:5px;color:inherit}.boundary{display:grid;grid-template-columns:.8fr 1.2fr;gap:16px;height:250px}.keep,.change{border-radius:13px;padding:17px}.keep{background:#e9f1fb;border:1px solid #ccdaeb}.keep span{display:inline-block;margin:8px 8px 0 0;padding:8px 13px;border-radius:8px;background:#fff;color:#38516f;font-weight:700}.change{background:linear-gradient(135deg,#0d4f9e,#0a3267);color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}.change b{font-size:25px}.change small{font-size:12px;margin-top:10px;color:#bcd7f8}.acceptance-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}.acceptance-grid section{background:#fff;border:1px solid var(--line);border-radius:12px;padding:15px;box-shadow:var(--shadow)}.acceptance-grid h3{font-size:16px}.asset-chain{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px}.asset-chain div{background:#f1f7ff;border-radius:9px;padding:11px}.asset-chain b,.asset-chain span{display:block;font-size:12px}.asset-chain i{display:block;margin:4px 0}.table-wrap{overflow:auto;border:1px solid var(--line);border-radius:12px;background:#fff;box-shadow:var(--shadow)}table{width:100%;border-collapse:collapse;font-size:12px;line-height:1.38}th{background:#123e73;color:#fff;text-align:left;padding:10px 11px;font-weight:700;position:sticky;top:0}td{padding:9px 11px;border-bottom:1px solid #e3ebf5;vertical-align:top;color:#34485f}tr:nth-child(even) td{background:#f8fbff}tr:last-child td{border-bottom:0}.two-lane{display:grid;grid-template-columns:1fr 1fr;gap:16px;height:520px}.lane{border:1px solid var(--line);background:#fff;border-radius:14px;padding:15px 17px;box-shadow:var(--shadow);overflow:hidden}.lane.dev{border-top:4px solid #0fa88c}.lane h3{font-size:19px}.lane-flow{margin-bottom:10px}.case-box,.sample-box{background:#eef6ff;border-radius:9px;padding:11px 12px;margin:9px 0}.case-box b,.sample-box b{display:block;font-size:13px;color:#185690;margin-bottom:4px}.case-box span,.sample-box span{font-size:12px;line-height:1.45;color:#41566e;display:block}.case-box.hot{background:#eef9f6;border-left:3px solid #0fa88c}.mini-grid{display:grid;grid-template-columns:1fr 1fr;gap:9px}.mini-grid div{background:#f6f9fd;border:1px solid #e0e9f4;border-radius:8px;padding:9px}.mini-grid b,.mini-grid span{display:block;font-size:11px;line-height:1.4}.alert-line{background:#fff5f5;border-left-color:var(--red);margin-top:8px}.three-col .card p,.note{font-size:13px;line-height:1.5;color:#53667d}.state-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}.state-grid b{background:#eaf4ff;border-radius:8px;text-align:center;padding:12px;color:#1c5f98}.package{display:grid;grid-template-columns:1fr 1fr;gap:8px}.package span{background:#eaf8f4;border:1px solid #cbece3;border-radius:8px;padding:11px;text-align:center;color:#167560;font-weight:700}.release-check{display:flex;align-items:center;gap:10px;background:#0d3a6f;color:#d6e9ff;border-radius:10px;padding:12px;margin-top:14px}.release-check b{color:#7bddff}.release-check span{background:rgba(255,255,255,.09);padding:6px 9px;border-radius:6px;font-size:12px}.dense .callout{margin-top:13px}.ops-wheel{height:100%;display:grid;grid-template-columns:1fr 1.15fr 1.15fr;gap:16px}.ops-wheel>section{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;box-shadow:var(--shadow)}.ops-wheel h3{font-size:18px;color:#173d67;margin:0 0 14px}.ops-wheel p{font-size:13px;line-height:1.55;color:#4c6178}.interface-rule{display:grid;grid-template-columns:90px 1fr;gap:10px;padding:12px 0;border-bottom:1px dashed #dde7f3}.interface-rule b{color:#1d619b}.interface-rule span{font-size:12px;line-height:1.45}.interface-rule.warn{background:#fff8ea;border-radius:8px;padding:10px;border-bottom:0;margin-top:8px}.knowledge-specialty .table-wrap{height:100%}.knowledge-specialty table{font-size:11px}.knowledge-specialty td{padding:9px 8px}.roles{display:grid;grid-template-columns:1fr 1fr;gap:8px}.roles span{background:#f0f7ff;border-radius:8px;padding:10px;font-size:12px}.roles b{display:block;color:#1a5c99;margin-bottom:3px}.training{border-top:1px solid var(--line);margin-top:11px;padding-top:10px}.training b{display:block;color:#174777;margin-top:8px}.training span{font-size:12px;color:#53677d}.repeat-loop{margin-top:11px;background:#0d3a6f;color:#d9ebff;border-radius:8px;padding:10px;font-size:11px;line-height:1.5}.stage-rail{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;height:370px}.stage-card{border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--shadow);padding:15px;position:relative;overflow:auto}.stage-card summary{cursor:pointer;list-style:none}.stage-card summary::-webkit-details-marker{display:none}.stage-card summary b{font-size:44px;color:#d9e7f7}.stage-card h3{font-size:18px;color:#18406c;margin:18px 0 10px}.stage-card summary i{font-style:normal;color:#0b5cff;font-size:12px;font-weight:700}.stage-card p{font-size:13px;line-height:1.6;color:#475b72}.transition-principles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:14px}.transition-principles div{background:#eff6ff;border-radius:9px;padding:11px}.transition-principles b,.transition-principles span{display:block;font-size:12px}.transition-principles span{margin-top:4px;color:#52667d;line-height:1.4}.continuity-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:15px;height:500px}.continuity-grid>section{border:1px solid var(--line);background:#fff;border-radius:14px;padding:16px;box-shadow:var(--shadow)}.continuity-grid header{display:flex;align-items:center;gap:10px;margin-bottom:11px}.continuity-grid header b{display:grid;place-items:center;width:36px;height:36px;background:#0b5cff;color:#fff;border-radius:9px}.continuity-grid h3{margin:0;font-size:18px}.calendar-strip{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-bottom:10px}.calendar-strip span{background:#fff4df;border:1px solid #efd8aa;border-radius:7px;text-align:center;padding:8px;color:#9b6b13;font-weight:700}.knowledge-head{height:88px;display:flex;align-items:center;justify-content:space-between;gap:20px;background:#0d3a6f;border-radius:12px;padding:15px 20px;color:#fff}.knowledge-head div:first-child{display:flex;gap:12px;align-items:center}.knowledge-head b{color:#80dcff}.knowledge-head span{font-size:13px;color:#d5e6f8}.knowledge-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;height:493px;margin-top:14px}.topic{border:1px solid var(--line);border-radius:14px;padding:16px;background:#fff;box-shadow:var(--shadow)}.topic header{display:flex;align-items:baseline;gap:9px;border-bottom:1px solid var(--line);padding-bottom:9px}.topic header span{font-size:11px;color:#6a7c92}.topic h3{margin:0;font-size:23px}.topic header small{color:#718297}.rule-list{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:10px}.rule-list div,.rule-grid span{display:flex;gap:8px;background:#f4f8fd;border-radius:6px;padding:7px 8px;font-size:11px;line-height:1.35}.rule-list b,.rule-grid b{color:#82a3c8}.topic .sample-box,.topic .entry-flow{margin-top:10px}.entry-flow span{display:block;font-size:11px;color:#586b80;margin-top:6px}.penalty-rules,.scenario-card{height:485px}.rule-grid{display:grid;grid-template-columns:1fr 1fr;gap:9px}.rule-grid span{font-size:13px;padding:12px}.scenario-line{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:center;gap:8px;margin:34px 0 24px}.scenario-line div{height:105px;border-radius:50%;background:#edf5ff;border:1px solid #cfe0f5;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.scenario-line b{font-size:30px;color:#7da5d5}.scenario-line span{font-size:12px;font-weight:700;color:#2d5a8a}.scenario-line i{font-style:normal;color:#70a3de;font-weight:900;font-size:21px}.scenario-card p{font-size:14px;line-height:1.65;color:#465b72}.nine-table{height:500px}.verify-panel{height:100%}.radar-wrap{height:186px}.verify-tags{margin:5px 0 8px}.coverage-levels{position:absolute;left:54px;bottom:20px;display:flex;gap:8px}.coverage-levels span{background:#e8f2ff;border:1px solid #ccdef3;border-radius:14px;padding:6px 12px;font-size:12px;color:#2b5c91}.gate-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:11px;height:205px}.gate-grid div{background:#fff;border:1px solid var(--line);border-radius:11px;padding:12px;display:flex;align-items:center;gap:12px;box-shadow:var(--shadow)}.gate-grid b{font-size:30px;color:#7da6d8}.gate-grid span{font-size:13px;line-height:1.4;color:#344f6d}.compact-gap{height:326px;margin-top:12px}.switch-page .card{height:100%}.daily-ops-page .two-col{height:270px}.event-flow{display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;align-items:center;gap:8px;margin-top:13px}.event-flow section{background:#0d3a6f;color:#d9eaff;border-radius:9px;padding:10px 12px;height:82px}.event-flow b,.event-flow span{display:block}.event-flow span{font-size:10px;line-height:1.35;color:#afd0ee;margin-top:4px}.event-flow i{font-style:normal;color:#5d93cc;font-size:21px}.delivery-chain{display:grid;grid-template-columns:.9fr 1.1fr;gap:14px;height:197px}.branch-panel,.release-panel{background:#fff;border:1px solid var(--line);border-radius:12px;padding:13px 15px;box-shadow:var(--shadow)}.branch-panel h3,.release-panel h3,.review-grid b{font-size:15px;margin:0 0 8px;color:#173d67}.branch-tree{display:flex;flex-wrap:wrap;gap:6px}.branch-tree span{padding:5px 8px;border-radius:5px;font-size:10px;background:#eaf1fa;color:#36506e}.branch-tree .master{background:#0d3a6f;color:#fff}.branch-tree .dev{background:#0b5cff;color:#fff}.branch-tree .release{background:#e3f7f1;color:#0e7862}.branch-tree .hotfix{background:#fff0f1;color:#b93a49}.branch-panel p,.release-panel p{font-size:11px;line-height:1.45;color:#596d84;margin:8px 0 0}.review-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px}.review-grid div{background:#eff6ff;border-radius:8px;padding:9px}.review-grid b,.review-grid span{display:block}.review-grid span{font-size:10px;line-height:1.35;color:#51657b;margin-top:3px}.test-row{height:310px;margin-top:10px}.test-row .table-wrap{height:100%}.test-case p{font-size:12px;line-height:1.45;margin:7px 0}.shield-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;height:545px}.shield{border-radius:14px;padding:19px 21px;border:1px solid var(--line);background:#fff;box-shadow:var(--shadow)}.shield header{display:flex;align-items:center;gap:12px}.shield header b{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:#0b5cff;color:#fff}.shield.security header b{background:#0fa88c}.shield h3{margin:0;font-size:20px}.architecture-page .arch-layers{height:480px}.arch-layers{display:grid;grid-template-columns:180px 1fr 180px;gap:14px}.arch-side{background:#0d3a6f;border-radius:13px;padding:15px;color:#d9eaff;display:flex;flex-direction:column;gap:10px}.arch-side span{background:rgba(255,255,255,.09);border-radius:7px;padding:15px 9px;text-align:center;font-size:12px}.arch-main{display:grid;grid-template-columns:1fr 1fr;gap:12px}.arch-main section{background:#fff;border:1px solid var(--line);border-radius:12px;padding:13px;box-shadow:var(--shadow)}.arch-main h4{margin:0 0 9px;color:#29527e;font-size:13px}.domain-grid{display:grid;grid-template-columns:1fr 1fr;gap:7px}.domain-grid b,.domain-grid span{font-size:10px;border-radius:5px;padding:7px}.domain-grid b{background:#eef5fd;color:#1b568e}.domain-grid span{background:#f7fafc;color:#596b7f}.ddd{position:absolute;left:54px;right:54px;bottom:20px}.refactor .compare-fields{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.refactor .compare-fields span{background:#f0f4fa;padding:6px 8px;border-radius:5px;font-size:11px}.compare-grid{display:grid;grid-template-columns:100px 1fr;gap:7px;margin-top:8px}.compare-grid b,.compare-grid span{font-size:11px;padding:7px;border-radius:5px}.compare-grid b{background:#eaf3ff;color:#1b5a96}.compare-grid span{background:#f7f9fc;color:#50657c}.evolution{display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;align-items:center;gap:8px;background:#0d3a6f;border-radius:10px;padding:12px;color:#d9eaff;font-weight:700}.evolution i{font-style:normal;color:#70d7ff}.arch-cards{height:522px;margin-top:13px}.arch-cards .card p{font-size:12px;line-height:1.5}.checks{display:grid;gap:5px}.checks b{font-size:12px;color:#1b5c96}.checks span{background:#eef6ff;border-radius:5px;padding:6px 8px;font-size:11px}.warn-text{color:#b44a55!important}.resource .resource-metrics{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}.resource .resource-metrics span{background:#fff3dc;border-radius:6px;padding:7px 9px;font-size:11px;color:#875d14}.version-compare{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;height:152px}.version-compare section{border-radius:12px;padding:17px;background:#eaf1fa;border:1px solid #ccdbeb}.version-compare b,.version-compare span{display:block}.version-compare b{font-size:17px;color:#194571}.version-compare span{font-size:12px;color:#5b6e84;margin-top:8px}.version-compare .target{background:#e9f6ff}.version-compare .refactor{background:#e9f8f4}.migration-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;height:315px;margin-top:14px}.migration-grid>div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;box-shadow:var(--shadow)}.migration-grid h3{font-size:17px;margin:0 0 11px}.migration-grid p{font-size:12px;color:#5d7086}.decision{display:grid;gap:8px}.decision b,.decision span{padding:9px;border-radius:7px;font-size:12px}.decision b{background:#eaf3ff;color:#175993}.decision span{background:#f7f9fc;color:#52667c}.report-arch{height:230px;display:grid;grid-template-columns:1fr auto 1fr auto 1.2fr;gap:10px;align-items:center}.report-arch section{height:185px;border:1px solid var(--line);border-radius:13px;background:#fff;padding:16px;box-shadow:var(--shadow)}.report-arch h3{margin:0 0 9px;color:#194570;font-size:17px}.report-arch b,.report-arch span,.report-arch p{display:block}.report-arch b{font-size:18px;color:#0b5cff}.report-arch span{font-size:12px;color:#4c6279;margin:7px 0}.report-arch p{font-size:11px;line-height:1.45;color:#6b7c90}.report-arch .module div{display:grid;grid-template-columns:1fr 1fr;gap:5px}.report-arch .module div span{background:#eaf3ff;border-radius:5px;padding:6px;text-align:center}.report-arch>i{font-style:normal;color:#5c94d4;font-size:25px}.goal-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin-top:13px}.goal-grid div{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px}.goal-grid b,.goal-grid span{display:block}.goal-grid b{font-size:12px;color:#175993}.goal-grid span{font-size:10px;line-height:1.35;color:#556a81;margin-top:3px}.capability-layout{height:100%;display:grid;grid-template-columns:165px 1fr;grid-template-rows:36px 1fr;gap:10px}.cap-tabs{grid-row:1/3;display:flex;flex-direction:column;gap:7px}.cap-tabs button{border:1px solid var(--line);background:#fff;border-radius:8px;padding:11px 10px;text-align:left;font-size:12px;font-weight:700;color:#415a75;cursor:pointer}.cap-tabs button.active{background:#0d3a6f;color:#fff;border-color:#0d3a6f}.cap-pane{display:none;grid-column:2;height:575px;overflow:auto;background:#fff;border:1px solid var(--line);border-radius:12px;padding:15px;box-shadow:var(--shadow)}.cap-pane.active{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-content:start}.cap-pane>div{background:#f4f8fd;border-radius:8px;padding:11px}.cap-pane b,.cap-pane span{display:block}.cap-pane b{font-size:13px;color:#18578e}.cap-pane span{font-size:11px;line-height:1.42;color:#4e6278;margin-top:4px}.proof-note{grid-column:1/-1}.proof-grid{display:grid!important;grid-template-columns:repeat(3,1fr);gap:8px}.case-wall{display:flex!important;flex-wrap:wrap;gap:6px}.case-wall span{background:#0d3a6f;color:#fff;border-radius:14px;padding:6px 10px}.proof-chart{grid-column:1/-1;height:240px}.cap-bottom{grid-column:1/-1!important;display:grid!important;grid-template-columns:150px 1fr 150px 1fr;align-items:center;background:#0d3a6f!important;color:#d6e9ff!important}.cap-bottom b{color:#80dcff!important}.cap-bottom span{color:#d6e9ff!important;margin:0!important}.migration-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:11px;height:350px}.mstep{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px;box-shadow:var(--shadow)}.mstep summary{cursor:pointer;list-style:none}.mstep summary::-webkit-details-marker{display:none}.mstep b,.mstep span{display:block}.mstep b{font-size:16px;color:#174a7b}.mstep span{font-size:11px;color:#0d8a75;margin-top:8px}.mstep p{font-size:12px;line-height:1.5;color:#52667c}.special-rules{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:11px}.special-rules div{background:#eef6ff;border-radius:8px;padding:10px}.special-rules b,.special-rules span{display:block}.special-rules b{font-size:12px;color:#1a5b95}.special-rules span{font-size:10px;line-height:1.4;color:#566a7f;margin-top:3px}.report-migration-page .callout{position:absolute;left:54px;right:54px;bottom:20px}.new-report,.governance{height:100%}.design-rules{display:grid;gap:8px;margin:12px 0}.design-rules b,.design-rules span{display:block;font-size:12px}.design-rules b{color:#19588f}.design-rules span{color:#54677d;line-height:1.4}.compare-old-new{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center}.compare-old-new div{background:#f1f4f8;border-radius:8px;padding:10px}.compare-old-new div:last-child{background:#e9f8f4}.compare-old-new b,.compare-old-new span{display:block;font-size:11px}.compare-old-new i{font-style:normal;color:#558fd0}.preconditions{height:100%}.benefit-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:9px;margin-top:13px}.benefit-grid div{background:#0d3a6f;color:#dcecff;border-radius:8px;padding:10px}.benefit-grid b,.benefit-grid span{display:block;font-size:11px}.benefit-grid span{margin-top:4px;color:#afcbe6;line-height:1.35}.ai-grid{display:grid;grid-template-columns:1fr 1fr;gap:13px;height:500px}.ai-case{background:#fff;border:1px solid var(--line);border-radius:13px;padding:15px 17px;box-shadow:var(--shadow);position:relative}.ai-case>span{position:absolute;right:13px;top:9px;font-size:32px;font-weight:900;color:#e1ecf8}.ai-case h3{font-size:17px;margin:0 0 9px;color:#173d67}.ai-case p{font-size:12px;line-height:1.5;color:#41566e;margin:6px 0}.ai-case p b{display:block;color:#185990;margin-bottom:3px}.ai-case .result{background:#edf7f4;border-radius:8px;padding:9px}.ai-human-line{display:grid;grid-template-columns:auto 1fr auto 1fr auto 1fr auto;align-items:center;gap:8px;margin-top:12px;background:#0d3a6f;color:#d9ebff;border-radius:9px;padding:10px}.ai-human-line b{color:#7ce0ff}.ai-human-line span{text-align:center;font-size:12px}.ai-human-line i{font-style:normal;color:#65cfea}.agent-panel,.dev-ai{height:100%}.agent-status{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;margin-bottom:9px}.agent-status span{background:#eaf3ff;border-radius:7px;padding:8px;font-size:10px;line-height:1.35}.agent-status b{display:block;color:#195a94;font-size:12px}.dev-case{background:#f2f7fd;border-radius:9px;padding:11px;margin-bottom:9px}.dev-case>b{font-size:12px;color:#1d5a91}.dev-case .flow{margin-top:7px}.ai-chart{height:150px}.annual-line{display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;align-items:center;gap:9px;height:64px;margin-bottom:11px}.annual-line span{background:#eaf2fb;border-radius:8px;padding:9px;text-align:center;font-size:12px}.annual-line span b{display:block;color:#15558f;font-size:15px}.annual-line .hot{background:#0b5cff;color:#fff}.annual-line .hot b{color:#fff}.gantt-card{height:425px;padding:11px}.annual-rules{position:absolute;left:54px;right:54px;bottom:18px;height:86px}.annual-rules>div{background:#eef6ff;border-radius:8px;padding:10px}.annual-rules b,.annual-rules span{display:block;font-size:11px}.annual-rules span{color:#53667d;line-height:1.35;margin-top:3px}.annual-rules .warn{background:#fff2f2}.month-page .month-table{height:390px}.month-page .month-table table{font-size:13px}.month-rules{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}.month-rules.half{grid-template-columns:repeat(4,1fr)}.month-rules div{background:#fff;border:1px solid var(--line);border-radius:9px;padding:10px}.month-rules b,.month-rules span{display:block}.month-rules b{color:#185b96;font-size:12px}.month-rules span{font-size:10px;line-height:1.42;color:#506378;margin-top:4px}.org-layout{display:grid;grid-template-columns:.72fr 1.28fr;gap:13px;height:518px}.org-tree,.org-tables{background:#fff;border:1px solid var(--line);border-radius:13px;padding:14px;box-shadow:var(--shadow)}.org-count{margin:15px 0;display:flex;align-items:baseline;gap:10px}.org-count i{font-style:normal;font-size:55px;color:#0b5cff;font-weight:900}.org-count span{color:#66788e}.org-nodes{display:grid;grid-template-columns:1fr 1fr;gap:8px}.org-nodes b{background:#eaf3ff;border-radius:7px;padding:10px;text-align:center;font-size:12px;color:#1c578f}.org-tree p{font-size:11px;line-height:1.45;color:#62758c}.org-tables{display:grid;grid-template-rows:.95fr 1fr;gap:9px;overflow:auto}.org-tables table{font-size:10px}.org-tables th,.org-tables td{padding:5px 6px}.conflict-case{position:absolute;left:54px;right:54px;bottom:20px;height:62px}.backup-ladder{display:grid;grid-template-columns:repeat(4,1fr);gap:11px;height:160px}.backup-ladder section{border-radius:12px;background:#eaf3ff;border:1px solid #cfdfef;padding:16px}.backup-ladder b,.backup-ladder span{display:block}.backup-ladder b{font-size:17px;color:#174e83}.backup-ladder span{font-size:12px;line-height:1.45;color:#52667b;margin-top:8px}.backup-ladder .warn{background:#fff3f3}.support-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;height:310px;margin-top:14px}.support-flow{margin-top:12px}.handoff-cards{display:grid;grid-template-columns:1fr 1fr;gap:7px}.handoff-cards span{background:#eaf3ff;border-radius:7px;padding:10px;font-size:12px;text-align:center}.q1-page .evidence-table{height:365px}.q1-rules{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}.q1-rules div,.q2-rules div{background:#fff;border:1px solid var(--line);border-radius:9px;padding:10px}.q1-rules b,.q1-rules span,.q2-rules b,.q2-rules span{display:block}.q1-rules b,.q2-rules b{color:#185a95;font-size:12px}.q1-rules span,.q2-rules span{font-size:10px;line-height:1.4;color:#51657b;margin-top:4px}.q2-page .two-col{height:486px}.q2-rules{position:absolute;left:54px;right:54px;bottom:18px;display:grid;grid-template-columns:repeat(3,1fr);gap:9px}.june-page .two-col{height:243px}.observation-line{display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr auto 1fr;align-items:center;gap:7px;margin-top:12px}.observation-line section{background:#0d3a6f;color:#d9eaff;border-radius:8px;padding:9px;height:79px}.observation-line b,.observation-line span{display:block}.observation-line span{font-size:10px;line-height:1.35;color:#afd0ed;margin-top:3px}.observation-line i{font-style:normal;color:#6097ce}.june-page .callout{position:absolute;left:54px;right:54px;bottom:20px}.quarter-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;height:516px}.quarter-grid>section{background:#fff;border:1px solid var(--line);border-radius:13px;padding:16px;box-shadow:var(--shadow)}.quarter-grid header{display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--line);padding-bottom:8px}.quarter-grid header b{background:#0b5cff;color:#fff;border-radius:7px;padding:7px 10px}.quarter-grid h3{margin:0}.quarter-month{padding:8px 0}.quarter-month b{font-size:13px}.quarter-month span{font-size:11px;line-height:1.42}.req-page .req-note{display:grid;grid-template-columns:1.2fr 1.1fr 1fr;gap:10px;height:70px;margin-bottom:10px}.req-note span{background:#0d3a6f;color:#cfe4fa;border-radius:8px;padding:9px;font-size:10px;line-height:1.35}.req-note b{display:block;color:#7cdbff;font-size:11px;margin-bottom:3px}.req-table{height:488px}.req-table table{font-size:10px}.req-table th{padding:7px 8px}.req-table td{padding:6px 8px}.req-foot{position:absolute;left:54px;right:54px;bottom:20px;background:#eaf3ff;border-radius:8px;padding:9px 12px;color:#315e8d;font-weight:700;font-size:12px}.lower-page .req-table{height:430px}.lower-page table{font-size:9.5px}.lower-page td{padding:5px 7px}.req-boundary-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px}.req-boundary-grid div{background:#eef6ff;border-radius:7px;padding:8px}.req-boundary-grid b,.req-boundary-grid span{display:block}.req-boundary-grid b{font-size:11px;color:#19588f}.req-boundary-grid span{font-size:9px;line-height:1.35;color:#52667b;margin-top:2px}.page.closing{background:radial-gradient(circle at 75% 20%,#1c4f8d,#0b2a50 42%,#061529 80%);color:#fff}.page.closing:before{background-image:linear-gradient(rgba(100,180,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(100,180,255,.07) 1px,transparent 1px)}.page.closing .head-copy h1{color:#fff;font-size:38px}.page.closing .head-copy p{color:#8edcff;font-size:18px}.page.closing .section-tag{display:none}.closing-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;height:185px}.closing-grid section{border:1px solid rgba(112,189,255,.3);background:rgba(10,45,86,.56);border-radius:12px;padding:16px}.closing-grid span{font-size:11px;color:#82d8ff}.closing-grid b{display:block;font-size:16px;line-height:1.5;margin-top:10px;color:#e9f4ff}.closing-judge{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}.closing-judge div{background:rgba(255,255,255,.08);border-radius:10px;padding:12px}.closing-judge b,.closing-judge span{display:block}.closing-judge b{color:#78dbff}.closing-judge span{font-size:12px;color:#c9dcf1;margin-top:4px}.closing-special{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}.closing-special span{background:rgba(8,35,70,.65);border-left:3px solid #54c6f2;border-radius:7px;padding:11px;font-size:12px;color:#bfd7ef}.closing-special b{display:block;color:#fff;margin-bottom:3px}.closing-line{position:absolute;left:54px;right:54px;bottom:22px;text-align:center;font-size:18px;color:#bfe5ff;background:rgba(11,92,255,.18);border:1px solid rgba(81,169,255,.3);border-radius:11px;padding:15px}.closing-line i{font-style:normal;color:#66dcff;margin:0 13px}.page.closing .chapter-flag{display:none}.hidden{display:none!important}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""


JS = r"""
(() => {
  const canvas = document.getElementById('canvas');
  const pages = [...document.querySelectorAll('.page')];
  const total = pages.length;
  let cur = 0;
  const charts = new Map();
  const titles = PAGES.map(p => p.title.replace(/<[^>]+>/g,' '));

  function fit(){
    const s = Math.min(innerWidth/1600, innerHeight/900);
    canvas.style.transform = `scale(${s})`;
  }
  addEventListener('resize', () => { fit(); requestAnimationFrame(() => charts.forEach(c => c.resize())); });
  fit();

  const drop = document.getElementById('navDrop');
  function buildNav(){
    let html = '', last = '';
    PAGES.forEach((p,i)=>{
      if(p.chapter !== last){ html += `<div class="nd-group">${p.chapter}</div>`; last=p.chapter; }
      html += `<button class="nd-item" data-goto="${i}"><b>${String(i+1).padStart(2,'0')}</b><span>${p.title.replace(/<[^>]+>/g,' ')}</span></button>`;
    });
    drop.innerHTML = html;
  }
  buildNav();
  document.getElementById('navBtn').onclick = e => { e.stopPropagation(); drop.classList.toggle('open'); };
  addEventListener('click', e => { if(!e.target.closest('#navDrop') && !e.target.closest('#navBtn')) drop.classList.remove('open'); });
  document.querySelectorAll('[data-goto]').forEach(el => el.onclick = e => { e.stopPropagation(); go(+el.dataset.goto); });

  function radarOpt(){
    return {animationDuration:600, radar:{indicator:[{name:'业务规则'},{name:'功能修改'},{name:'测试回归'},{name:'接口异常'},{name:'调度异常'},{name:'版本发布'},{name:'问题分析'}],radius:'68%',splitNumber:2,axisName:{color:'#5d7188',fontSize:10},splitArea:{areaStyle:{color:['#fff','#f4f8fd']}},splitLine:{lineStyle:{color:'#dce7f4'}},axisLine:{lineStyle:{color:'#dce7f4'}}},series:[{type:'radar',data:[{value:[100,100,100,100,100,100,100],name:'已定义核验要求',symbolSize:4,lineStyle:{color:'#0b5cff'},areaStyle:{color:'rgba(11,92,255,.16)'},itemStyle:{color:'#0b5cff'}}]}],tooltip:{trigger:'item',formatter:'七个核验维度均已在方案中定义。<br>本图表示核验框架覆盖，不代表成熟度评分。'}};
  }
  function scaleOpt(){
    const d=[['系统用户',400],['年均合同',350],['调度任务',110],['Java 文件',5000],['数据表',1190]];
    return {grid:{left:90,right:28,top:22,bottom:44},tooltip:{trigger:'axis',axisPointer:{type:'shadow'},formatter:p=>`${p[0].name}<br><b>${p[0].value.toLocaleString()}</b>`},xAxis:{type:'log',axisLabel:{color:'#718299'},splitLine:{lineStyle:{color:'#e6eef7'}}},yAxis:{type:'category',data:d.map(x=>x[0]).reverse(),axisLabel:{color:'#40536a'},axisTick:{show:false},axisLine:{show:false}},series:[{type:'bar',data:d.map(x=>x[1]).reverse(),barWidth:18,itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#7fd7f0'},{offset:1,color:'#0b5cff'}]),borderRadius:[0,8,8,0]},label:{show:true,position:'right',formatter:p=>p.value.toLocaleString(),color:'#264d78',fontWeight:700}}]};
  }
  function proofOpt(){
    return {grid:{left:92,right:35,top:30,bottom:30},tooltip:{trigger:'axis'},xAxis:{type:'value',axisLabel:{formatter:v=>v>=1000000?(v/10000)+'万':v/10000+'万',color:'#718299'},splitLine:{lineStyle:{color:'#e3ecf6'}}},yAxis:{type:'category',data:['性能测试覆盖','并发用户场景'],axisLabel:{color:'#40536a'},axisTick:{show:false},axisLine:{show:false}},series:[{type:'bar',data:[1500000,100],barWidth:24,itemStyle:{color:'#0b5cff',borderRadius:[0,7,7,0]},label:{show:true,position:'right',formatter:p=>p.dataIndex===0?'20 万—150 万行':'50—100 并发',color:'#25527f',fontWeight:700}}]};
  }
  function aiOpt(){
    return {title:{text:'度量口径已定义，实际数据在相近复杂度需求中采集',left:'center',top:18,textStyle:{fontSize:11,color:'#5f7288',fontWeight:'normal'}},grid:{left:38,right:30,top:62,bottom:25},xAxis:{type:'category',data:['代码定位','开发准备','测试准备','评审返工','遗漏场景','投产后缺陷'],axisLabel:{fontSize:9,color:'#60758d',interval:0}},yAxis:{show:false},series:[{type:'bar',data:[1,1,1,1,1,1],barWidth:16,itemStyle:{color:'#dce9f7',borderRadius:[4,4,0,0]},label:{show:true,position:'top',formatter:'待对比',fontSize:9,color:'#698099'}}],tooltip:{show:false}};
  }
  function ganttOpt(){
    const tasks=[{name:'立项准备',s:0,e:3,c:'#6ea7e8'},{name:'岗位交接',s:3,e:7,c:'#0b5cff'},{name:'资产接口',s:4,e:9,c:'#0fa88c'},{name:'报表迁移',s:0,e:12,c:'#6c63d9'},{name:'信创适配',s:5,e:11,c:'#d5a94e'},{name:'智能体',s:1,e:11,c:'#10a9c8'},{name:'需求交付',s:2,e:12,c:'#d46a74'}];
    return {grid:{left:100,right:30,top:20,bottom:30},tooltip:{trigger:'item',formatter:p=>`${p.name}<br>第 ${p.value[1]+1}—${p.value[2]} 月`},xAxis:{type:'value',min:0,max:12,interval:1,axisLabel:{formatter:v=>v===12?'12月':v+1+'月',color:'#718299'},splitLine:{lineStyle:{color:'#e5edf7'}}},yAxis:{type:'category',data:tasks.map(x=>x.name).reverse(),axisTick:{show:false},axisLine:{show:false},axisLabel:{color:'#40536a'}},series:[{type:'custom',renderItem:(p,api)=>{const y=api.coord([0,api.value(0)])[1],s=api.coord([api.value(1),api.value(0)]),e=api.coord([api.value(2),api.value(0)]),h=18;return {type:'rect',shape:{x:s[0],y:y-h/2,width:e[0]-s[0],height:h,r:7},style:{fill:api.value(3),opacity:.88}}},encode:{x:[1,2],y:0},data:tasks.map((t,i)=>[tasks.length-1-i,t.s,t.e,t.c])}]};
  }
  function getChart(el){
    if(!el || el.__echart) return el && el.__echart;
    if(typeof echarts==='undefined') return null;
    const c=echarts.init(el,null,{renderer:'canvas'}); el.__echart=c; return c;
  }
  function initCharts(i){
    const p=PAGES[i]; if(!p.chart) return;
    requestAnimationFrame(()=>setTimeout(()=>{
      let c,o;
      if(p.chart==='scale'){c=getChart(document.getElementById('chartScale'));o=scaleOpt()}
      if(p.chart==='radar'){c=getChart(document.getElementById('chartRadar'));o=radarOpt()}
      if(p.chart==='proof'){c=getChart(document.getElementById('chartProof'));o=proofOpt()}
      if(p.chart==='aidev'){c=getChart(document.getElementById('chartAIDev'));o=aiOpt()}
      if(p.chart==='gantt'){c=getChart(document.getElementById('chartGantt'));o=ganttOpt()}
      if(c&&o){c.setOption(o,true);charts.set(i,c);c.resize();}
    },80));
  }

  function runQA(n){if(!location.search.includes('qa'))return;setTimeout(()=>{const root=pages[n], bad=[];root.querySelectorAll('.page-body *').forEach(el=>{if(['CANVAS','SCRIPT','STYLE','SVG'].includes(el.tagName))return;const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')return;if(el.scrollHeight>el.clientHeight+4||el.scrollWidth>el.clientWidth+4){bad.push(el.className||el.tagName)}});let out=document.getElementById('qaResult');if(!out){out=document.createElement('pre');out.id='qaResult';out.style.display='none';document.body.appendChild(out)}out.textContent='QA '+String(n+1).padStart(2,'0')+' '+bad.length+' '+bad.slice(0,8).join('|');},900)}
  function go(n){
    if(n<0||n>=total||n===cur&&pages[n].classList.contains('active')) return;
    pages[cur].classList.remove('active'); pages[n].classList.add('active'); cur=n;
    document.getElementById('chapterChip').textContent = PAGES[n].chapter + ' · ' + PAGES[n].section;
    document.getElementById('pageNow').textContent = String(n+1).padStart(2,'0');
    document.getElementById('progress').style.width = ((n+1)/total*100)+'%';
    document.querySelectorAll('.nd-item').forEach(x=>x.classList.toggle('active',+x.dataset.goto===n));
    document.getElementById('prevBtn').disabled=n===0; document.getElementById('nextBtn').disabled=n===total-1;
    drop.classList.remove('open'); initCharts(n); runQA(n);
    try{history.replaceState(null,'','#slide-'+(n+1));}catch(_){}
  }
  document.getElementById('prevBtn').onclick=()=>go(cur-1);
  document.getElementById('nextBtn').onclick=()=>go(cur+1);
  addEventListener('keydown',e=>{ if(['ArrowRight','ArrowDown',' '].includes(e.key)){e.preventDefault();go(cur+1)} if(['ArrowLeft','ArrowUp'].includes(e.key)){e.preventDefault();go(cur-1)} if(e.key==='Home')go(0); if(e.key==='End')go(total-1); });
  document.querySelectorAll('.cap-tabs button').forEach(btn=>btn.onclick=()=>{const root=btn.closest('.capability-layout');root.querySelectorAll('.cap-tabs button').forEach(b=>b.classList.toggle('active',b===btn));root.querySelectorAll('.cap-pane').forEach(p=>p.classList.toggle('active',p.dataset.pane===btn.dataset.tab));if(btn.dataset.tab==='proof'){initCharts(28);}});
  let sx=0; canvas.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true}); canvas.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)go(cur+(dx<0?1:-1));},{passive:true});
  const start = Number((location.hash.match(/slide-(\d+)/)||[])[1]||1)-1;
  go(Math.max(0,Math.min(total-1,start)));
})();
"""


def render() -> str:
    nav_pages = [{"chapter": s["chapter"], "section": s["section"], "title": escape(s["title"], quote=True), "chart": s.get("chart", "")} for s in SLIDES]
    import json
    page_html = []
    for s in SLIDES:
        if s["n"] == 1:
            inner = f'<div class="head-copy"><h1>{s["title"]}</h1><p>{s["lead"]}</p></div>{s["body"]}'
        elif s["n"] == 46:
            inner = f'<div class="page-head"><div class="head-copy"><h1>{s["title"]}</h1><p>{s["lead"]}</p></div><div class="section-tag">{s["section"]}</div></div><div class="page-body">{s["body"]}</div>'
        else:
            inner = f'<div class="page-head"><div class="head-copy"><h1>{s["title"]}</h1><p>{s["lead"]}</p></div><div class="section-tag">{s["section"]}</div></div><div class="page-body">{s["body"]}</div>'
        page_html.append(f'<section class="page {s["cls"]}" id="page{s["n"]}" data-chart="{s.get("chart", "")}">{inner}</section>')
    pages_js = json.dumps(nav_pages, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>华夏金融租赁 · 融资租赁核心业务系统开发与运维承接方案</title><script src="../assets/vendor/echarts.min.js"></script><style>{CSS}</style></head>
<body><div class="viewport"><main class="canvas" id="canvas">
<header class="topbar"><div class="brands"><img src="../assets/huaxia.png" alt="华夏金融租赁"><i></i><img src="../assets/logo-esen.svg" alt="亿信华辰"></div><button class="nav-btn" id="navBtn">☰ 目录</button><div class="top-title">2027 年度融资租赁核心业务系统开发与运维承接方案</div><div class="chapter-chip" id="chapterChip"></div></header>
<div class="progress" id="progress"></div><nav class="nav-drop" id="navDrop"></nav>
{''.join(page_html)}
<footer class="footer"><span>华夏金融租赁 × 亿信华辰 · 2027 年度开发与运维承接方案 · V6.0</span><div class="footer-controls"><button id="prevBtn">‹</button><b id="pageNow">01</b><span>/ {len(SLIDES)}</span><button id="nextBtn">›</button></div></footer>
</main></div><script>const PAGES={pages_js};</script><script>{JS}</script></body></html>'''


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes, {len(SLIDES)} slides)")







