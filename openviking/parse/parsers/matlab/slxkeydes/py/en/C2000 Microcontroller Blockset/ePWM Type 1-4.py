# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2802x/ePWM.md
"""块描述：ePWM Type 1-4（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ePWM Type 1-4"
TITLE = "ePWM"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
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
SUMMARY = "Generate enhanced Pulse Width Modulated (ePWM) waveforms"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Configures the Type 1 to Type 4 enhanced Pulse Width Modulator (ePWM) to generate PWM waveforms. The number of available ePWM modules (ePWM1-ePWM16) vary between C2000 processors."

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
    ("Allow use of 16 HRPWMs (for C28044) instead of 6 PWMs", "Allow use of 16 HRPWMs (for C28044) instead of 6 PWMs", "Enable HRPWM when PWM resolution is too low", "toggle", "off"),
    ("Module", "Module", "Indicates which ePWM module to use", "choice", "ePWM1"),
    ("ePWMLink TBPRD", "ePWMLink TBPRD", "Indicates TBPRD linking of ePWM module Not", "choice", "Linked"),
    ("Timer period units", "Timer period units", "Indicates time period units", "choice", "Clock cycles"),
    ("Specify timer period via", "Specify timer period via", "Configure source of timer period value", "choice", "Specify via dialog"),
    ("Timer period", "Timer period", "Indicates period of ePWM counter 64000", "value", None),
    ("Timer initial period", "Timer initial period", "Indicates initial ePWM period of the waveform", "choice", "64000"),
    ("Active period register load option (PRDLD)", "Active period register load option (PRDLD)", "Event at which counter period register is reloaded", "choice", "Counter equals to zero"),
    ("Counting mode", "Counting mode", "Indicates counting mode of ePWM counter", "choice", "Up-Down"),
    ("Synchronization action", "Synchronization action", "Specify source of phase offset", "value", "Disable"),
    ("Counting direction after phase synchronization", "Counting direction after phase synchronization", "Counter direction after phase synchronization", "choice", "Count down after sync"),
    ("Phase offset value (TBPHS)", "Phase offset value (TBPHS)", "Specify Phase offset value (TBPHS) 0", "value", None),
    ("Specify software synchronization via input port (SWFSYNC)", "Specify software synchronization via input port (SWFSYNC)", "Indicates phase offset value", "toggle", "off"),
    ("Enable digital compare A event1 synchronization (DCAEVT1)", "Enable digital compare A event1 synchronization (DCAEVT1)", "Synchronize ePWM time based on DCAEVT1 digital compare event", "toggle", "off"),
    ("Enable digital compare B event1 synchronization (DCBEVT1)", "Enable digital compare B event1 synchronization (DCBEVT1)", "Synchronize ePWM time based on DCBEVT1 digital compare event", "toggle", "off"),
    ("Synchronization output (SYNCO)", "Synchronization output (SYNCO)", "Event which generates a time base synchronization output signal", "value", "Disable"),
    ("Peripheral synchronization event (PWMSYNCSEL)", "Peripheral synchronization event (PWMSYNCSEL)", "Time-Base Counter Peripheral Synchronization Counter equals to period", "value", "(CTR=PRD)"),
    ("Time base clock (TBCLK) prescaler divider", "Time base clock (TBCLK) prescaler divider", "Time base clock", "value", "(TBCLK) prescaler divider corresponding to CLKDIV 1"),
    ("High speed time base clock (HSPCLKDIV) prescaler divider", "High speed time base clock (HSPCLKDIV) prescaler divider", "High speed time base clock", "choice", "(HSPCLKDIV) prescaler divider 1"),
    ("Enable swap module A and B", "Enable swap module A and B", "Swap output signals for module A and B", "toggle", "off"),
    ("Enable ePWM#x", "Enable ePWM#x", "Enables ePWMx output signals", "toggle", "off"),
    ("Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)", "Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)", "Determine Action Qualifier (AQ) submodule behavior Set", "value", None),
    ("Add continuous software force input port, Continuous software force logic, Reload condition for software force", "Add continuous software force input port, Continuous software force logic, Reload condition for software force", "Determines how action-qualifier (AQ) submodule handles S/W force event Load on counter equals to zero (CTR=Zero)", "value", None),
    ("Inverted version of ePWM#A", "Inverted version of ePWM#A", "Invert ePWM#A signal", "toggle", "off"),
    ("Enable high resolution PWM (HRPWM)", "Enable high resolution PWM (HRPWM)", "Enables high resolution PWM settings", "toggle", "off"),
    ("ePWMLink CMPx", "ePWMLink CMPx", "Linking of ePWM module Not", "choice", "Linked"),
    ("CMPx Units", "CMPx Units", "Units used by compare registers", "choice", "Clock cycles"),
    ("Specify CMPx Via", "Specify CMPx Via", "Pulse width source", "choice", "Specify via dialog"),
    ("CMPx Value/CMPx Initial Value", "CMPx Value/CMPx Initial Value", "Pulse width value 32000", "value", None),
    ("Reload for compare x Register (SHDWxMODE)", "Reload for compare x Register (SHDWxMODE)", "Time at which the counter period is reset Counter equals to zero", "value", "(CTR=Zero)"),
    ("Use deadband for ePWM#A, Use deadband for ePWM#B", "Use deadband for ePWM#A, Use deadband for ePWM#B", "Enables deadband area", "toggle", "off"),
    ("Enable half-cycle clocking", "Enable half-cycle clocking", "Double deadband resolution", "toggle", "off"),
    ("Deadband Polarity", "Deadband Polarity", "ePWM output state at deadband time Active high", "choice", "(AH)"),
    ("Signal source for rising edge (RED)", "Signal source for rising edge (RED)", "Raising edge source", "choice", "ePWMxA"),
    ("Signal source for falling edge (FED)", "Signal source for falling edge (FED)", "Falling edge source", "choice", "ePWMxA"),
    ("Deadband period units", "Deadband period units", "Indicates deadband period units", "choice", "Clock cycles"),
    ("Deadband period source", "Deadband period source", "Source of control logic", "choice", "Specify via dialog"),
    ("Deadband Rising edge (RED) period (0-16383)", "Deadband Rising edge (RED) period (0-16383)", "RED delay time value 0", "value", None),
    ("Deadband Falling edge (FED) period", "Deadband Falling edge (FED) period", "FED delay time value 0", "value", None),
    ("Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)", "Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)", "Event at which shadow register is transferred to active register", "value", "Immediate without using shadow"),
    ("Enable ADC start of conversion for module A", "Enable ADC start of conversion for module A", "Start of ADC conversion event", "toggle", "off"),
    ("Number of event for start of conversion for Module A (SOCA) to be generated", "Number of event for start of conversion for Module A (SOCA) to be generated", "Event start number", "choice", "First event"),
    ("Start of conversion for module A event selection", "Start of conversion for module A event selection", "Indicates counter match condition that triggers ADC start of conversion event Counter equals to zero", "value", "(CTR=Zero)"),
    ("Enable ADC start of conversion for module B", "Enable ADC start of conversion for module B", "Start of ADC conversion event", "toggle", "off"),
    ("Number of event for start of conversion for Module B (SOCB) to be generated", "Number of event for start of conversion for Module B (SOCB) to be generated", "Event start number", "choice", "First event"),
    ("Start of conversion for module B event selection", "Start of conversion for module B event selection", "Indicates the counter match condition that triggers an ADC start of conversion event Counter equals to zero", "choice", "(CTR=Zero)"),
    ("Enable ePWM interrupt", "Enable ePWM interrupt", "Generates ePWM interrupts", "choice", "Disabled"),
    ("Number of event for interrupt to be generated", "Number of event for interrupt to be generated", "Specifies the number of the event that triggers the ePWM interrupt", "choice", "First event"),
    ("Interrupt counter match event condition", "Interrupt counter match event condition", "Indicates the counter match condition that triggers ePWM interrupt Counter equals to zero (CTR=Zero)", "value", None),
    ("Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)", "Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)", "Indicates the effective resolution for conventionally generated PWM", "toggle", "off"),
    ("Enable HRPWM Duty on ePWM#A(HRPWM - duty)", "Enable HRPWM Duty on ePWM#A(HRPWM - duty)", "Indicates decimal part of the compare value", "toggle", "off"),
    ("High resolution PWM (HRPWM) Load mode on ePWM#A", "High resolution PWM (HRPWM) Load mode on ePWM#A", "Determines when to transfer CMPAHR shadow value to active register Counter equals to period", "value", "(CTR=PRD)"),
    ("High resolution PWM (HRPWM) control mode on ePWM#A", "High resolution PWM (HRPWM) control mode on ePWM#A", "Indicates the control mode", "choice", "Duty control mode"),
    ("High resolution PWM (HRPWM) edge control mode", "High resolution PWM (HRPWM) edge control mode", "Indicates the edge control mode Both", "choice", "Edge"),
    ("Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)", "Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)", "Enables HRPWM capabilities on Deadband Rising Edge Delay and Falling Edge Delay", "toggle", "off"),
    ("Use scale factor optimizer (SFO) software", "Use scale factor optimizer (SFO) software", "Indicates scale factor", "toggle", "off"),
    ("Enable auto convert", "Enable auto convert", "Indicates auto convert", "toggle", "off"),
    ("Chopper module enable", "Chopper module enable", "Enables chopper module", "toggle", "off"),
    ("Chopper frequency divider", "Chopper frequency divider", "Determines frequency of chopper clock", "choice", "1"),
    ("Chopper clock cycles width of first pulse", "Chopper clock cycles width of first pulse", "High-energy first pulse to turn on hard and fast power switch", "choice", "1"),
    ("Chopper pulse duty cycle", "Chopper pulse duty cycle", "Determines duty cycles of second and subsequent pulses", "choice", "12.5%"),
    ("Trip zone source", "Trip zone source", "Determines source of control logic for trip zone signals", "choice", "Specify via dialog"),
    ("Enable one-shot Trip-zone# (TZ#)", "Enable one-shot Trip-zone# (TZ#)", "Enables corresponding trip zone signal in one-shot mode", "toggle", "off"),
    ("Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)", "Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)", "Enables corresponding event signal as OST trip source for event 1", "toggle", "off"),
    ("Enable cyclic Trip-zone# (TZ#)", "Enable cyclic Trip-zone# (TZ#)", "Enables corresponding trip zone signal in cycle-by-cycle mode", "toggle", "off"),
    ("Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)", "Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)", "Enables corresponding event signal as cyclic trip source for event 2", "toggle", "off"),
    ("Enable trip-zone one-shot interrupt (OST)", "Enable trip-zone one-shot interrupt (OST)", "Enables trip zone one-shot interrupt", "toggle", "off"),
    ("Enable trip-zone cycle-by-cycle interrupt (CBC)", "Enable trip-zone cycle-by-cycle interrupt (CBC)", "Enables trip-zone cycle-by-cycle interrupt", "toggle", "off"),
    ("Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)", "Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)", "Enables digital comparator output", "toggle", "off"),
    ("Clear cycle-by-cycle trip latch at", "Clear cycle-by-cycle trip latch at", "Select clear cycle by cycle trip latch Counter equals to zero", "value", "(CTR=Zero)"),
    ("ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to", "ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to", "Determines action to consider on ePWM output", "choice", "No action"),
    ("Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)", "Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)", "Source for digital compare high signal GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for", "choice", "DCBH"),
    ("Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)", "Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)", "Source for digital compare low signal GPTRIP1SEL/(TZ1) for DCAL/GPTRIP1SEL/(TZ1) for", "value", "DCBL"),
    ("Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)", "Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)", "Qualify signals that generate DC events", "value", "Event disabled"),
    ("DCAEVT# source select, DCBEVT# source select", "DCAEVT# source select, DCBEVT# source select", "Digital compare event source", "value", "Event disabled"),
    ("Pulse select", "Pulse select", "Indicates blanking window which filters out event occurrences Counter equals to zero", "choice", "(CTR=Zero)"),
    ("Blanking window inverted", "Blanking window inverted", "Indicates the inverted blanking window", "toggle", "off"),
    ("Blanking window offset", "Blanking window offset", "Indicates offset blanking window 0", "value", None),
    ("Blanking window width", "Blanking window width", "Indicates duration of blanking window 0", "value", None),
    ("Filter output DCEVTFILT", "Filter output DCEVTFILT", "Indicates source select for filter Filtered version of DCAEVT1", "choice", "(DCAEVT1FILT)"),
    ("Enable counter capture", "Enable counter capture", "Indicates counter capture", "toggle", "off"),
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
        parts.append("Enable HRPWM when PWM resolution is too low = off")
    elif _on(_v):
        parts.append("Enable HRPWM when PWM resolution is too low = on")
    else:
        parts.append("Enable HRPWM when PWM resolution is too low = off")
    # Module：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("Indicates which ePWM module to use = ePWM1")
    elif _same(_v, "ePWM1"):
        parts.append("Indicates which ePWM module to use = ePWM1")
    elif _same(_v, "ePWM2"):
        parts.append("Indicates which ePWM module to use = ePWM2")
    elif _same(_v, "ePWM3"):
        parts.append("Indicates which ePWM module to use = ePWM3")
    else:
        parts.append("Indicates which ePWM module to use = " + _one(_v))
    # ePWMLink TBPRD：选择量，按文档取值分支
    _v = _get(values, "ePWMLink TBPRD")
    if _v is None:
        parts.append("Indicates TBPRD linking of ePWM module Not = Linked")
    elif _same(_v, "Linked"):
        parts.append("Indicates TBPRD linking of ePWM module Not = Linked")
    elif _same(_v, "ePWM2"):
        parts.append("Indicates TBPRD linking of ePWM module Not = ePWM2")
    elif _same(_v, "ePWM3"):
        parts.append("Indicates TBPRD linking of ePWM module Not = ePWM3")
    else:
        parts.append("Indicates TBPRD linking of ePWM module Not = " + _one(_v))
    # Timer period units：选择量，按文档取值分支
    _v = _get(values, "Timer period units")
    if _v is None:
        parts.append("Indicates time period units = Clock cycles")
    elif _same(_v, "Clock cycles"):
        parts.append("Indicates time period units = Clock cycles")
    elif _same(_v, "Seconds"):
        parts.append("Indicates time period units = Seconds")
    else:
        parts.append("Indicates time period units = " + _one(_v))
    # Specify timer period via：选择量，按文档取值分支
    _v = _get(values, "Specify timer period via")
    if _v is None:
        parts.append("Configure source of timer period value = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Configure source of timer period value = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Configure source of timer period value = Input port")
    else:
        parts.append("Configure source of timer period value = " + _one(_v))
    # Timer period：要填值或数据，取实例值或占位符
    _v = _get(values, "Timer period")
    if _v not in (None, ''):
        parts.append("Indicates period of ePWM counter 64000 = " + _one(_v))
    # Timer initial period：选择量，按文档取值分支
    _v = _get(values, "Timer initial period")
    if _v is None:
        parts.append("Indicates initial ePWM period of the waveform = 64000")
    elif _same(_v, "64000"):
        parts.append("Indicates initial ePWM period of the waveform = 64000")
    elif _same(_v, "0"):
        parts.append("Indicates initial ePWM period of the waveform = 0")
    else:
        parts.append("Indicates initial ePWM period of the waveform = " + _one(_v))
    # Active period register load option (PRDLD)：选择量，按文档取值分支
    _v = _get(values, "Active period register load option (PRDLD)")
    if _v is None:
        parts.append("Event at which counter period register is reloaded = Counter equals to zero")
    elif _same(_v, "Counter equals to zero"):
        parts.append("Event at which counter period register is reloaded = Counter equals to zero")
    elif _same(_v, "Counter equals to zero or SYNC event"):
        parts.append("Event at which counter period register is reloaded = Counter equals to zero or SYNC event")
    elif _same(_v, "SYNC event"):
        parts.append("Event at which counter period register is reloaded = SYNC event")
    elif _same(_v, "Immediate without using shadow"):
        parts.append("Event at which counter period register is reloaded = Immediate without using shadow")
    else:
        parts.append("Event at which counter period register is reloaded = " + _one(_v))
    # Counting mode：选择量，按文档取值分支
    _v = _get(values, "Counting mode")
    if _v is None:
        parts.append("Indicates counting mode of ePWM counter = Up-Down")
    elif _same(_v, "Up-Down"):
        parts.append("Indicates counting mode of ePWM counter = Up-Down")
    elif _same(_v, "Up"):
        parts.append("Indicates counting mode of ePWM counter = Up")
    elif _same(_v, "Down"):
        parts.append("Indicates counting mode of ePWM counter = Down")
    else:
        parts.append("Indicates counting mode of ePWM counter = " + _one(_v))
    # Synchronization action：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization action")
    if _v in (None, ''):
        parts.append("Specify source of phase offset = Disable")
    else:
        parts.append("Specify source of phase offset = " + _one(_v))
    # Counting direction after phase synchronization：选择量，按文档取值分支
    _v = _get(values, "Counting direction after phase synchronization")
    if _v is None:
        parts.append("Counter direction after phase synchronization = Count down after sync")
    elif _same(_v, "Count down after sync"):
        parts.append("Counter direction after phase synchronization = Count down after sync")
    elif _same(_v, "Count up after sync"):
        parts.append("Counter direction after phase synchronization = Count up after sync")
    else:
        parts.append("Counter direction after phase synchronization = " + _one(_v))
    # Phase offset value (TBPHS)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset value (TBPHS)")
    if _v not in (None, ''):
        parts.append("Specify Phase offset value (TBPHS) 0 = " + _one(_v))
    # Specify software synchronization via input port (SWFSYNC)：开关量，if/else 分支
    _v = _get(values, "Specify software synchronization via input port (SWFSYNC)")
    if _v is None:
        parts.append("Indicates phase offset value = off")
    elif _on(_v):
        parts.append("Indicates phase offset value = on")
    else:
        parts.append("Indicates phase offset value = off")
    # Enable digital compare A event1 synchronization (DCAEVT1)：开关量，if/else 分支
    _v = _get(values, "Enable digital compare A event1 synchronization (DCAEVT1)")
    if _v is None:
        parts.append("Synchronize ePWM time based on DCAEVT1 digital compare event = off")
    elif _on(_v):
        parts.append("Synchronize ePWM time based on DCAEVT1 digital compare event = on")
    else:
        parts.append("Synchronize ePWM time based on DCAEVT1 digital compare event = off")
    # Enable digital compare B event1 synchronization (DCBEVT1)：开关量，if/else 分支
    _v = _get(values, "Enable digital compare B event1 synchronization (DCBEVT1)")
    if _v is None:
        parts.append("Synchronize ePWM time based on DCBEVT1 digital compare event = off")
    elif _on(_v):
        parts.append("Synchronize ePWM time based on DCBEVT1 digital compare event = on")
    else:
        parts.append("Synchronize ePWM time based on DCBEVT1 digital compare event = off")
    # Synchronization output (SYNCO)：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization output (SYNCO)")
    if _v in (None, ''):
        parts.append("Event which generates a time base synchronization output signal = Disable")
    else:
        parts.append("Event which generates a time base synchronization output signal = " + _one(_v))
    # Peripheral synchronization event (PWMSYNCSEL)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peripheral synchronization event (PWMSYNCSEL)")
    if _v in (None, ''):
        parts.append("Time-Base Counter Peripheral Synchronization Counter equals to period = (CTR=PRD)")
    else:
        parts.append("Time-Base Counter Peripheral Synchronization Counter equals to period = " + _one(_v))
    # Time base clock (TBCLK) prescaler divider：要填值或数据，取实例值或占位符
    _v = _get(values, "Time base clock (TBCLK) prescaler divider")
    if _v in (None, ''):
        parts.append("Time base clock = (TBCLK) prescaler divider corresponding to CLKDIV 1")
    else:
        parts.append("Time base clock = " + _one(_v))
    # High speed time base clock (HSPCLKDIV) prescaler divider：选择量，按文档取值分支
    _v = _get(values, "High speed time base clock (HSPCLKDIV) prescaler divider")
    if _v is None:
        parts.append("High speed time base clock = (HSPCLKDIV) prescaler divider 1")
    elif _same(_v, "(HSPCLKDIV) prescaler divider 1"):
        parts.append("High speed time base clock = (HSPCLKDIV) prescaler divider 1")
    elif _same(_v, "2"):
        parts.append("High speed time base clock = 2")
    elif _same(_v, "4"):
        parts.append("High speed time base clock = 4")
    else:
        parts.append("High speed time base clock = " + _one(_v))
    # Enable swap module A and B：开关量，if/else 分支
    _v = _get(values, "Enable swap module A and B")
    if _v is None:
        parts.append("Swap output signals for module A and B = off")
    elif _on(_v):
        parts.append("Swap output signals for module A and B = on")
    else:
        parts.append("Swap output signals for module A and B = off")
    # Enable ePWM#x：开关量，if/else 分支
    _v = _get(values, "Enable ePWM#x")
    if _v is None:
        parts.append("Enables ePWMx output signals = off")
    elif _on(_v):
        parts.append("Enables ePWMx output signals = on")
    else:
        parts.append("Enables ePWMx output signals = off")
    # Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)：要填值或数据，取实例值或占位符
    _v = _get(values, "Action when counter=ZERO, Action when counter=period (PRD), Action when counter=CMPA on up-count (CAU), Action when counter=CMPA on down-count (CAD), Action when counter=CMPB on up-count (CBU), Action when counter=CMPB on down-count (CBD)")
    if _v not in (None, ''):
        parts.append("Determine Action Qualifier (AQ) submodule behavior Set = " + _one(_v))
    # Add continuous software force input port, Continuous software force logic, Reload condition for software force：要填值或数据，取实例值或占位符
    _v = _get(values, "Add continuous software force input port, Continuous software force logic, Reload condition for software force")
    if _v not in (None, ''):
        parts.append("Determines how action-qualifier (AQ) submodule handles S/W force event Load on counter equals to zero (CTR=Zero) = " + _one(_v))
    # Inverted version of ePWM#A：开关量，if/else 分支
    _v = _get(values, "Inverted version of ePWM#A")
    if _v is None:
        parts.append("Invert ePWM#A signal = off")
    elif _on(_v):
        parts.append("Invert ePWM#A signal = on")
    else:
        parts.append("Invert ePWM#A signal = off")
    # Enable high resolution PWM (HRPWM)：开关量，if/else 分支
    _v = _get(values, "Enable high resolution PWM (HRPWM)")
    if _v is None:
        parts.append("Enables high resolution PWM settings = off")
    elif _on(_v):
        parts.append("Enables high resolution PWM settings = on")
    else:
        parts.append("Enables high resolution PWM settings = off")
    # ePWMLink CMPx：选择量，按文档取值分支
    _v = _get(values, "ePWMLink CMPx")
    if _v is None:
        parts.append("Linking of ePWM module Not = Linked")
    elif _same(_v, "Linked"):
        parts.append("Linking of ePWM module Not = Linked")
    elif _same(_v, "ePWM1"):
        parts.append("Linking of ePWM module Not = ePWM1")
    elif _same(_v, "ePWM2"):
        parts.append("Linking of ePWM module Not = ePWM2")
    else:
        parts.append("Linking of ePWM module Not = " + _one(_v))
    # CMPx Units：选择量，按文档取值分支
    _v = _get(values, "CMPx Units")
    if _v is None:
        parts.append("Units used by compare registers = Clock cycles")
    elif _same(_v, "Clock cycles"):
        parts.append("Units used by compare registers = Clock cycles")
    elif _same(_v, "Percentages"):
        parts.append("Units used by compare registers = Percentages")
    else:
        parts.append("Units used by compare registers = " + _one(_v))
    # Specify CMPx Via：选择量，按文档取值分支
    _v = _get(values, "Specify CMPx Via")
    if _v is None:
        parts.append("Pulse width source = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Pulse width source = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Pulse width source = Input port")
    else:
        parts.append("Pulse width source = " + _one(_v))
    # CMPx Value/CMPx Initial Value：要填值或数据，取实例值或占位符
    _v = _get(values, "CMPx Value/CMPx Initial Value")
    if _v not in (None, ''):
        parts.append("Pulse width value 32000 = " + _one(_v))
    # Reload for compare x Register (SHDWxMODE)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reload for compare x Register (SHDWxMODE)")
    if _v in (None, ''):
        parts.append("Time at which the counter period is reset Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("Time at which the counter period is reset Counter equals to zero = " + _one(_v))
    # Use deadband for ePWM#A, Use deadband for ePWM#B：开关量，if/else 分支
    _v = _get(values, "Use deadband for ePWM#A, Use deadband for ePWM#B")
    if _v is None:
        parts.append("Enables deadband area = off")
    elif _on(_v):
        parts.append("Enables deadband area = on")
    else:
        parts.append("Enables deadband area = off")
    # Enable half-cycle clocking：开关量，if/else 分支
    _v = _get(values, "Enable half-cycle clocking")
    if _v is None:
        parts.append("Double deadband resolution = off")
    elif _on(_v):
        parts.append("Double deadband resolution = on")
    else:
        parts.append("Double deadband resolution = off")
    # Deadband Polarity：选择量，按文档取值分支
    _v = _get(values, "Deadband Polarity")
    if _v is None:
        parts.append("ePWM output state at deadband time Active high = (AH)")
    elif _same(_v, "(AH)"):
        parts.append("ePWM output state at deadband time Active high = (AH)")
    elif _same(_v, "Active low (AL)"):
        parts.append("ePWM output state at deadband time Active high = Active low (AL)")
    elif _same(_v, "Active high complementary (AHC)"):
        parts.append("ePWM output state at deadband time Active high = Active high complementary (AHC)")
    elif _same(_v, "Active low complementary (ALC)"):
        parts.append("ePWM output state at deadband time Active high = Active low complementary (ALC)")
    else:
        parts.append("ePWM output state at deadband time Active high = " + _one(_v))
    # Signal source for rising edge (RED)：选择量，按文档取值分支
    _v = _get(values, "Signal source for rising edge (RED)")
    if _v is None:
        parts.append("Raising edge source = ePWMxA")
    elif _same(_v, "ePWMxA"):
        parts.append("Raising edge source = ePWMxA")
    elif _same(_v, "ePWMxB"):
        parts.append("Raising edge source = ePWMxB")
    else:
        parts.append("Raising edge source = " + _one(_v))
    # Signal source for falling edge (FED)：选择量，按文档取值分支
    _v = _get(values, "Signal source for falling edge (FED)")
    if _v is None:
        parts.append("Falling edge source = ePWMxA")
    elif _same(_v, "ePWMxA"):
        parts.append("Falling edge source = ePWMxA")
    elif _same(_v, "ePWMxB"):
        parts.append("Falling edge source = ePWMxB")
    else:
        parts.append("Falling edge source = " + _one(_v))
    # Deadband period units：选择量，按文档取值分支
    _v = _get(values, "Deadband period units")
    if _v is None:
        parts.append("Indicates deadband period units = Clock cycles")
    elif _same(_v, "Clock cycles"):
        parts.append("Indicates deadband period units = Clock cycles")
    elif _same(_v, "Seconds"):
        parts.append("Indicates deadband period units = Seconds")
    else:
        parts.append("Indicates deadband period units = " + _one(_v))
    # Deadband period source：选择量，按文档取值分支
    _v = _get(values, "Deadband period source")
    if _v is None:
        parts.append("Source of control logic = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of control logic = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of control logic = Input port")
    else:
        parts.append("Source of control logic = " + _one(_v))
    # Deadband Rising edge (RED) period (0-16383)：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband Rising edge (RED) period (0-16383)")
    if _v not in (None, ''):
        parts.append("RED delay time value 0 = " + _one(_v))
    # Deadband Falling edge (FED) period：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband Falling edge (FED) period")
    if _v not in (None, ''):
        parts.append("FED delay time value 0 = " + _one(_v))
    # Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reload for DBRED register (SHDWDBRED), Reload for DBFED register (SHDWDBFED)")
    if _v in (None, ''):
        parts.append("Event at which shadow register is transferred to active register = Immediate without using shadow")
    else:
        parts.append("Event at which shadow register is transferred to active register = " + _one(_v))
    # Enable ADC start of conversion for module A：开关量，if/else 分支
    _v = _get(values, "Enable ADC start of conversion for module A")
    if _v is None:
        parts.append("Start of ADC conversion event = off")
    elif _on(_v):
        parts.append("Start of ADC conversion event = on")
    else:
        parts.append("Start of ADC conversion event = off")
    # Number of event for start of conversion for Module A (SOCA) to be generated：选择量，按文档取值分支
    _v = _get(values, "Number of event for start of conversion for Module A (SOCA) to be generated")
    if _v is None:
        parts.append("Event start number = First event")
    elif _same(_v, "First event"):
        parts.append("Event start number = First event")
    elif _same(_v, "Second event"):
        parts.append("Event start number = Second event")
    elif _same(_v, "Third event"):
        parts.append("Event start number = Third event")
    else:
        parts.append("Event start number = " + _one(_v))
    # Start of conversion for module A event selection：要填值或数据，取实例值或占位符
    _v = _get(values, "Start of conversion for module A event selection")
    if _v in (None, ''):
        parts.append("Indicates counter match condition that triggers ADC start of conversion event Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("Indicates counter match condition that triggers ADC start of conversion event Counter equals to zero = " + _one(_v))
    # Enable ADC start of conversion for module B：开关量，if/else 分支
    _v = _get(values, "Enable ADC start of conversion for module B")
    if _v is None:
        parts.append("Start of ADC conversion event = off")
    elif _on(_v):
        parts.append("Start of ADC conversion event = on")
    else:
        parts.append("Start of ADC conversion event = off")
    # Number of event for start of conversion for Module B (SOCB) to be generated：选择量，按文档取值分支
    _v = _get(values, "Number of event for start of conversion for Module B (SOCB) to be generated")
    if _v is None:
        parts.append("Event start number = First event")
    elif _same(_v, "First event"):
        parts.append("Event start number = First event")
    elif _same(_v, "Second event"):
        parts.append("Event start number = Second event")
    elif _same(_v, "Third event"):
        parts.append("Event start number = Third event")
    else:
        parts.append("Event start number = " + _one(_v))
    # Start of conversion for module B event selection：选择量，按文档取值分支
    _v = _get(values, "Start of conversion for module B event selection")
    if _v is None:
        parts.append("Indicates the counter match condition that triggers an ADC start of conversion event Counter equals to zero = (CTR=Zero)")
    elif _same(_v, "(CTR=Zero)"):
        parts.append("Indicates the counter match condition that triggers an ADC start of conversion event Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("Indicates the counter match condition that triggers an ADC start of conversion event Counter equals to zero = " + _one(_v))
    # Enable ePWM interrupt：选择量，按文档取值分支
    _v = _get(values, "Enable ePWM interrupt")
    if _v is None:
        parts.append("Generates ePWM interrupts = Disabled")
    elif _same(_v, "Disabled"):
        parts.append("Generates ePWM interrupts = Disabled")
    elif _same(_v, "Enabled"):
        parts.append("Generates ePWM interrupts = Enabled")
    else:
        parts.append("Generates ePWM interrupts = " + _one(_v))
    # Number of event for interrupt to be generated：选择量，按文档取值分支
    _v = _get(values, "Number of event for interrupt to be generated")
    if _v is None:
        parts.append("Specifies the number of the event that triggers the ePWM interrupt = First event")
    elif _same(_v, "First event"):
        parts.append("Specifies the number of the event that triggers the ePWM interrupt = First event")
    elif _same(_v, "Second event to fifteenth event"):
        parts.append("Specifies the number of the event that triggers the ePWM interrupt = Second event to fifteenth event")
    else:
        parts.append("Specifies the number of the event that triggers the ePWM interrupt = " + _one(_v))
    # Interrupt counter match event condition：要填值或数据，取实例值或占位符
    _v = _get(values, "Interrupt counter match event condition")
    if _v not in (None, ''):
        parts.append("Indicates the counter match condition that triggers ePWM interrupt Counter equals to zero (CTR=Zero) = " + _one(_v))
    # Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)：开关量，if/else 分支
    _v = _get(values, "Enable High Resolution Period on ePWM#A (HRPWM - period), Enable High Resolution Period on ePWM#B (HRPWM - period)")
    if _v is None:
        parts.append("Indicates the effective resolution for conventionally generated PWM = off")
    elif _on(_v):
        parts.append("Indicates the effective resolution for conventionally generated PWM = on")
    else:
        parts.append("Indicates the effective resolution for conventionally generated PWM = off")
    # Enable HRPWM Duty on ePWM#A(HRPWM - duty)：开关量，if/else 分支
    _v = _get(values, "Enable HRPWM Duty on ePWM#A(HRPWM - duty)")
    if _v is None:
        parts.append("Indicates decimal part of the compare value = off")
    elif _on(_v):
        parts.append("Indicates decimal part of the compare value = on")
    else:
        parts.append("Indicates decimal part of the compare value = off")
    # High resolution PWM (HRPWM) Load mode on ePWM#A：要填值或数据，取实例值或占位符
    _v = _get(values, "High resolution PWM (HRPWM) Load mode on ePWM#A")
    if _v in (None, ''):
        parts.append("Determines when to transfer CMPAHR shadow value to active register Counter equals to period = (CTR=PRD)")
    else:
        parts.append("Determines when to transfer CMPAHR shadow value to active register Counter equals to period = " + _one(_v))
    # High resolution PWM (HRPWM) control mode on ePWM#A：选择量，按文档取值分支
    _v = _get(values, "High resolution PWM (HRPWM) control mode on ePWM#A")
    if _v is None:
        parts.append("Indicates the control mode = Duty control mode")
    elif _same(_v, "Duty control mode"):
        parts.append("Indicates the control mode = Duty control mode")
    elif _same(_v, "Phase control mode"):
        parts.append("Indicates the control mode = Phase control mode")
    else:
        parts.append("Indicates the control mode = " + _one(_v))
    # High resolution PWM (HRPWM) edge control mode：选择量，按文档取值分支
    _v = _get(values, "High resolution PWM (HRPWM) edge control mode")
    if _v is None:
        parts.append("Indicates the edge control mode Both = Edge")
    elif _same(_v, "Edge"):
        parts.append("Indicates the edge control mode Both = Edge")
    elif _same(_v, "Rising Edge"):
        parts.append("Indicates the edge control mode Both = Rising Edge")
    elif _same(_v, "Falling Edge"):
        parts.append("Indicates the edge control mode Both = Falling Edge")
    else:
        parts.append("Indicates the edge control mode Both = " + _one(_v))
    # Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)：开关量，if/else 分支
    _v = _get(values, "Enable high resolution deadband rising edge (RED), Enable high resolution deadband falling edge (FED)")
    if _v is None:
        parts.append("Enables HRPWM capabilities on Deadband Rising Edge Delay and Falling Edge Delay = off")
    elif _on(_v):
        parts.append("Enables HRPWM capabilities on Deadband Rising Edge Delay and Falling Edge Delay = on")
    else:
        parts.append("Enables HRPWM capabilities on Deadband Rising Edge Delay and Falling Edge Delay = off")
    # Use scale factor optimizer (SFO) software：开关量，if/else 分支
    _v = _get(values, "Use scale factor optimizer (SFO) software")
    if _v is None:
        parts.append("Indicates scale factor = off")
    elif _on(_v):
        parts.append("Indicates scale factor = on")
    else:
        parts.append("Indicates scale factor = off")
    # Enable auto convert：开关量，if/else 分支
    _v = _get(values, "Enable auto convert")
    if _v is None:
        parts.append("Indicates auto convert = off")
    elif _on(_v):
        parts.append("Indicates auto convert = on")
    else:
        parts.append("Indicates auto convert = off")
    # Chopper module enable：开关量，if/else 分支
    _v = _get(values, "Chopper module enable")
    if _v is None:
        parts.append("Enables chopper module = off")
    elif _on(_v):
        parts.append("Enables chopper module = on")
    else:
        parts.append("Enables chopper module = off")
    # Chopper frequency divider：选择量，按文档取值分支
    _v = _get(values, "Chopper frequency divider")
    if _v is None:
        parts.append("Determines frequency of chopper clock = 1")
    elif _same(_v, "1"):
        parts.append("Determines frequency of chopper clock = 1")
    elif _same(_v, "2"):
        parts.append("Determines frequency of chopper clock = 2")
    else:
        parts.append("Determines frequency of chopper clock = " + _one(_v))
    # Chopper clock cycles width of first pulse：选择量，按文档取值分支
    _v = _get(values, "Chopper clock cycles width of first pulse")
    if _v is None:
        parts.append("High-energy first pulse to turn on hard and fast power switch = 1")
    elif _same(_v, "1"):
        parts.append("High-energy first pulse to turn on hard and fast power switch = 1")
    elif _same(_v, "2"):
        parts.append("High-energy first pulse to turn on hard and fast power switch = 2")
    else:
        parts.append("High-energy first pulse to turn on hard and fast power switch = " + _one(_v))
    # Chopper pulse duty cycle：选择量，按文档取值分支
    _v = _get(values, "Chopper pulse duty cycle")
    if _v is None:
        parts.append("Determines duty cycles of second and subsequent pulses = 12.5%")
    elif _same(_v, "12.5%"):
        parts.append("Determines duty cycles of second and subsequent pulses = 12.5%")
    elif _same(_v, "25%"):
        parts.append("Determines duty cycles of second and subsequent pulses = 25%")
    else:
        parts.append("Determines duty cycles of second and subsequent pulses = " + _one(_v))
    # Trip zone source：选择量，按文档取值分支
    _v = _get(values, "Trip zone source")
    if _v is None:
        parts.append("Determines source of control logic for trip zone signals = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Determines source of control logic for trip zone signals = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Determines source of control logic for trip zone signals = Input port")
    else:
        parts.append("Determines source of control logic for trip zone signals = " + _one(_v))
    # Enable one-shot Trip-zone# (TZ#)：开关量，if/else 分支
    _v = _get(values, "Enable one-shot Trip-zone# (TZ#)")
    if _v is None:
        parts.append("Enables corresponding trip zone signal in one-shot mode = off")
    elif _on(_v):
        parts.append("Enables corresponding trip zone signal in one-shot mode = on")
    else:
        parts.append("Enables corresponding trip zone signal in one-shot mode = off")
    # Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)：开关量，if/else 分支
    _v = _get(values, "Enable one-shot digital compare A event 1 (DCAEVT1), Enable one-shot digital compare B event 1 (DCBEVT1)")
    if _v is None:
        parts.append("Enables corresponding event signal as OST trip source for event 1 = off")
    elif _on(_v):
        parts.append("Enables corresponding event signal as OST trip source for event 1 = on")
    else:
        parts.append("Enables corresponding event signal as OST trip source for event 1 = off")
    # Enable cyclic Trip-zone# (TZ#)：开关量，if/else 分支
    _v = _get(values, "Enable cyclic Trip-zone# (TZ#)")
    if _v is None:
        parts.append("Enables corresponding trip zone signal in cycle-by-cycle mode = off")
    elif _on(_v):
        parts.append("Enables corresponding trip zone signal in cycle-by-cycle mode = on")
    else:
        parts.append("Enables corresponding trip zone signal in cycle-by-cycle mode = off")
    # Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)：开关量，if/else 分支
    _v = _get(values, "Enable cyclic digital compare A event 2 (DCAEVT2), Enable cyclic digital compare B event 2 (DCBEVT2)")
    if _v is None:
        parts.append("Enables corresponding event signal as cyclic trip source for event 2 = off")
    elif _on(_v):
        parts.append("Enables corresponding event signal as cyclic trip source for event 2 = on")
    else:
        parts.append("Enables corresponding event signal as cyclic trip source for event 2 = off")
    # Enable trip-zone one-shot interrupt (OST)：开关量，if/else 分支
    _v = _get(values, "Enable trip-zone one-shot interrupt (OST)")
    if _v is None:
        parts.append("Enables trip zone one-shot interrupt = off")
    elif _on(_v):
        parts.append("Enables trip zone one-shot interrupt = on")
    else:
        parts.append("Enables trip zone one-shot interrupt = off")
    # Enable trip-zone cycle-by-cycle interrupt (CBC)：开关量，if/else 分支
    _v = _get(values, "Enable trip-zone cycle-by-cycle interrupt (CBC)")
    if _v is None:
        parts.append("Enables trip-zone cycle-by-cycle interrupt = off")
    elif _on(_v):
        parts.append("Enables trip-zone cycle-by-cycle interrupt = on")
    else:
        parts.append("Enables trip-zone cycle-by-cycle interrupt = off")
    # Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)：开关量，if/else 分支
    _v = _get(values, "Digital comparator output A event 1 interrupt enable (DCAEVT1), Digital comparator output A event 2 interrupt enable (DCAEVT2), Digital comparator output B event 1 interrupt enable (DCBEVT1), Digital comparator output B event 2 interrupt enable (DCBEVT2)")
    if _v is None:
        parts.append("Enables digital comparator output = off")
    elif _on(_v):
        parts.append("Enables digital comparator output = on")
    else:
        parts.append("Enables digital comparator output = off")
    # Clear cycle-by-cycle trip latch at：要填值或数据，取实例值或占位符
    _v = _get(values, "Clear cycle-by-cycle trip latch at")
    if _v in (None, ''):
        parts.append("Select clear cycle by cycle trip latch Counter equals to zero = (CTR=Zero)")
    else:
        parts.append("Select clear cycle by cycle trip latch Counter equals to zero = " + _one(_v))
    # ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to：选择量，按文档取值分支
    _v = _get(values, "ePWM#A forced (TZ) to, ePWM#B forced (TZ) to, ePWM#A forced (DCAEVT#) to, ePWM#B forced (DCBEVT#) to")
    if _v is None:
        parts.append("Determines action to consider on ePWM output = No action")
    elif _same(_v, "No action"):
        parts.append("Determines action to consider on ePWM output = No action")
    elif _same(_v, "High"):
        parts.append("Determines action to consider on ePWM output = High")
    elif _same(_v, "Low"):
        parts.append("Determines action to consider on ePWM output = Low")
    elif _same(_v, "Hi-Z (High Impedance)"):
        parts.append("Determines action to consider on ePWM output = Hi-Z (High Impedance)")
    else:
        parts.append("Determines action to consider on ePWM output = " + _one(_v))
    # Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)：选择量，按文档取值分支
    _v = _get(values, "Source for digital compare A high signal (DCAH), Source for digital compare B high signal (DCBH)")
    if _v is None:
        parts.append("Source for digital compare high signal GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = DCBH")
    elif _same(_v, "DCBH"):
        parts.append("Source for digital compare high signal GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = DCBH")
    elif _same(_v, "GPTRIP3SEL/(TZ3) for DCAH/GPTRIP7SEL for DCBH"):
        parts.append("Source for digital compare high signal GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = GPTRIP3SEL/(TZ3) for DCAH/GPTRIP7SEL for DCBH")
    else:
        parts.append("Source for digital compare high signal GPTRIP1SEL/(TZ1) for DCAH/GPTRIP1SEL/(TZ1) for = " + _one(_v))
    # Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)：要填值或数据，取实例值或占位符
    _v = _get(values, "Source for digital compare A low signal (DCAL), Source for digital compare B low signal (DCBL)")
    if _v in (None, ''):
        parts.append("Source for digital compare low signal GPTRIP1SEL/(TZ1) for DCAL/GPTRIP1SEL/(TZ1) for = DCBL")
    else:
        parts.append("Source for digital compare low signal GPTRIP1SEL/(TZ1) for DCAL/GPTRIP1SEL/(TZ1) for = " + _one(_v))
    # Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)：要填值或数据，取实例值或占位符
    _v = _get(values, "Digital compare output A event # selection (DCAEVT#), Digital Compare output B event # selection (DCBEVT#)")
    if _v in (None, ''):
        parts.append("Qualify signals that generate DC events = Event disabled")
    else:
        parts.append("Qualify signals that generate DC events = " + _one(_v))
    # DCAEVT# source select, DCBEVT# source select：要填值或数据，取实例值或占位符
    _v = _get(values, "DCAEVT# source select, DCBEVT# source select")
    if _v in (None, ''):
        parts.append("Digital compare event source = Event disabled")
    else:
        parts.append("Digital compare event source = " + _one(_v))
    # Pulse select：选择量，按文档取值分支
    _v = _get(values, "Pulse select")
    if _v is None:
        parts.append("Indicates blanking window which filters out event occurrences Counter equals to zero = (CTR=Zero)")
    elif _same(_v, "(CTR=Zero)"):
        parts.append("Indicates blanking window which filters out event occurrences Counter equals to zero = (CTR=Zero)")
    elif _same(_v, "Counter equals to period (CTR=PRD)"):
        parts.append("Indicates blanking window which filters out event occurrences Counter equals to zero = Counter equals to period (CTR=PRD)")
    else:
        parts.append("Indicates blanking window which filters out event occurrences Counter equals to zero = " + _one(_v))
    # Blanking window inverted：开关量，if/else 分支
    _v = _get(values, "Blanking window inverted")
    if _v is None:
        parts.append("Indicates the inverted blanking window = off")
    elif _on(_v):
        parts.append("Indicates the inverted blanking window = on")
    else:
        parts.append("Indicates the inverted blanking window = off")
    # Blanking window offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Blanking window offset")
    if _v not in (None, ''):
        parts.append("Indicates offset blanking window 0 = " + _one(_v))
    # Blanking window width：要填值或数据，取实例值或占位符
    _v = _get(values, "Blanking window width")
    if _v not in (None, ''):
        parts.append("Indicates duration of blanking window 0 = " + _one(_v))
    # Filter output DCEVTFILT：选择量，按文档取值分支
    _v = _get(values, "Filter output DCEVTFILT")
    if _v is None:
        parts.append("Indicates source select for filter Filtered version of DCAEVT1 = (DCAEVT1FILT)")
    elif _same(_v, "(DCAEVT1FILT)"):
        parts.append("Indicates source select for filter Filtered version of DCAEVT1 = (DCAEVT1FILT)")
    elif _same(_v, "Filtered version of DCAEVT2 (DCAEVT2FILT)"):
        parts.append("Indicates source select for filter Filtered version of DCAEVT1 = Filtered version of DCAEVT2 (DCAEVT2FILT)")
    elif _same(_v, "Filtered version of DCBEVT1 (DCBEVT1FILT)"):
        parts.append("Indicates source select for filter Filtered version of DCAEVT1 = Filtered version of DCBEVT1 (DCBEVT1FILT)")
    elif _same(_v, "Filtered version of DCBEVT2 (DCBEVT2FILT)"):
        parts.append("Indicates source select for filter Filtered version of DCAEVT1 = Filtered version of DCBEVT2 (DCBEVT2FILT)")
    else:
        parts.append("Indicates source select for filter Filtered version of DCAEVT1 = " + _one(_v))
    # Enable counter capture：开关量，if/else 分支
    _v = _get(values, "Enable counter capture")
    if _v is None:
        parts.append("Indicates counter capture = off")
    elif _on(_v):
        parts.append("Indicates counter capture = on")
    else:
        parts.append("Indicates counter capture = off")

