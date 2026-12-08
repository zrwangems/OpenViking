# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/ePWM.md
"""块描述：ePWM Type 1-4（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ePWM Type 1-4"
TITLE = "ePWM"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/ePWM.md",
    "C2000 Microcontroller Blockset/C2803x/ePWM.md",
    "C2000 Microcontroller Blockset/C2805x/ePWM.md",
    "C2000 Microcontroller Blockset/C2806x/ePWM.md",
    "C2000 Microcontroller Blockset/F280013x/ePWM.md",
    "C2000 Microcontroller Blockset/F280015x/ePWM.md",
    "C2000 Microcontroller Blockset/F28002x/ePWM.md",
    "C2000 Microcontroller Blockset/F28003x/ePWM.md",
    "C2000 Microcontroller Blockset/F28004x/ePWM.md",
    "C2000 Microcontroller Blockset/F2807x/ePWM.md",
    "C2000 Microcontroller Blockset/F2837xD/ePWM.md",
    "C2000 Microcontroller Blockset/F2837xS/ePWM.md",
    "C2000 Microcontroller Blockset/F28p55x/ePWM.md",
    "C2000 Microcontroller Blockset/F28p65x/ePWM.md",
    "C2000 Microcontroller Blockset/F29H85x/ePWM.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/ePWM.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/ePWM.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/ePWM.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成增强型脉宽调制（ePWM）波形"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "将 Type 1 至 Type 4 增强型脉宽调制器 (ePWM) 配置为生成 PWM 波形。可用的 ePWM 模块数量（ePWM1-ePWM16）因 C2000 处理器而异。有关 ePWM 类型的详细信息，请参阅 C2000 Real-Time Control Peripheral Reference Guide。 使用此模块生成 ePWM 波形。C28x 器件上有多个 ePWM 模块 可用。每个模块生成两个 PWM 信号 ePWMA 和 ePWMB。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Allow use of 16 HRPWMs (for C28044) instead of 6 PWMs", "Allow use of 16 HRPWMs (for C28044) instead of 6 PWMs", "当 PWM 分辨率过低时启用 HRPWM", "toggle", "off"),
    ("Module", "Module", "指示要使用的 ePWM 模块", "choice", "ePWM1"),
    ("ePWMLink TBPRD", "ePWMLink TBPRD", "指示 ePWM 模块的 TBPRD 链接 Not", "choice", "Linked"),
    ("Timer period units", "Timer period units", "指示时间周期单位", "choice", "Clock cycles"),
    ("Specify timer period via", "Specify timer period via", "配置定时器周期值的来源", "choice", "Specify via dialog"),
    ("Timer period", "Timer period", "指示 ePWM 计数器的周期 64000", "value", None),
    ("Timer initial period", "Timer initial period", "指示波形的初始 ePWM 周期", "choice", "64000"),
    ("Active period register load option (PRDLD)", "Active period register load option (PRDLD)", "重新加载计数器周期寄存器时的事件", "choice", "Counter equals to zero"),
    ("Counting mode", "Counting mode", "指示 ePWM 计数器的计数模式", "choice", "Up-Down"),
    ("Synchronization action", "Synchronization action", "指定相位偏移的来源", "value", "Disable"),
    ("Counting direction after phase synchronization", "Counting direction after phase synchronization", "相位同步后的计数器方向", "choice", "Count down after sync"),
    ("Phase offset value (TBPHS)", "Phase offset value (TBPHS)", "指定 Phase offset value (TBPHS) 0", "value", None),
    ("Specify software synchronization via input port (SWFSYNC)", "Specify software synchronization via input port (SWFSYNC)", "指示相位偏移值", "toggle", "off"),
    ("Enable digital compare A event1 synchronization (DCAEVT1)", "Enable digital compare A event1 synchronization (DCAEVT1)", "基于 DCAEVT1 数字比较事件同步 ePWM 时间", "toggle", "off"),
    ("Enable digital compare B event1 synchronization (DCBEVT1)", "Enable digital compare B event1 synchronization (DCBEVT1)", "基于 DCBEVT1 数字比较事件同步 ePWM 时间", "toggle", "off"),
    ("Synchronization output (SYNCO)", "Synchronization output (SYNCO)", "生成时基同步输出信号的事件", "value", "Disable"),
    ("Peripheral synchronization event (PWMSYNCSEL)", "Peripheral synchronization event (PWMSYNCSEL)", "时基计数器外设同步 Counter equals to period", "value", "(CTR=PRD)"),
    ("Time base clock (TBCLK) prescaler divider", "Time base clock (TBCLK) prescaler divider", "对应于 CLKDIV 的时基时钟", "value", "(TBCLK) prescaler divider corresponding to CLKDIV 1"),
    ("High speed time base clock (HSPCLKDIV) prescaler divider", "High speed time base clock (HSPCLKDIV) prescaler divider", "高速时基时钟", "choice", "(HSPCLKDIV) prescaler divider 1"),
    ("Enable swap module A and B", "Enable swap module A and B", "交换模块 A 和 B 的输出信号", "toggle", "off"),
    ("Enable ePWM#x", "Enable ePWM#x", "启用 ePWMx 输出信号", "toggle", "off"),
    ("Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)", "Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)", "确定动作限定器 (AQ) 子模块的行为 Set", "value", None),
    ("Add continuous software force input port, Continuous software force logic, Reload condition for software force", "Add continuous software force input port, Continuous software force logic, Reload condition for software force", "确定动作限定器 (AQ) 子模块如何处理 S/W 强制事件 Load on counter equals to zero (CTR=Zero)", "value", None),
    ("Inverted version of ePWM#A", "Inverted version of ePWM#A", "反转 ePWM#A 信号", "toggle", "off"),
    ("Enable high resolution PWM (HRPWM)", "Enable high resolution PWM (HRPWM)", "启用高分辨率 PWM 设置", "toggle", "off"),
    ("ePWMLink CMPx", "ePWMLink CMPx", "ePWM 模块的链接 Not", "choice", "Linked"),
    ("CMPx Units", "CMPx Units", "比较寄存器使用的单位", "choice", "Clock cycles"),
    ("Specify CMPx Via", "Specify CMPx Via", "脉冲宽度源", "choice", "Specify via dialog"),
    ("CMPx Value/CMPx Initial Value", "CMPx Value/CMPx Initial Value", "脉冲宽度值 32000", "value", None),
    ("Reload for compare x Register (SHDWxMODE)", "Reload for compare x Register (SHDWxMODE)", "计数器周期复位的时间 Counter equals to zero", "value", "(CTR=Zero)"),
    ("Use deadband for ePWM#A, Use deadband for ePWM#B", "Use deadband for ePWM#A, Use deadband for ePWM#B", "启用死区", "toggle", "off"),
    ("Enable half-cycle clocking", "Enable half-cycle clocking", "双倍死区分辨率", "toggle", "off"),
    ("Deadband Polarity", "Deadband Polarity", "死区时间内的 ePWM 输出状态 Active high", "choice", "(AH)"),
    ("Signal source for rising edge (RED)", "Signal source for rising edge (RED)", "上升沿源", "choice", "ePWMxA"),
    ("Signal source for falling edge (FED)", "Signal source for falling edge (FED)", "下降沿源", "choice", "ePWMxA"),
    ("Deadband period units", "Deadband period units", "指示死区周期单位", "choice", "Clock cycles"),
    ("Deadband period source", "Deadband period source", "控制逻辑源", "choice", "Specify via dialog"),
    ("Deadband Rising edge (RED) period (0-16383)", "Deadband Rising edge (RED) period (0-16383)", "RED 延迟时间值 0", "value", None),
    ("Deadband Falling edge (FED) period", "Deadband Falling edge (FED) period", "FED 延迟时间值 0", "value", None),
    ("Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)", "Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)", "将影子寄存器传送到活动寄存器所对应的事件", "value", "Immediate without using shadow"),
    ("Enable ADC start of conversion for module A", "Enable ADC start of conversion for module A", "ADC 转换开始事件", "toggle", "off"),
    ("Number of event for start of conversion for Module A (SOCA) to be generated", "Number of event for start of conversion for Module A (SOCA) to be generated", "事件起始编号", "choice", "First event"),
    ("Start of conversion for module A event selection", "Start of conversion for module A event selection", "指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero", "value", "(CTR=Zero)"),
    ("Enable ADC start of conversion for module B", "Enable ADC start of conversion for module B", "ADC 转换开始事件", "toggle", "off"),
    ("Number of event for start of conversion for Module B (SOCB) to be generated", "Number of event for start of conversion for Module B (SOCB) to be generated", "事件起始编号", "choice", "First event"),
    ("Start of conversion for module B event selection", "Start of conversion for module B event selection", "指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero", "choice", "(CTR=Zero)"),
    ("Enable ePWM interrupt", "Enable ePWM interrupt", "生成 ePWM 中断", "choice", "Disabled"),
    ("Number of event for interrupt to be generated", "Number of event for interrupt to be generated", "指定触发 ePWM 中断的事件数", "choice", "First event"),
    ("Interrupt counter match event condition", "Interrupt counter match event condition", "指示触发 ePWM 中断的计数器匹配条件 Counter equals to zero (CTR=Zero)", "value", None),
    ("Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)", "Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)", "指示常规生成的 PWM 的有效分辨率", "toggle", "off"),
    ("Enable HRPWM Duty on ePWM#A(HRPWM - duty)", "Enable HRPWM Duty on ePWM#A(HRPWM - duty)", "指示比较值的小数部分", "toggle", "off"),
    ("High resolution PWM (HRPWM) Load mode on ePWM#A", "High resolution PWM (HRPWM) Load mode on ePWM#A", "确定何时将 CMPAHR 影子值传送到活动寄存器 Counter equals to period", "value", "(CTR=PRD)"),
    ("High resolution PWM (HRPWM) control mode on ePWM#A", "High resolution PWM (HRPWM) control mode on ePWM#A", "指示控制模式", "choice", "Duty control mode"),
    ("High resolution PWM (HRPWM) edge control mode", "High resolution PWM (HRPWM) edge control mode", "指示边沿控制模式 Both", "choice", "Edge"),
    ("Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)", "Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)", "在死区上升沿延迟和下降沿延迟上启用 HRPWM 功能", "toggle", "off"),
    ("Use scale factor optimizer (SFO) software", "Use scale factor optimizer (SFO) software", "表示比例因子", "toggle", "off"),
    ("Enable auto convert", "Enable auto convert", "表示自动转换", "toggle", "off"),
    ("Chopper module enable", "Chopper module enable", "启用斩波模块", "toggle", "off"),
    ("Chopper frequency divider", "Chopper frequency divider", "确定斩波时钟的频率", "choice", "1"),
    ("Chopper clock cycles width of first pulse", "Chopper clock cycles width of first pulse", "用于快速硬开通功率开关的高能量首个脉冲", "choice", "1"),
    ("Chopper pulse duty cycle", "Chopper pulse duty cycle", "确定第二个及后续脉冲的占空比", "choice", "12.5%"),
    ("Trip zone source", "Trip zone source", "确定跳闸区信号控制逻辑的来源", "choice", "Specify via dialog"),
    ("Enable one-shot Trip-zone# (TZ#)", "Enable one-shot Trip-zone# (TZ#)", "在单次模式下启用对应的跳闸区信号", "toggle", "off"),
    ("Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)", "Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)", "启用对应事件信号作为事件 1 的 OST 跳闸源", "toggle", "off"),
    ("Enable cyclic Trip-zone# (TZ#)", "Enable cyclic Trip-zone# (TZ#)", "在逐周期模式下启用对应的跳闸区信号", "toggle", "off"),
    ("Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)", "Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)", "启用对应事件信号作为事件 2 的循环跳闸源", "toggle", "off"),
    ("Enable trip-zone one-shot interrupt (OST)", "Enable trip-zone one-shot interrupt (OST)", "使能跳变区单次中断", "toggle", "off"),
    ("Enable trip-zone cycle-by-cycle interrupt (CBC)", "Enable trip-zone cycle-by-cycle interrupt (CBC)", "使能跳变区逐周期中断", "toggle", "off"),
    ("Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)", "Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)", "使能数字比较器输出", "toggle", "off"),
    ("Clear cycle-by-cycle trip latch at", "Clear cycle-by-cycle trip latch at", "选择清除逐周期跳变锁存 Counter equals to zero", "value", "(CTR=Zero)"),
    ("ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to", "ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to", "确定要对 ePWM 输出考虑的操作", "choice", "No action"),
    ("Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)", "Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)", "数字比较高信号的源 GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for", "choice", "DCBH"),
    ("Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)", "Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)", "数字比较低信号的源 GPTRIP1SEL/(TZ1) for DCAL/GPTRIP1SEL/(TZ1) for", "value", "DCBL"),
    ("Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)", "Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)", "限定生成 DC 事件的信号", "value", "Event disabled"),
    ("DCAEVT# source select, DCBEVT# source select", "DCAEVT# source select, DCBEVT# source select", "数字比较事件源", "value", "Event disabled"),
    ("Pulse select", "Pulse select", "指示用于滤除事件发生的消隐窗口 Counter equals to zero", "choice", "(CTR=Zero)"),
    ("Blanking window inverted", "Blanking window inverted", "指示反相消隐窗口", "toggle", "off"),
    ("Blanking window offset", "Blanking window offset", "指示消隐窗口偏移 0", "value", None),
    ("Blanking window width", "Blanking window width", "指示消隐窗口的持续时间 0", "value", None),
    ("Filter output DCEVTFILT", "Filter output DCEVTFILT", "指示滤波器的源选择 Filtered version of DCAEVT1", "choice", "(DCAEVT1FILT)"),
    ("Enable counter capture", "Enable counter capture", "指示计数器捕获", "toggle", "off"),
)


def _get(values, name):
    """取实例参数值：参数名大小写、空白不敏感；没有就返回 None。"""
    for key, value in (values or {}).items():
        if str(key).strip().casefold() == name.casefold():
            return value
    return None


def _on(value):
    """开关量：实例里可能写 on/off、true/false、1/0。"""
    return value is True or str(value).strip().casefold() in ("on", "1", "true", "yes", "开")


def _same(value, wanted):
    """选择量比较：忽略空白和大小写，Slx 与对话框的写法可能有空格差。"""
    return "".join(str(value).split()).casefold() == "".join(wanted.split()).casefold()


def _one(value):
    """一个取值写进句子：压成一行，避免长表格把描述撑爆。"""
    text = " ".join(str(value).split())
    return text[:120].rstrip() + "…" if len(text) > 120 else text


def _ports_text():
    """端口一句：几个口、名字、方向与帮助原文的说明。"""
    if not PORTS:
        return "块无外部端口" if LANG == "zh" else "No external ports"
    if LANG == "zh":
        sides = {"input": "输入", "output": "输出", "conn": "连接输入", "lconn": "连接输入", "rconn": "连接输出"}
        head = f"{len(PORTS)} 个端口"
        joiner = "、"; sep = "；"
    else:
        sides = {"input": "input", "output": "output", "conn": "connection", "lconn": "connection", "rconn": "connection"}
        head = f"{len(PORTS)} port(s)"
        joiner = ", "; sep = "; "
    groups = []
    for name, direction, summary in PORTS:
        text = _cut(summary.split(" | ")[0].rstrip("，,、;； "))
        mark = (direction, text)
        if groups and groups[-1][0] == mark:
            groups[-1][1].append(name)
        else:
            groups.append([mark, [name]])
    detail = []
    for (direction, text), names in groups:
        side = sides.get(direction, direction)
        label = "、".join(names)
        if text:
            detail.append(f"{label}（{side}，{text}）" if LANG == "zh" else f"{label} ({side}: {text})")
        else:
            detail.append(f"{label}（{side}）" if LANG == "zh" else f"{label} ({side})")
    return head + sep + joiner.join(detail)


def _cut(text):
    """端口说明取头一段，超长按词边界截断，不从词中间切。"""
    if len(text) <= PORT_LIMIT:
        return text
    cut = text[:PORT_LIMIT]
    space = cut.rfind(" ")
    return cut[:space] if space > 12 else cut


def _traits_text():
    """特性一句：帮助页「模块特性」表里与行为有关的项。"""
    if not TRAITS:
        return ""
    return ("特性：" if LANG == "zh" else "Characteristics: ") + ("、".join(TRAITS) if LANG == "zh" else ", ".join(TRAITS))


def describe(values=None):
    """按这一实例的参数值返回模块表达式（一段话）。"""
    values = values or {}
    parts = []
    if SUMMARY:
        parts.append(SUMMARY)
    if ABOUT and ABOUT != SUMMARY:
        parts.append(ABOUT)
    parts.append(_ports_text())
    traits = _traits_text()
    if traits:
        parts.append(traits)
    _describe_params(values, parts)
    return _join(parts)


def _join(parts):
    """句间用分号，去掉重复的句末标点，压成一行。"""
    cleaned = []
    for part in parts:
        text = " ".join(str(part or "").split())
        for mark in "。！？；，、：":
            text = text.replace(mark + " ", mark)
        if text and text[-1] in "。．.;；,，、":
            if " = " not in text or text[-1] in "。．；，、":
                text = text[:-1].rstrip()
        if text:
            cleaned.append(text)
    if not cleaned:
        return ""
    sep = "；" if LANG == "zh" else "; "
    end = "。" if LANG == "zh" else "."
    return sep.join(cleaned) + end


def _describe_params(values, parts):
    """每个参数一段：开关量与选择量走文档取值分支，要填值的取实例值。"""
    # Allow use of 16 HRPWMs (for C28044) instead of 6 PWMs：开关量，if/else 分支
    _v = _get(values, "Allow use of 16 HRPWMs (for C28044) instead of 6 PWMs")
    if _v is None:
        parts.append("当 PWM 分辨率过低时启用 HRPWM = 关")
    elif _on(_v):
        parts.append("当 PWM 分辨率过低时启用 HRPWM = 开")
    else:
        parts.append("当 PWM 分辨率过低时启用 HRPWM = 关")
    # Module：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("指示要使用的 ePWM 模块 = ePWM1")
    elif _same(_v, "ePWM1"):
        parts.append("指示要使用的 ePWM 模块 = ePWM1")
    elif _same(_v, "ePWM2"):
        parts.append("指示要使用的 ePWM 模块 = ePWM2")
    elif _same(_v, "ePWM3"):
        parts.append("指示要使用的 ePWM 模块 = ePWM3")
    else:
        parts.append("指示要使用的 ePWM 模块 = " + _one(_v))
    # ePWMLink TBPRD：选择量，按文档取值分支
    _v = _get(values, "ePWMLink TBPRD")
    if _v is None:
        parts.append("指示 ePWM 模块的 TBPRD 链接 Not = Linked")
    elif _same(_v, "Linked"):
        parts.append("指示 ePWM 模块的 TBPRD 链接 Not = Linked")
    elif _same(_v, "ePWM2"):
        parts.append("指示 ePWM 模块的 TBPRD 链接 Not = ePWM2")
    elif _same(_v, "ePWM3"):
        parts.append("指示 ePWM 模块的 TBPRD 链接 Not = ePWM3")
    else:
        parts.append("指示 ePWM 模块的 TBPRD 链接 Not = " + _one(_v))
    # Timer period units：选择量，按文档取值分支
    _v = _get(values, "Timer period units")
    if _v is None:
        parts.append("指示时间周期单位 = Clock cycles")
    elif _same(_v, "Clock cycles"):
        parts.append("指示时间周期单位 = Clock cycles")
    elif _same(_v, "Seconds"):
        parts.append("指示时间周期单位 = Seconds")
    else:
        parts.append("指示时间周期单位 = " + _one(_v))
    # Specify timer period via：选择量，按文档取值分支
    _v = _get(values, "Specify timer period via")
    if _v is None:
        parts.append("配置定时器周期值的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("配置定时器周期值的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("配置定时器周期值的来源 = Input port")
    else:
        parts.append("配置定时器周期值的来源 = " + _one(_v))
    # Timer period：要填值或数据，取实例值或占位符
    _v = _get(values, "Timer period")
    if _v not in (None, ''):
        parts.append("指示 ePWM 计数器的周期 64000 = " + _one(_v))
    # Timer initial period：选择量，按文档取值分支
    _v = _get(values, "Timer initial period")
    if _v is None:
        parts.append("指示波形的初始 ePWM 周期 = 64000")
    elif _same(_v, "64000"):
        parts.append("指示波形的初始 ePWM 周期 = 64000")
    elif _same(_v, "0"):
        parts.append("指示波形的初始 ePWM 周期 = 0")
    else:
        parts.append("指示波形的初始 ePWM 周期 = " + _one(_v))
    # Active period register load option (PRDLD)：选择量，按文档取值分支
    _v = _get(values, "Active period register load option (PRDLD)")
    if _v is None:
        parts.append("重新加载计数器周期寄存器时的事件 = Counter equals to zero")
    elif _same(_v, "Counter equals to zero"):
        parts.append("重新加载计数器周期寄存器时的事件 = Counter equals to zero")
    elif _same(_v, "Counter equals to zero or SYNC event"):
        parts.append("重新加载计数器周期寄存器时的事件 = Counter equals to zero or SYNC event")
    elif _same(_v, "SYNC event"):
        parts.append("重新加载计数器周期寄存器时的事件 = SYNC event")
    elif _same(_v, "Immediate without using shadow"):
        parts.append("重新加载计数器周期寄存器时的事件 = Immediate without using shadow")
    else:
        parts.append("重新加载计数器周期寄存器时的事件 = " + _one(_v))
    # Counting mode：选择量，按文档取值分支
    _v = _get(values, "Counting mode")
    if _v is None:
        parts.append("指示 ePWM 计数器的计数模式 = Up-Down")
    elif _same(_v, "Up-Down"):
        parts.append("指示 ePWM 计数器的计数模式 = Up-Down")
    elif _same(_v, "Up"):
        parts.append("指示 ePWM 计数器的计数模式 = Up")
    elif _same(_v, "Down"):
        parts.append("指示 ePWM 计数器的计数模式 = Down")
    else:
        parts.append("指示 ePWM 计数器的计数模式 = " + _one(_v))
    # Synchronization action：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization action")
    if _v in (None, ''):
        parts.append("指定相位偏移的来源 = Disable")
    else:
        parts.append("指定相位偏移的来源 = " + _one(_v))
    # Counting direction after phase synchronization：选择量，按文档取值分支
    _v = _get(values, "Counting direction after phase synchronization")
    if _v is None:
        parts.append("相位同步后的计数器方向 = Count down after sync")
    elif _same(_v, "Count down after sync"):
        parts.append("相位同步后的计数器方向 = Count down after sync")
    elif _same(_v, "Count up after sync"):
        parts.append("相位同步后的计数器方向 = Count up after sync")
    else:
        parts.append("相位同步后的计数器方向 = " + _one(_v))
    # Phase offset value (TBPHS)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset value (TBPHS)")
    if _v not in (None, ''):
        parts.append("指定 Phase offset value (TBPHS) 0 = " + _one(_v))
    # Specify software synchronization via input port (SWFSYNC)：开关量，if/else 分支
    _v = _get(values, "Specify software synchronization via input port (SWFSYNC)")
    if _v is None:
        parts.append("指示相位偏移值 = 关")
    elif _on(_v):
        parts.append("指示相位偏移值 = 开")
    else:
        parts.append("指示相位偏移值 = 关")
    # Enable digital compare A event1 synchronization (DCAEVT1)：开关量，if/else 分支
    _v = _get(values, "Enable digital compare A event1 synchronization (DCAEVT1)")
    if _v is None:
        parts.append("基于 DCAEVT1 数字比较事件同步 ePWM 时间 = 关")
    elif _on(_v):
        parts.append("基于 DCAEVT1 数字比较事件同步 ePWM 时间 = 开")
    else:
        parts.append("基于 DCAEVT1 数字比较事件同步 ePWM 时间 = 关")
    # Enable digital compare B event1 synchronization (DCBEVT1)：开关量，if/else 分支
    _v = _get(values, "Enable digital compare B event1 synchronization (DCBEVT1)")
    if _v is None:
        parts.append("基于 DCBEVT1 数字比较事件同步 ePWM 时间 = 关")
    elif _on(_v):
        parts.append("基于 DCBEVT1 数字比较事件同步 ePWM 时间 = 开")
    else:
        parts.append("基于 DCBEVT1 数字比较事件同步 ePWM 时间 = 关")
    # Synchronization output (SYNCO)：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization output (SYNCO)")
    if _v in (None, ''):
        parts.append("生成时基同步输出信号的事件 = Disable")
    else:
        parts.append("生成时基同步输出信号的事件 = " + _one(_v))
    # Peripheral synchronization event (PWMSYNCSEL)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peripheral synchronization event (PWMSYNCSEL)")
    if _v in (None, ''):
        parts.append("时基计数器外设同步 Counter equals to period = (CTR=PRD)")
    else:
        parts.append("时基计数器外设同步 Counter equals to period = " + _one(_v))
    # Time base clock (TBCLK) prescaler divider：要填值或数据，取实例值或占位符
    _v = _get(values, "Time base clock (TBCLK) prescaler divider")
    if _v in (None, ''):
        parts.append("对应于 CLKDIV 的时基时钟 = (TBCLK) 预分频器分频值 1")
    else:
        parts.append("对应于 CLKDIV 的时基时钟 = " + _one(_v))
    # High speed time base clock (HSPCLKDIV) prescaler divider：选择量，按文档取值分支
    _v = _get(values, "High speed time base clock (HSPCLKDIV) prescaler divider")
    if _v is None:
        parts.append("高速时基时钟 = (HSPCLKDIV) 预分频器分频值 1")
    elif _same(_v, "(HSPCLKDIV) prescaler divider 1"):
        parts.append("高速时基时钟 = (HSPCLKDIV) 预分频器分频值 1")
    elif _same(_v, "2"):
        parts.append("高速时基时钟 = 2")
    elif _same(_v, "4"):
        parts.append("高速时基时钟 = 4")
    else:
        parts.append("高速时基时钟 = " + _one(_v))
    # Enable swap module A and B：开关量，if/else 分支
    _v = _get(values, "Enable swap module A and B")
    if _v is None:
        parts.append("交换模块 A 和 B 的输出信号 = 关")
    elif _on(_v):
        parts.append("交换模块 A 和 B 的输出信号 = 开")
    else:
        parts.append("交换模块 A 和 B 的输出信号 = 关")
    # Enable ePWM#x：开关量，if/else 分支
    _v = _get(values, "Enable ePWM#x")
    if _v is None:
        parts.append("启用 ePWMx 输出信号 = 关")
    elif _on(_v):
        parts.append("启用 ePWMx 输出信号 = 开")
    else:
        parts.append("启用 ePWMx 输出信号 = 关")
    # Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)：要填值或数据，取实例值或占位符
    _v = _get(values, "Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)")
    if _v not in (None, ''):
        parts.append("确定动作限定器 (AQ) 子模块的行为 Set = " + _one(_v))
    # Add continuous software force input port, Continuous software force logic, Reload condition for software force：要填值或数据，取实例值或占位符
    _v = _get(values, "Add continuous software force input port, Continuous software force logic, Reload condition for software force")
    if _v not in (None, ''):
        parts.append("确定动作限定器 (AQ) 子模块如何处理 S/W 强制事件 Load on counter equals to zero (CTR=Zero) = " + _one(_v))
    # Inverted version of ePWM#A：开关量，if/else 分支
    _v = _get(values, "Inverted version of ePWM#A")
    if _v is None:
        parts.append("反转 ePWM#A 信号 = 关")
    elif _on(_v):
        parts.append("反转 ePWM#A 信号 = 开")
    else:
        parts.append("反转 ePWM#A 信号 = 关")
    # Enable high resolution PWM (HRPWM)：开关量，if/else 分支
    _v = _get(values, "Enable high resolution PWM (HRPWM)")
    if _v is None:
        parts.append("启用高分辨率 PWM 设置 = 关")
    elif _on(_v):
        parts.append("启用高分辨率 PWM 设置 = 开")
    else:
        parts.append("启用高分辨率 PWM 设置 = 关")
    # ePWMLink CMPx：选择量，按文档取值分支
    _v = _get(values, "ePWMLink CMPx")
    if _v is None:
        parts.append("ePWM 模块的链接 Not = Linked")
    elif _same(_v, "Linked"):
        parts.append("ePWM 模块的链接 Not = Linked")
    elif _same(_v, "ePWM1"):
        parts.append("ePWM 模块的链接 Not = ePWM1")
    elif _same(_v, "ePWM2"):
        parts.append("ePWM 模块的链接 Not = ePWM2")
    else:
        parts.append("ePWM 模块的链接 Not = " + _one(_v))
    # CMPx Units：选择量，按文档取值分支
    _v = _get(values, "CMPx Units")
    if _v is None:
        parts.append("比较寄存器使用的单位 = Clock cycles")
    elif _same(_v, "Clock cycles"):
        parts.append("比较寄存器使用的单位 = Clock cycles")
    elif _same(_v, "Percentages"):
        parts.append("比较寄存器使用的单位 = Percentages")
    else:
        parts.append("比较寄存器使用的单位 = " + _one(_v))
    # Specify CMPx Via：选择量，按文档取值分支
    _v = _get(values, "Specify CMPx Via")
    if _v is None:
        parts.append("脉冲宽度源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("脉冲宽度源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("脉冲宽度源 = Input port")
    else:
        parts.append("脉冲宽度源 = " + _one(_v))
    # CMPx Value/CMPx Initial Value：要填值或数据，取实例值或占位符
    _v = _get(values, "CMPx Value/CMPx Initial Value")
    if _v not in (None, ''):
        parts.append("脉冲宽度值 32000 = " + _one(_v))
    # Reload for compare x Register (SHDWxMODE)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reload for compare x Register (SHDWxMODE)")
    if _v in (None, ''):
        parts.append("计数器周期复位的时间 Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("计数器周期复位的时间 Counter equals to zero = " + _one(_v))
    # Use deadband for ePWM#A, Use deadband for ePWM#B：开关量，if/else 分支
    _v = _get(values, "Use deadband for ePWM#A, Use deadband for ePWM#B")
    if _v is None:
        parts.append("启用死区 = 关")
    elif _on(_v):
        parts.append("启用死区 = 开")
    else:
        parts.append("启用死区 = 关")
    # Enable half-cycle clocking：开关量，if/else 分支
    _v = _get(values, "Enable half-cycle clocking")
    if _v is None:
        parts.append("双倍死区分辨率 = 关")
    elif _on(_v):
        parts.append("双倍死区分辨率 = 开")
    else:
        parts.append("双倍死区分辨率 = 关")
    # Deadband Polarity：选择量，按文档取值分支
    _v = _get(values, "Deadband Polarity")
    if _v is None:
        parts.append("死区时间内的 ePWM 输出状态 Active high = (AH)")
    elif _same(_v, "(AH)"):
        parts.append("死区时间内的 ePWM 输出状态 Active high = (AH)")
    elif _same(_v, "Active low (AL)"):
        parts.append("死区时间内的 ePWM 输出状态 Active high = Active low (AL)")
    elif _same(_v, "Active high complementary (AHC)"):
        parts.append("死区时间内的 ePWM 输出状态 Active high = Active high complementary (AHC)")
    elif _same(_v, "Active low complementary (ALC)"):
        parts.append("死区时间内的 ePWM 输出状态 Active high = Active low complementary (ALC)")
    else:
        parts.append("死区时间内的 ePWM 输出状态 Active high = " + _one(_v))
    # Signal source for rising edge (RED)：选择量，按文档取值分支
    _v = _get(values, "Signal source for rising edge (RED)")
    if _v is None:
        parts.append("上升沿源 = ePWMxA")
    elif _same(_v, "ePWMxA"):
        parts.append("上升沿源 = ePWMxA")
    elif _same(_v, "ePWMxB"):
        parts.append("上升沿源 = ePWMxB")
    else:
        parts.append("上升沿源 = " + _one(_v))
    # Signal source for falling edge (FED)：选择量，按文档取值分支
    _v = _get(values, "Signal source for falling edge (FED)")
    if _v is None:
        parts.append("下降沿源 = ePWMxA")
    elif _same(_v, "ePWMxA"):
        parts.append("下降沿源 = ePWMxA")
    elif _same(_v, "ePWMxB"):
        parts.append("下降沿源 = ePWMxB")
    else:
        parts.append("下降沿源 = " + _one(_v))
    # Deadband period units：选择量，按文档取值分支
    _v = _get(values, "Deadband period units")
    if _v is None:
        parts.append("指示死区周期单位 = Clock cycles")
    elif _same(_v, "Clock cycles"):
        parts.append("指示死区周期单位 = Clock cycles")
    elif _same(_v, "Seconds"):
        parts.append("指示死区周期单位 = Seconds")
    else:
        parts.append("指示死区周期单位 = " + _one(_v))
    # Deadband period source：选择量，按文档取值分支
    _v = _get(values, "Deadband period source")
    if _v is None:
        parts.append("控制逻辑源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("控制逻辑源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("控制逻辑源 = Input port")
    else:
        parts.append("控制逻辑源 = " + _one(_v))
    # Deadband Rising edge (RED) period (0-16383)：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband Rising edge (RED) period (0-16383)")
    if _v not in (None, ''):
        parts.append("RED 延迟时间值 0 = " + _one(_v))
    # Deadband Falling edge (FED) period：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband Falling edge (FED) period")
    if _v not in (None, ''):
        parts.append("FED 延迟时间值 0 = " + _one(_v))
    # Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)")
    if _v in (None, ''):
        parts.append("将影子寄存器传送到活动寄存器所对应的事件 = Immediate without using shadow")
    else:
        parts.append("将影子寄存器传送到活动寄存器所对应的事件 = " + _one(_v))
    # Enable ADC start of conversion for module A：开关量，if/else 分支
    _v = _get(values, "Enable ADC start of conversion for module A")
    if _v is None:
        parts.append("ADC 转换开始事件 = 关")
    elif _on(_v):
        parts.append("ADC 转换开始事件 = 开")
    else:
        parts.append("ADC 转换开始事件 = 关")
    # Number of event for start of conversion for Module A (SOCA) to be generated：选择量，按文档取值分支
    _v = _get(values, "Number of event for start of conversion for Module A (SOCA) to be generated")
    if _v is None:
        parts.append("事件起始编号 = First event")
    elif _same(_v, "First event"):
        parts.append("事件起始编号 = First event")
    elif _same(_v, "Second event"):
        parts.append("事件起始编号 = Second event")
    elif _same(_v, "Third event"):
        parts.append("事件起始编号 = Third event")
    else:
        parts.append("事件起始编号 = " + _one(_v))
    # Start of conversion for module A event selection：要填值或数据，取实例值或占位符
    _v = _get(values, "Start of conversion for module A event selection")
    if _v in (None, ''):
        parts.append("指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero = " + _one(_v))
    # Enable ADC start of conversion for module B：开关量，if/else 分支
    _v = _get(values, "Enable ADC start of conversion for module B")
    if _v is None:
        parts.append("ADC 转换开始事件 = 关")
    elif _on(_v):
        parts.append("ADC 转换开始事件 = 开")
    else:
        parts.append("ADC 转换开始事件 = 关")
    # Number of event for start of conversion for Module B (SOCB) to be generated：选择量，按文档取值分支
    _v = _get(values, "Number of event for start of conversion for Module B (SOCB) to be generated")
    if _v is None:
        parts.append("事件起始编号 = First event")
    elif _same(_v, "First event"):
        parts.append("事件起始编号 = First event")
    elif _same(_v, "Second event"):
        parts.append("事件起始编号 = Second event")
    elif _same(_v, "Third event"):
        parts.append("事件起始编号 = Third event")
    else:
        parts.append("事件起始编号 = " + _one(_v))
    # Start of conversion for module B event selection：选择量，按文档取值分支
    _v = _get(values, "Start of conversion for module B event selection")
    if _v is None:
        parts.append("指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero = (CTR=Zero)")
    elif _same(_v, "(CTR=Zero)"):
        parts.append("指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("指示触发 ADC 转换开始事件的计数器匹配条件 Counter equals to zero = " + _one(_v))
    # Enable ePWM interrupt：选择量，按文档取值分支
    _v = _get(values, "Enable ePWM interrupt")
    if _v is None:
        parts.append("生成 ePWM 中断 = Disabled")
    elif _same(_v, "Disabled"):
        parts.append("生成 ePWM 中断 = Disabled")
    elif _same(_v, "Enabled"):
        parts.append("生成 ePWM 中断 = Enabled")
    else:
        parts.append("生成 ePWM 中断 = " + _one(_v))
    # Number of event for interrupt to be generated：选择量，按文档取值分支
    _v = _get(values, "Number of event for interrupt to be generated")
    if _v is None:
        parts.append("指定触发 ePWM 中断的事件数 = First event")
    elif _same(_v, "First event"):
        parts.append("指定触发 ePWM 中断的事件数 = First event")
    elif _same(_v, "Second event to fifteenth event"):
        parts.append("指定触发 ePWM 中断的事件数 = Second event to fifteenth event")
    else:
        parts.append("指定触发 ePWM 中断的事件数 = " + _one(_v))
    # Interrupt counter match event condition：要填值或数据，取实例值或占位符
    _v = _get(values, "Interrupt counter match event condition")
    if _v not in (None, ''):
        parts.append("指示触发 ePWM 中断的计数器匹配条件 Counter equals to zero (CTR=Zero) = " + _one(_v))
    # Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)：开关量，if/else 分支
    _v = _get(values, "Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)")
    if _v is None:
        parts.append("指示常规生成的 PWM 的有效分辨率 = 关")
    elif _on(_v):
        parts.append("指示常规生成的 PWM 的有效分辨率 = 开")
    else:
        parts.append("指示常规生成的 PWM 的有效分辨率 = 关")
    # Enable HRPWM Duty on ePWM#A(HRPWM - duty)：开关量，if/else 分支
    _v = _get(values, "Enable HRPWM Duty on ePWM#A(HRPWM - duty)")
    if _v is None:
        parts.append("指示比较值的小数部分 = 关")
    elif _on(_v):
        parts.append("指示比较值的小数部分 = 开")
    else:
        parts.append("指示比较值的小数部分 = 关")
    # High resolution PWM (HRPWM) Load mode on ePWM#A：要填值或数据，取实例值或占位符
    _v = _get(values, "High resolution PWM (HRPWM) Load mode on ePWM#A")
    if _v in (None, ''):
        parts.append("确定何时将 CMPAHR 影子值传送到活动寄存器 Counter equals to period = (CTR=PRD)")
    else:
        parts.append("确定何时将 CMPAHR 影子值传送到活动寄存器 Counter equals to period = " + _one(_v))
    # High resolution PWM (HRPWM) control mode on ePWM#A：选择量，按文档取值分支
    _v = _get(values, "High resolution PWM (HRPWM) control mode on ePWM#A")
    if _v is None:
        parts.append("指示控制模式 = Duty control mode")
    elif _same(_v, "Duty control mode"):
        parts.append("指示控制模式 = Duty control mode")
    elif _same(_v, "Phase control mode"):
        parts.append("指示控制模式 = Phase control mode")
    else:
        parts.append("指示控制模式 = " + _one(_v))
    # High resolution PWM (HRPWM) edge control mode：选择量，按文档取值分支
    _v = _get(values, "High resolution PWM (HRPWM) edge control mode")
    if _v is None:
        parts.append("指示边沿控制模式 Both = Edge")
    elif _same(_v, "Edge"):
        parts.append("指示边沿控制模式 Both = Edge")
    elif _same(_v, "Rising Edge"):
        parts.append("指示边沿控制模式 Both = Rising Edge")
    elif _same(_v, "Falling Edge"):
        parts.append("指示边沿控制模式 Both = Falling Edge")
    else:
        parts.append("指示边沿控制模式 Both = " + _one(_v))
    # Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)：开关量，if/else 分支
    _v = _get(values, "Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)")
    if _v is None:
        parts.append("在死区上升沿延迟和下降沿延迟上启用 HRPWM 功能 = 关")
    elif _on(_v):
        parts.append("在死区上升沿延迟和下降沿延迟上启用 HRPWM 功能 = 开")
    else:
        parts.append("在死区上升沿延迟和下降沿延迟上启用 HRPWM 功能 = 关")
    # Use scale factor optimizer (SFO) software：开关量，if/else 分支
    _v = _get(values, "Use scale factor optimizer (SFO) software")
    if _v is None:
        parts.append("表示比例因子 = 关")
    elif _on(_v):
        parts.append("表示比例因子 = 开")
    else:
        parts.append("表示比例因子 = 关")
    # Enable auto convert：开关量，if/else 分支
    _v = _get(values, "Enable auto convert")
    if _v is None:
        parts.append("表示自动转换 = 关")
    elif _on(_v):
        parts.append("表示自动转换 = 开")
    else:
        parts.append("表示自动转换 = 关")
    # Chopper module enable：开关量，if/else 分支
    _v = _get(values, "Chopper module enable")
    if _v is None:
        parts.append("启用斩波模块 = 关")
    elif _on(_v):
        parts.append("启用斩波模块 = 开")
    else:
        parts.append("启用斩波模块 = 关")
    # Chopper frequency divider：选择量，按文档取值分支
    _v = _get(values, "Chopper frequency divider")
    if _v is None:
        parts.append("确定斩波时钟的频率 = 1")
    elif _same(_v, "1"):
        parts.append("确定斩波时钟的频率 = 1")
    elif _same(_v, "2"):
        parts.append("确定斩波时钟的频率 = 2")
    else:
        parts.append("确定斩波时钟的频率 = " + _one(_v))
    # Chopper clock cycles width of first pulse：选择量，按文档取值分支
    _v = _get(values, "Chopper clock cycles width of first pulse")
    if _v is None:
        parts.append("用于快速硬开通功率开关的高能量首个脉冲 = 1")
    elif _same(_v, "1"):
        parts.append("用于快速硬开通功率开关的高能量首个脉冲 = 1")
    elif _same(_v, "2"):
        parts.append("用于快速硬开通功率开关的高能量首个脉冲 = 2")
    else:
        parts.append("用于快速硬开通功率开关的高能量首个脉冲 = " + _one(_v))
    # Chopper pulse duty cycle：选择量，按文档取值分支
    _v = _get(values, "Chopper pulse duty cycle")
    if _v is None:
        parts.append("确定第二个及后续脉冲的占空比 = 12.5%")
    elif _same(_v, "12.5%"):
        parts.append("确定第二个及后续脉冲的占空比 = 12.5%")
    elif _same(_v, "25%"):
        parts.append("确定第二个及后续脉冲的占空比 = 25%")
    else:
        parts.append("确定第二个及后续脉冲的占空比 = " + _one(_v))
    # Trip zone source：选择量，按文档取值分支
    _v = _get(values, "Trip zone source")
    if _v is None:
        parts.append("确定跳闸区信号控制逻辑的来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("确定跳闸区信号控制逻辑的来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("确定跳闸区信号控制逻辑的来源 = Input port")
    else:
        parts.append("确定跳闸区信号控制逻辑的来源 = " + _one(_v))
    # Enable one-shot Trip-zone# (TZ#)：开关量，if/else 分支
    _v = _get(values, "Enable one-shot Trip-zone# (TZ#)")
    if _v is None:
        parts.append("在单次模式下启用对应的跳闸区信号 = 关")
    elif _on(_v):
        parts.append("在单次模式下启用对应的跳闸区信号 = 开")
    else:
        parts.append("在单次模式下启用对应的跳闸区信号 = 关")
    # Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)：开关量，if/else 分支
    _v = _get(values, "Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)")
    if _v is None:
        parts.append("启用对应事件信号作为事件 1 的 OST 跳闸源 = 关")
    elif _on(_v):
        parts.append("启用对应事件信号作为事件 1 的 OST 跳闸源 = 开")
    else:
        parts.append("启用对应事件信号作为事件 1 的 OST 跳闸源 = 关")
    # Enable cyclic Trip-zone# (TZ#)：开关量，if/else 分支
    _v = _get(values, "Enable cyclic Trip-zone# (TZ#)")
    if _v is None:
        parts.append("在逐周期模式下启用对应的跳闸区信号 = 关")
    elif _on(_v):
        parts.append("在逐周期模式下启用对应的跳闸区信号 = 开")
    else:
        parts.append("在逐周期模式下启用对应的跳闸区信号 = 关")
    # Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)：开关量，if/else 分支
    _v = _get(values, "Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)")
    if _v is None:
        parts.append("启用对应事件信号作为事件 2 的循环跳闸源 = 关")
    elif _on(_v):
        parts.append("启用对应事件信号作为事件 2 的循环跳闸源 = 开")
    else:
        parts.append("启用对应事件信号作为事件 2 的循环跳闸源 = 关")
    # Enable trip-zone one-shot interrupt (OST)：开关量，if/else 分支
    _v = _get(values, "Enable trip-zone one-shot interrupt (OST)")
    if _v is None:
        parts.append("使能跳变区单次中断 = 关")
    elif _on(_v):
        parts.append("使能跳变区单次中断 = 开")
    else:
        parts.append("使能跳变区单次中断 = 关")
    # Enable trip-zone cycle-by-cycle interrupt (CBC)：开关量，if/else 分支
    _v = _get(values, "Enable trip-zone cycle-by-cycle interrupt (CBC)")
    if _v is None:
        parts.append("使能跳变区逐周期中断 = 关")
    elif _on(_v):
        parts.append("使能跳变区逐周期中断 = 开")
    else:
        parts.append("使能跳变区逐周期中断 = 关")
    # Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)：开关量，if/else 分支
    _v = _get(values, "Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)")
    if _v is None:
        parts.append("使能数字比较器输出 = 关")
    elif _on(_v):
        parts.append("使能数字比较器输出 = 开")
    else:
        parts.append("使能数字比较器输出 = 关")
    # Clear cycle-by-cycle trip latch at：要填值或数据，取实例值或占位符
    _v = _get(values, "Clear cycle-by-cycle trip latch at")
    if _v in (None, ''):
        parts.append("选择清除逐周期跳变锁存 Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("选择清除逐周期跳变锁存 Counter equals to zero = " + _one(_v))
    # ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to：选择量，按文档取值分支
    _v = _get(values, "ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to")
    if _v is None:
        parts.append("确定要对 ePWM 输出考虑的操作 = No action")
    elif _same(_v, "No action"):
        parts.append("确定要对 ePWM 输出考虑的操作 = No action")
    elif _same(_v, "High"):
        parts.append("确定要对 ePWM 输出考虑的操作 = High")
    elif _same(_v, "Low"):
        parts.append("确定要对 ePWM 输出考虑的操作 = Low")
    elif _same(_v, "Hi-Z (High Impedance)"):
        parts.append("确定要对 ePWM 输出考虑的操作 = Hi-Z (High Impedance)")
    else:
        parts.append("确定要对 ePWM 输出考虑的操作 = " + _one(_v))
    # Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)：选择量，按文档取值分支
    _v = _get(values, "Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)")
    if _v is None:
        parts.append("数字比较高信号的源 GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = DCBH")
    elif _same(_v, "DCBH"):
        parts.append("数字比较高信号的源 GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = DCBH")
    elif _same(_v, "GPTRIP3SEL/(TZ3) for DCAH/GPTRIP7SEL for DCBH"):
        parts.append("数字比较高信号的源 GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = GPTRIP3SEL/(TZ3) for DCAH/GPTRIP7SEL for DCBH")
    else:
        parts.append("数字比较高信号的源 GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = " + _one(_v))
    # Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)")
    if _v in (None, ''):
        parts.append("数字比较低信号的源 GPTRIP1SEL/(TZ1) for DCAL/GPTRIP1SEL/(TZ1) for = DCBL")
    else:
        parts.append("数字比较低信号的源 GPTRIP1SEL/(TZ1) for DCAL/GPTRIP1SEL/(TZ1) for = " + _one(_v))
    # Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)：要填值或数据，取实例值或占位符
    _v = _get(values, "Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)")
    if _v in (None, ''):
        parts.append("限定生成 DC 事件的信号 = Event disabled")
    else:
        parts.append("限定生成 DC 事件的信号 = " + _one(_v))
    # DCAEVT# source select, DCBEVT# source select：要填值或数据，取实例值或占位符
    _v = _get(values, "DCAEVT# source select, DCBEVT# source select")
    if _v in (None, ''):
        parts.append("数字比较事件源 = Event disabled")
    else:
        parts.append("数字比较事件源 = " + _one(_v))
    # Pulse select：选择量，按文档取值分支
    _v = _get(values, "Pulse select")
    if _v is None:
        parts.append("指示用于滤除事件发生的消隐窗口 Counter equals to zero = (CTR=Zero)")
    elif _same(_v, "(CTR=Zero)"):
        parts.append("指示用于滤除事件发生的消隐窗口 Counter equals to zero = (CTR=Zero)")
    elif _same(_v, "Counter equals to period (CTR=PRD)"):
        parts.append("指示用于滤除事件发生的消隐窗口 Counter equals to zero = Counter equals to period (CTR=PRD)")
    else:
        parts.append("指示用于滤除事件发生的消隐窗口 Counter equals to zero = " + _one(_v))
    # Blanking window inverted：开关量，if/else 分支
    _v = _get(values, "Blanking window inverted")
    if _v is None:
        parts.append("指示反相消隐窗口 = 关")
    elif _on(_v):
        parts.append("指示反相消隐窗口 = 开")
    else:
        parts.append("指示反相消隐窗口 = 关")
    # Blanking window offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Blanking window offset")
    if _v not in (None, ''):
        parts.append("指示消隐窗口偏移 0 = " + _one(_v))
    # Blanking window width：要填值或数据，取实例值或占位符
    _v = _get(values, "Blanking window width")
    if _v not in (None, ''):
        parts.append("指示消隐窗口的持续时间 0 = " + _one(_v))
    # Filter output DCEVTFILT：选择量，按文档取值分支
    _v = _get(values, "Filter output DCEVTFILT")
    if _v is None:
        parts.append("指示滤波器的源选择 Filtered version of DCAEVT1 = (DCAEVT1FILT)")
    elif _same(_v, "(DCAEVT1FILT)"):
        parts.append("指示滤波器的源选择 Filtered version of DCAEVT1 = (DCAEVT1FILT)")
    elif _same(_v, "Filtered version of DCAEVT2 (DCAEVT2FILT)"):
        parts.append("指示滤波器的源选择 Filtered version of DCAEVT1 = Filtered version of DCAEVT2 (DCAEVT2FILT)")
    elif _same(_v, "Filtered version of DCBEVT1 (DCBEVT1FILT)"):
        parts.append("指示滤波器的源选择 Filtered version of DCAEVT1 = Filtered version of DCBEVT1 (DCBEVT1FILT)")
    elif _same(_v, "Filtered version of DCBEVT2 (DCBEVT2FILT)"):
        parts.append("指示滤波器的源选择 Filtered version of DCAEVT1 = Filtered version of DCBEVT2 (DCBEVT2FILT)")
    else:
        parts.append("指示滤波器的源选择 Filtered version of DCAEVT1 = " + _one(_v))
    # Enable counter capture：开关量，if/else 分支
    _v = _get(values, "Enable counter capture")
    if _v is None:
        parts.append("指示计数器捕获 = 关")
    elif _on(_v):
        parts.append("指示计数器捕获 = 开")
    else:
        parts.append("指示计数器捕获 = 关")

