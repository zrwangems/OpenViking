# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2803x/eQEP.md
"""块描述：C28x eQEP（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x eQEP"
TITLE = "eQEP"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2803x/eQEP.md",
    "C2000 Microcontroller Blockset/C2805x/eQEP.md",
    "C2000 Microcontroller Blockset/C2806x/eQEP.md",
    "C2000 Microcontroller Blockset/C280x/eQEP.md",
    "C2000 Microcontroller Blockset/C2833x/eQEP.md",
    "C2000 Microcontroller Blockset/C2834x/eQEP.md",
    "C2000 Microcontroller Blockset/F280013x/eQEP.md",
    "C2000 Microcontroller Blockset/F280015x/eQEP.md",
    "C2000 Microcontroller Blockset/F28002x/eQEP.md",
    "C2000 Microcontroller Blockset/F28003x/eQEP.md",
    "C2000 Microcontroller Blockset/F28004x/eQEP.md",
    "C2000 Microcontroller Blockset/F2807x/eQEP.md",
    "C2000 Microcontroller Blockset/F2837xD/eQEP.md",
    "C2000 Microcontroller Blockset/F2837xS/eQEP.md",
    "C2000 Microcontroller Blockset/F28p55x/eQEP.md",
    "C2000 Microcontroller Blockset/F28p65x/eQEP.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/eQEP.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/eQEP.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/eQEP.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Quadrature encoder pulse block used to derive position, direction, and speed"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The enhanced quadrature encoder pulse (eQEP) block is used along with a linear or rotary incremental encoder to get position, direction, and speed information from a rotating machine."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("swi", "input", "Dynamically update initialization value for position counter scalar"),
    ("cmp", "input", "Value for comparing position scalar"),
    ("iel", "input", "Software index marker scalar"),
    ("qposcnt", "output", "Position counter signal scalar"),
    ("pcef", "output", "Position counter error flag on error scalar"),
    ("qdf", "output", "Direction flag of quadrature module scalar"),
    ("qctmr", "output", "Capture timer signal scalar"),
    ("qcprd", "output", "Capture period signal scalar"),
    ("coef", "output", "eQEP overflow error flag scalar"),
    ("cdef", "output", "Direction change error flag scalar"),
    ("qctmrlat", "output", "Capture timer latched value scalar"),
    ("qcprdlat", "output", "Capture timer period latched value scalar"),
    ("qposlat", "output", "Position counter latched value scalar"),
    ("qposilat", "output", "Latches position counter on index event scalar"),
    ("qposslat", "output", "Latches position counter on strobe event scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "Module", "eQEP module to obtain position, direction, and speed", "choice", "eQEP1"),
    ("Position counter mode", "Position counter mode", "Mode that matches how input to eQEP peripheral is encoded", "choice", "Quadrature-count"),
    ("Positive rotation", "Positive rotation", "Direction of rotation", "choice", "Clockwise"),
    ("External clock rate", "External clock rate", "Measurement resolution 2x", "choice", "resolution: Count the rising/falling edge"),
    ("Quadrature direction flag output port", "Quadrature direction flag output port", "Creates port for direction flag", "toggle", "off"),
    ("Invert input QEPxX polarity", "Invert input QEPxX polarity", "Inverts polarity of eQEP input", "toggle", "off"),
    ("Index pulse gating option", "Index pulse gating option", "Enables gating of index pulse with strobe input", "toggle", "off"),
    ("Sample time", "Sample time", "Frequency at which block reads position counter", "value", "0.0001"),
    ("Output position counter", "Output position counter", "Outputs position counter signal", "toggle", "on"),
    ("Maximum position counter value (0~4294967295)", "Maximum position counter value (0~4294967295)", "Specifies maximum position counter value", "value", "4294967295"),
    ("Enable set to init value on index event", "Enable set to init value on index event", "Enables option to set initialization value for position counter", "toggle", "off"),
    ("Set to init value on index event", "Set to init value on index event", "Initialization value for position counter", "choice", "Rising edge"),
    ("Enable set to init value on strobe event", "Enable set to init value on strobe event", "Enables option to set initialization value for position counter", "toggle", "off"),
    ("Set to init value on strobe event", "Set to init value on strobe event", "Sets initialization value for position counter", "choice", "Rising edge"),
    ("Enable software initialization", "Enable software initialization", "Enables option to set initialization value for position counter", "toggle", "off"),
    ("Software initialization source", "Software initialization source", "Specifies initialization source of position counter", "choice", "Input port"),
    ("Initialization value (0~4294967295)", "Initialization value (0~4294967295)", "Initialization value for position counter", "value", "2147483648"),
    ("Position counter reset mode", "Position counter reset mode", "Resets position counter", "choice", "Reset on an index event"),
    ("Output position counter error flag", "Output position counter error flag", "Outputs position counter error flag on error", "toggle", "off"),
    ("Output latch position counter on index event", "Output latch position counter on index event", "Latches position counter on index event", "toggle", "off"),
    ("Index event latch of position counter", "Index event latch of position counter", "Configures position counter to latch on an event", "choice", "Rising edge"),
    ("Output latch position counter on strobe event", "Output latch position counter on strobe event", "Latches position counter on strobe event", "toggle", "off"),
    ("Strobe event of latched position counter", "Strobe event of latched position counter", "Configures position counter to latch on strobe", "choice", "Rising edge"),
    ("Enable QEP capture", "Enable QEP capture", "Enables edge capture unit", "toggle", "off"),
    ("Output capture timer", "Output capture timer", "Outputs capture timer", "toggle", "off"),
    ("Output capture period timer", "Output capture period timer", "Outputs capture period", "toggle", "off"),
    ("eQEP capture timer prescaler", "eQEP capture timer prescaler", "Prescales capture timer clock frequency", "value", "128"),
    ("Unit position event prescaler", "Unit position event prescaler", "Prescales quadrature clock", "value", "128"),
    ("Enable and output overflow error flag", "Enable and output overflow error flag", "Outputs overflow error flag when capture timer overflows", "toggle", "off"),
    ("Enable and output direction change error flag", "Enable and output direction change error flag", "Outputs direction change error flag", "toggle", "off"),
    ("Capture timer and position", "Capture timer and position", "QEP capture latch mode", "choice", "On position counter read"),
    ("Unit timer period (0~4294967295)", "Unit timer period (0~4294967295)", "Sets unit timer period", "choice", "100000000"),
    ("Output capture timer latched value", "Output capture timer latched value", "Outputs capture timer latched value", "toggle", "off"),
    ("Output capture timer period latched value", "Output capture timer period latched value", "Outputs capture timer period latched value", "toggle", "off"),
    ("Output position counter latched value", "Output position counter latched value", "Outputs position counter latched value", "toggle", "off"),
    ("Enable position-compare sync signal output", "Enable position-compare sync signal output", "Enables position compare sync signal output", "toggle", "off"),
    ("Sync output pin selection", "Sync output pin selection", "GPIO pin used for sync signal", "choice", "Index pin is used for sync output"),
    ("Compare value source", "Compare value source", "Source of value for position comparison", "choice", "Specify via dialog"),
    ("Position compare shadow load mode", "Position compare shadow load mode", "Shadow mode for generating position compare sync signal Load on", "choice", "QPOSCNT=0"),
    ("Position compare value (0~4294967295)", "Position compare value (0~4294967295)", "Value for comparing postiton", "choice", "4294967295"),
    ("Sync output pulse width (1~4096)", "Sync output pulse width (1~4096)", "Pulse width of position compare sync output signal", "choice", "1"),
    ("Polarity of sync output", "Polarity of sync output", "Polarity of sync output", "choice", "Active high"),
    ("Watchdog timer enable", "Watchdog timer enable", "Enables watchdog time-out flag", "toggle", "off"),
    ("Watchdog timer", "Watchdog timer", "Time-out value for watchdog timer", "choice", "65535"),
    ("Position counter error interrupt enable", "Position counter error interrupt enable", "Enables position counter error interrupts", "toggle", "off"),
    ("Quadrature phase error interrupt enable", "Quadrature phase error interrupt enable", "Enables quadrature phase error interrupts", "toggle", "off"),
    ("Quadrature direction change interrupt enable", "Quadrature direction change interrupt enable", "Enables quadrature direction change interrupt", "toggle", "off"),
    ("Watchdog timeout interrupt enable", "Watchdog timeout interrupt enable", "Enables watchdog timeout interrupts", "toggle", "off"),
    ("Position counter underflow interrupt enable", "Position counter underflow interrupt enable", "Enables position counter underflow interrupts", "toggle", "off"),
    ("Position counter overflow interrupt enable", "Position counter overflow interrupt enable", "Enables position counter overflow interrupts", "toggle", "off"),
    ("Position-compare ready interrupt enable", "Position-compare ready interrupt enable", "Enables position compare ready interrupts", "toggle", "off"),
    ("Position-compare match interrupt enable", "Position-compare match interrupt enable", "Enables position compare match interrupts", "toggle", "off"),
    ("Strobe event latch interrupt enable", "Strobe event latch interrupt enable", "Enables strobe event latch interrupts", "toggle", "off"),
    ("Index event latch interrupt enable", "Index event latch interrupt enable", "Enables index event latch interrupts", "toggle", "off"),
    ("Unit timeout interrupt enable", "Unit timeout interrupt enable", "Enables unit timeout interrupts", "toggle", "off"),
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
    # Module：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("eQEP module to obtain position, direction, and speed = eQEP1")
    elif _same(_v, "eQEP1"):
        parts.append("eQEP module to obtain position, direction, and speed = eQEP1")
    elif _same(_v, "eQEP2"):
        parts.append("eQEP module to obtain position, direction, and speed = eQEP2")
    elif _same(_v, "eQEP3"):
        parts.append("eQEP module to obtain position, direction, and speed = eQEP3")
    else:
        parts.append("eQEP module to obtain position, direction, and speed = " + _one(_v))
    # Position counter mode：选择量，按文档取值分支
    _v = _get(values, "Position counter mode")
    if _v is None:
        parts.append("Mode that matches how input to eQEP peripheral is encoded = Quadrature-count")
    elif _same(_v, "Quadrature-count"):
        parts.append("Mode that matches how input to eQEP peripheral is encoded = Quadrature-count")
    elif _same(_v, "Direction-count"):
        parts.append("Mode that matches how input to eQEP peripheral is encoded = Direction-count")
    elif _same(_v, "Up-count"):
        parts.append("Mode that matches how input to eQEP peripheral is encoded = Up-count")
    elif _same(_v, "Down-count"):
        parts.append("Mode that matches how input to eQEP peripheral is encoded = Down-count")
    else:
        parts.append("Mode that matches how input to eQEP peripheral is encoded = " + _one(_v))
    # Positive rotation：选择量，按文档取值分支
    _v = _get(values, "Positive rotation")
    if _v is None:
        parts.append("Direction of rotation = Clockwise")
    elif _same(_v, "Clockwise"):
        parts.append("Direction of rotation = Clockwise")
    elif _same(_v, "Counterclockwise"):
        parts.append("Direction of rotation = Counterclockwise")
    else:
        parts.append("Direction of rotation = " + _one(_v))
    # External clock rate：选择量，按文档取值分支
    _v = _get(values, "External clock rate")
    if _v is None:
        parts.append("Measurement resolution 2x = resolution: Count the rising/falling edge")
    elif _same(_v, "resolution: Count the rising/falling edge"):
        parts.append("Measurement resolution 2x = resolution: Count the rising/falling edge")
    elif _same(_v, "1x resolution: Count the rising edge only"):
        parts.append("Measurement resolution 2x = 1x resolution: Count the rising edge only")
    else:
        parts.append("Measurement resolution 2x = " + _one(_v))
    # Quadrature direction flag output port：开关量，if/else 分支
    _v = _get(values, "Quadrature direction flag output port")
    if _v is None:
        parts.append("Creates port for direction flag = off")
    elif _on(_v):
        parts.append("Creates port for direction flag = on")
    else:
        parts.append("Creates port for direction flag = off")
    # Invert input QEPxX polarity：开关量，if/else 分支
    _v = _get(values, "Invert input QEPxX polarity")
    if _v is None:
        parts.append("Inverts polarity of eQEP input = off")
    elif _on(_v):
        parts.append("Inverts polarity of eQEP input = on")
    else:
        parts.append("Inverts polarity of eQEP input = off")
    # Index pulse gating option：开关量，if/else 分支
    _v = _get(values, "Index pulse gating option")
    if _v is None:
        parts.append("Enables gating of index pulse with strobe input = off")
    elif _on(_v):
        parts.append("Enables gating of index pulse with strobe input = on")
    else:
        parts.append("Enables gating of index pulse with strobe input = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Frequency at which block reads position counter = 0.0001")
    else:
        parts.append("Frequency at which block reads position counter = " + _one(_v))
    # Output position counter：开关量，if/else 分支
    _v = _get(values, "Output position counter")
    if _v is None:
        parts.append("Outputs position counter signal = on")
    elif _on(_v):
        parts.append("Outputs position counter signal = on")
    else:
        parts.append("Outputs position counter signal = off")
    # Maximum position counter value (0~4294967295)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum position counter value (0~4294967295)")
    if _v in (None, ''):
        parts.append("Specifies maximum position counter value = 4294967295")
    else:
        parts.append("Specifies maximum position counter value = " + _one(_v))
    # Enable set to init value on index event：开关量，if/else 分支
    _v = _get(values, "Enable set to init value on index event")
    if _v is None:
        parts.append("Enables option to set initialization value for position counter = off")
    elif _on(_v):
        parts.append("Enables option to set initialization value for position counter = on")
    else:
        parts.append("Enables option to set initialization value for position counter = off")
    # Set to init value on index event：选择量，按文档取值分支
    _v = _get(values, "Set to init value on index event")
    if _v is None:
        parts.append("Initialization value for position counter = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Initialization value for position counter = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Initialization value for position counter = Falling edge")
    else:
        parts.append("Initialization value for position counter = " + _one(_v))
    # Enable set to init value on strobe event：开关量，if/else 分支
    _v = _get(values, "Enable set to init value on strobe event")
    if _v is None:
        parts.append("Enables option to set initialization value for position counter = off")
    elif _on(_v):
        parts.append("Enables option to set initialization value for position counter = on")
    else:
        parts.append("Enables option to set initialization value for position counter = off")
    # Set to init value on strobe event：选择量，按文档取值分支
    _v = _get(values, "Set to init value on strobe event")
    if _v is None:
        parts.append("Sets initialization value for position counter = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Sets initialization value for position counter = Rising edge")
    elif _same(_v, "Depending on direction"):
        parts.append("Sets initialization value for position counter = Depending on direction")
    else:
        parts.append("Sets initialization value for position counter = " + _one(_v))
    # Enable software initialization：开关量，if/else 分支
    _v = _get(values, "Enable software initialization")
    if _v is None:
        parts.append("Enables option to set initialization value for position counter = off")
    elif _on(_v):
        parts.append("Enables option to set initialization value for position counter = on")
    else:
        parts.append("Enables option to set initialization value for position counter = off")
    # Software initialization source：选择量，按文档取值分支
    _v = _get(values, "Software initialization source")
    if _v is None:
        parts.append("Specifies initialization source of position counter = Input port")
    elif _same(_v, "Input port"):
        parts.append("Specifies initialization source of position counter = Input port")
    elif _same(_v, "Set to init value at start up"):
        parts.append("Specifies initialization source of position counter = Set to init value at start up")
    else:
        parts.append("Specifies initialization source of position counter = " + _one(_v))
    # Initialization value (0~4294967295)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization value (0~4294967295)")
    if _v in (None, ''):
        parts.append("Initialization value for position counter = 2147483648")
    else:
        parts.append("Initialization value for position counter = " + _one(_v))
    # Position counter reset mode：选择量，按文档取值分支
    _v = _get(values, "Position counter reset mode")
    if _v is None:
        parts.append("Resets position counter = Reset on an index event")
    elif _same(_v, "Reset on an index event"):
        parts.append("Resets position counter = Reset on an index event")
    elif _same(_v, "Reset on the maximum position"):
        parts.append("Resets position counter = Reset on the maximum position")
    elif _same(_v, "Reset on the first index event"):
        parts.append("Resets position counter = Reset on the first index event")
    elif _same(_v, "Reset on a time unit event"):
        parts.append("Resets position counter = Reset on a time unit event")
    else:
        parts.append("Resets position counter = " + _one(_v))
    # Output position counter error flag：开关量，if/else 分支
    _v = _get(values, "Output position counter error flag")
    if _v is None:
        parts.append("Outputs position counter error flag on error = off")
    elif _on(_v):
        parts.append("Outputs position counter error flag on error = on")
    else:
        parts.append("Outputs position counter error flag on error = off")
    # Output latch position counter on index event：开关量，if/else 分支
    _v = _get(values, "Output latch position counter on index event")
    if _v is None:
        parts.append("Latches position counter on index event = off")
    elif _on(_v):
        parts.append("Latches position counter on index event = on")
    else:
        parts.append("Latches position counter on index event = off")
    # Index event latch of position counter：选择量，按文档取值分支
    _v = _get(values, "Index event latch of position counter")
    if _v is None:
        parts.append("Configures position counter to latch on an event = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Configures position counter to latch on an event = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Configures position counter to latch on an event = Falling edge")
    elif _same(_v, "Software index marker via input port"):
        parts.append("Configures position counter to latch on an event = Software index marker via input port")
    else:
        parts.append("Configures position counter to latch on an event = " + _one(_v))
    # Output latch position counter on strobe event：开关量，if/else 分支
    _v = _get(values, "Output latch position counter on strobe event")
    if _v is None:
        parts.append("Latches position counter on strobe event = off")
    elif _on(_v):
        parts.append("Latches position counter on strobe event = on")
    else:
        parts.append("Latches position counter on strobe event = off")
    # Strobe event of latched position counter：选择量，按文档取值分支
    _v = _get(values, "Strobe event of latched position counter")
    if _v is None:
        parts.append("Configures position counter to latch on strobe = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("Configures position counter to latch on strobe = Rising edge")
    elif _same(_v, "Depending on direction"):
        parts.append("Configures position counter to latch on strobe = Depending on direction")
    else:
        parts.append("Configures position counter to latch on strobe = " + _one(_v))
    # Enable QEP capture：开关量，if/else 分支
    _v = _get(values, "Enable QEP capture")
    if _v is None:
        parts.append("Enables edge capture unit = off")
    elif _on(_v):
        parts.append("Enables edge capture unit = on")
    else:
        parts.append("Enables edge capture unit = off")
    # Output capture timer：开关量，if/else 分支
    _v = _get(values, "Output capture timer")
    if _v is None:
        parts.append("Outputs capture timer = off")
    elif _on(_v):
        parts.append("Outputs capture timer = on")
    else:
        parts.append("Outputs capture timer = off")
    # Output capture period timer：开关量，if/else 分支
    _v = _get(values, "Output capture period timer")
    if _v is None:
        parts.append("Outputs capture period = off")
    elif _on(_v):
        parts.append("Outputs capture period = on")
    else:
        parts.append("Outputs capture period = off")
    # eQEP capture timer prescaler：要填值或数据，取实例值或占位符
    _v = _get(values, "eQEP capture timer prescaler")
    if _v in (None, ''):
        parts.append("Prescales capture timer clock frequency = 128")
    else:
        parts.append("Prescales capture timer clock frequency = " + _one(_v))
    # Unit position event prescaler：要填值或数据，取实例值或占位符
    _v = _get(values, "Unit position event prescaler")
    if _v in (None, ''):
        parts.append("Prescales quadrature clock = 128")
    else:
        parts.append("Prescales quadrature clock = " + _one(_v))
    # Enable and output overflow error flag：开关量，if/else 分支
    _v = _get(values, "Enable and output overflow error flag")
    if _v is None:
        parts.append("Outputs overflow error flag when capture timer overflows = off")
    elif _on(_v):
        parts.append("Outputs overflow error flag when capture timer overflows = on")
    else:
        parts.append("Outputs overflow error flag when capture timer overflows = off")
    # Enable and output direction change error flag：开关量，if/else 分支
    _v = _get(values, "Enable and output direction change error flag")
    if _v is None:
        parts.append("Outputs direction change error flag = off")
    elif _on(_v):
        parts.append("Outputs direction change error flag = on")
    else:
        parts.append("Outputs direction change error flag = off")
    # Capture timer and position：选择量，按文档取值分支
    _v = _get(values, "Capture timer and position")
    if _v is None:
        parts.append("QEP capture latch mode = On position counter read")
    elif _same(_v, "On position counter read"):
        parts.append("QEP capture latch mode = On position counter read")
    elif _same(_v, "On unit time-out event"):
        parts.append("QEP capture latch mode = On unit time-out event")
    else:
        parts.append("QEP capture latch mode = " + _one(_v))
    # Unit timer period (0~4294967295)：选择量，按文档取值分支
    _v = _get(values, "Unit timer period (0~4294967295)")
    if _v is None:
        parts.append("Sets unit timer period = 100000000")
    elif _same(_v, "100000000"):
        parts.append("Sets unit timer period = 100000000")
    elif _same(_v, "value in the range [0, 4,294,967,295]"):
        parts.append("Sets unit timer period = value in the range [0, 4,294,967,295]")
    else:
        parts.append("Sets unit timer period = " + _one(_v))
    # Output capture timer latched value：开关量，if/else 分支
    _v = _get(values, "Output capture timer latched value")
    if _v is None:
        parts.append("Outputs capture timer latched value = off")
    elif _on(_v):
        parts.append("Outputs capture timer latched value = on")
    else:
        parts.append("Outputs capture timer latched value = off")
    # Output capture timer period latched value：开关量，if/else 分支
    _v = _get(values, "Output capture timer period latched value")
    if _v is None:
        parts.append("Outputs capture timer period latched value = off")
    elif _on(_v):
        parts.append("Outputs capture timer period latched value = on")
    else:
        parts.append("Outputs capture timer period latched value = off")
    # Output position counter latched value：开关量，if/else 分支
    _v = _get(values, "Output position counter latched value")
    if _v is None:
        parts.append("Outputs position counter latched value = off")
    elif _on(_v):
        parts.append("Outputs position counter latched value = on")
    else:
        parts.append("Outputs position counter latched value = off")
    # Enable position-compare sync signal output：开关量，if/else 分支
    _v = _get(values, "Enable position-compare sync signal output")
    if _v is None:
        parts.append("Enables position compare sync signal output = off")
    elif _on(_v):
        parts.append("Enables position compare sync signal output = on")
    else:
        parts.append("Enables position compare sync signal output = off")
    # Sync output pin selection：选择量，按文档取值分支
    _v = _get(values, "Sync output pin selection")
    if _v is None:
        parts.append("GPIO pin used for sync signal = Index pin is used for sync output")
    elif _same(_v, "Index pin is used for sync output"):
        parts.append("GPIO pin used for sync signal = Index pin is used for sync output")
    elif _same(_v, "Strobe pin is used for sync output"):
        parts.append("GPIO pin used for sync signal = Strobe pin is used for sync output")
    else:
        parts.append("GPIO pin used for sync signal = " + _one(_v))
    # Compare value source：选择量，按文档取值分支
    _v = _get(values, "Compare value source")
    if _v is None:
        parts.append("Source of value for position comparison = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of value for position comparison = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of value for position comparison = Input port")
    else:
        parts.append("Source of value for position comparison = " + _one(_v))
    # Position compare shadow load mode：选择量，按文档取值分支
    _v = _get(values, "Position compare shadow load mode")
    if _v is None:
        parts.append("Shadow mode for generating position compare sync signal Load on = QPOSCNT=0")
    elif _same(_v, "QPOSCNT=0"):
        parts.append("Shadow mode for generating position compare sync signal Load on = QPOSCNT=0")
    elif _same(_v, "Shadow disabled(load immediate)"):
        parts.append("Shadow mode for generating position compare sync signal Load on = Shadow disabled(load immediate)")
    elif _same(_v, "Load on QPOSCNT=QPOSCMP"):
        parts.append("Shadow mode for generating position compare sync signal Load on = Load on QPOSCNT=QPOSCMP")
    else:
        parts.append("Shadow mode for generating position compare sync signal Load on = " + _one(_v))
    # Position compare value (0~4294967295)：选择量，按文档取值分支
    _v = _get(values, "Position compare value (0~4294967295)")
    if _v is None:
        parts.append("Value for comparing postiton = 4294967295")
    elif _same(_v, "4294967295"):
        parts.append("Value for comparing postiton = 4294967295")
    elif _same(_v, "value in the range [0, 4,294,967,295]"):
        parts.append("Value for comparing postiton = value in the range [0, 4,294,967,295]")
    else:
        parts.append("Value for comparing postiton = " + _one(_v))
    # Sync output pulse width (1~4096)：选择量，按文档取值分支
    _v = _get(values, "Sync output pulse width (1~4096)")
    if _v is None:
        parts.append("Pulse width of position compare sync output signal = 1")
    elif _same(_v, "1"):
        parts.append("Pulse width of position compare sync output signal = 1")
    elif _same(_v, "value in the range [0, 4,096]"):
        parts.append("Pulse width of position compare sync output signal = value in the range [0, 4,096]")
    else:
        parts.append("Pulse width of position compare sync output signal = " + _one(_v))
    # Polarity of sync output：选择量，按文档取值分支
    _v = _get(values, "Polarity of sync output")
    if _v is None:
        parts.append("Polarity of sync output = Active high")
    elif _same(_v, "Active high"):
        parts.append("Polarity of sync output = Active high")
    elif _same(_v, "Active low"):
        parts.append("Polarity of sync output = Active low")
    else:
        parts.append("Polarity of sync output = " + _one(_v))
    # Watchdog timer enable：开关量，if/else 分支
    _v = _get(values, "Watchdog timer enable")
    if _v is None:
        parts.append("Enables watchdog time-out flag = off")
    elif _on(_v):
        parts.append("Enables watchdog time-out flag = on")
    else:
        parts.append("Enables watchdog time-out flag = off")
    # Watchdog timer：选择量，按文档取值分支
    _v = _get(values, "Watchdog timer")
    if _v is None:
        parts.append("Time-out value for watchdog timer = 65535")
    elif _same(_v, "65535"):
        parts.append("Time-out value for watchdog timer = 65535")
    elif _same(_v, "value in the range [0, 65,535]"):
        parts.append("Time-out value for watchdog timer = value in the range [0, 65,535]")
    else:
        parts.append("Time-out value for watchdog timer = " + _one(_v))
    # Position counter error interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position counter error interrupt enable")
    if _v is None:
        parts.append("Enables position counter error interrupts = off")
    elif _on(_v):
        parts.append("Enables position counter error interrupts = on")
    else:
        parts.append("Enables position counter error interrupts = off")
    # Quadrature phase error interrupt enable：开关量，if/else 分支
    _v = _get(values, "Quadrature phase error interrupt enable")
    if _v is None:
        parts.append("Enables quadrature phase error interrupts = off")
    elif _on(_v):
        parts.append("Enables quadrature phase error interrupts = on")
    else:
        parts.append("Enables quadrature phase error interrupts = off")
    # Quadrature direction change interrupt enable：开关量，if/else 分支
    _v = _get(values, "Quadrature direction change interrupt enable")
    if _v is None:
        parts.append("Enables quadrature direction change interrupt = off")
    elif _on(_v):
        parts.append("Enables quadrature direction change interrupt = on")
    else:
        parts.append("Enables quadrature direction change interrupt = off")
    # Watchdog timeout interrupt enable：开关量，if/else 分支
    _v = _get(values, "Watchdog timeout interrupt enable")
    if _v is None:
        parts.append("Enables watchdog timeout interrupts = off")
    elif _on(_v):
        parts.append("Enables watchdog timeout interrupts = on")
    else:
        parts.append("Enables watchdog timeout interrupts = off")
    # Position counter underflow interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position counter underflow interrupt enable")
    if _v is None:
        parts.append("Enables position counter underflow interrupts = off")
    elif _on(_v):
        parts.append("Enables position counter underflow interrupts = on")
    else:
        parts.append("Enables position counter underflow interrupts = off")
    # Position counter overflow interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position counter overflow interrupt enable")
    if _v is None:
        parts.append("Enables position counter overflow interrupts = off")
    elif _on(_v):
        parts.append("Enables position counter overflow interrupts = on")
    else:
        parts.append("Enables position counter overflow interrupts = off")
    # Position-compare ready interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position-compare ready interrupt enable")
    if _v is None:
        parts.append("Enables position compare ready interrupts = off")
    elif _on(_v):
        parts.append("Enables position compare ready interrupts = on")
    else:
        parts.append("Enables position compare ready interrupts = off")
    # Position-compare match interrupt enable：开关量，if/else 分支
    _v = _get(values, "Position-compare match interrupt enable")
    if _v is None:
        parts.append("Enables position compare match interrupts = off")
    elif _on(_v):
        parts.append("Enables position compare match interrupts = on")
    else:
        parts.append("Enables position compare match interrupts = off")
    # Strobe event latch interrupt enable：开关量，if/else 分支
    _v = _get(values, "Strobe event latch interrupt enable")
    if _v is None:
        parts.append("Enables strobe event latch interrupts = off")
    elif _on(_v):
        parts.append("Enables strobe event latch interrupts = on")
    else:
        parts.append("Enables strobe event latch interrupts = off")
    # Index event latch interrupt enable：开关量，if/else 分支
    _v = _get(values, "Index event latch interrupt enable")
    if _v is None:
        parts.append("Enables index event latch interrupts = off")
    elif _on(_v):
        parts.append("Enables index event latch interrupts = on")
    else:
        parts.append("Enables index event latch interrupts = off")
    # Unit timeout interrupt enable：开关量，if/else 分支
    _v = _get(values, "Unit timeout interrupt enable")
    if _v is None:
        parts.append("Enables unit timeout interrupts = off")
    elif _on(_v):
        parts.append("Enables unit timeout interrupts = on")
    else:
        parts.append("Enables unit timeout interrupts = off")

