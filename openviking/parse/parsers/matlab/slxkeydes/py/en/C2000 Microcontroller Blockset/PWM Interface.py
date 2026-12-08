# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Test Bench Blocks/PWM_Interface.md
"""块描述：PWM Interface（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PWM Interface"
TITLE = "PWM Interface"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Test Bench Blocks/PWM_Interface.md",
    "SoC Blockset/Peripherals/PWM_Interface.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Simulate pulse width modulation (PWM) output from hardware"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PWM Interface block simulates the PWM output of a hardware board. This blocks gets duty cycle data messages from a connected PWM Write block that can either generate a switching pulse-width-modulated waveform or pass the duty cycle valu…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("msg", "input", "SoC message data numeric vector"),
    ("PWM", "output", "Pulse-width-modulated signal scalar"),
    ("~PWM", "output", "Complimentary pulse-width-modulated signal scalar"),
    ("dCycle", "output", "Analog approximation of pulse-width-modulated signal scalar"),
    ("event", "output", "Event emitted on each PWM cycle scalar"),
    ("event n", "output", "Replicate event emitted on each PWM cycle scalar"),
    ("interrupt", "output", "Interrupt event emitted on each PWM cycle scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("PWM waveform period (s)", "PWM waveform period (s)", "Period of", "value", "PWM waveform 50e-6"),
    ("Output mode", "Output mode", "Output mode", "choice", "Switching"),
    ("Counter mode", "Counter mode", "Counter waveform", "choice", "Up-Down"),
    ("Sampling mode", "Sampling mode", "Sampling mode End of", "choice", "PWM period"),
    ("Dead time (s)", "Dead time (s)", "Dead band switching delay", "value", "1e-6"),
    ("At position of period", "At position of period", "Signal change at position in period", "choice", "High"),
    ("At compare n", "At compare n", "Signal change at comparator n trigger", "choice", "High"),
    ("At compare n direction count", "At compare n direction count", "Signal change at comparator n trigger", "choice", "High"),
    ("Phase offset in degree (0-360)", "Phase offset in degree (0-360)", "PWM waveform offset scalar from 0 to 360", "value", None),
    ("Type", "Type", "Type of events to generate", "choice", "ADC start"),
    ("ADC start condition", "ADC start condition", "Trigger mode relative to PWM waveform End of", "value", "PWM period"),
    ("Generate on", "Generate on", "Generate event on multiple of", "choice", "PWM update 1st event"),
    ("Number of replicas", "Number of replicas", "Generate replica event ports", "value", "1"),
    ("PWM interrupt condition", "PWM interrupt condition", "Trigger mode relative to PWM waveform End of", "value", "PWM period"),
    ("Interrupt latency (s)", "Interrupt latency (s)", "Interrupt generation latency", "value", "0"),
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
    # PWM waveform period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PWM waveform period (s)")
    if _v in (None, ''):
        parts.append("Period of = PWM waveform 50e-6")
    else:
        parts.append("Period of = " + _one(_v))
    # Output mode：选择量，按文档取值分支
    _v = _get(values, "Output mode")
    if _v is None:
        parts.append("Output mode = Switching")
    elif _same(_v, "Switching"):
        parts.append("Output mode = Switching")
    elif _same(_v, "Average"):
        parts.append("Output mode = Average")
    else:
        parts.append("Output mode = " + _one(_v))
    # Counter mode：选择量，按文档取值分支
    _v = _get(values, "Counter mode")
    if _v is None:
        parts.append("Counter waveform = Up-Down")
    elif _same(_v, "Up-Down"):
        parts.append("Counter waveform = Up-Down")
    elif _same(_v, "Up"):
        parts.append("Counter waveform = Up")
    elif _same(_v, "Down"):
        parts.append("Counter waveform = Down")
    else:
        parts.append("Counter waveform = " + _one(_v))
    # Sampling mode：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("Sampling mode End of = PWM period")
    elif _same(_v, "PWM period"):
        parts.append("Sampling mode End of = PWM period")
    elif _same(_v, "Mid or End of PWM period"):
        parts.append("Sampling mode End of = Mid or End of PWM period")
    elif _same(_v, "Immediate (at compare matches)"):
        parts.append("Sampling mode End of = Immediate (at compare matches)")
    else:
        parts.append("Sampling mode End of = " + _one(_v))
    # Dead time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dead time (s)")
    if _v in (None, ''):
        parts.append("Dead band switching delay = 1e-6")
    else:
        parts.append("Dead band switching delay = " + _one(_v))
    # At position of period：选择量，按文档取值分支
    _v = _get(values, "At position of period")
    if _v is None:
        parts.append("Signal change at position in period = High")
    elif _same(_v, "High"):
        parts.append("Signal change at position in period = High")
    elif _same(_v, "Low"):
        parts.append("Signal change at position in period = Low")
    elif _same(_v, "Change"):
        parts.append("Signal change at position in period = Change")
    elif _same(_v, "NoChange"):
        parts.append("Signal change at position in period = NoChange")
    else:
        parts.append("Signal change at position in period = " + _one(_v))
    # At compare n：选择量，按文档取值分支
    _v = _get(values, "At compare n")
    if _v is None:
        parts.append("Signal change at comparator n trigger = High")
    elif _same(_v, "High"):
        parts.append("Signal change at comparator n trigger = High")
    elif _same(_v, "Low"):
        parts.append("Signal change at comparator n trigger = Low")
    elif _same(_v, "Change"):
        parts.append("Signal change at comparator n trigger = Change")
    elif _same(_v, "NoChange"):
        parts.append("Signal change at comparator n trigger = NoChange")
    else:
        parts.append("Signal change at comparator n trigger = " + _one(_v))
    # At compare n direction count：选择量，按文档取值分支
    _v = _get(values, "At compare n direction count")
    if _v is None:
        parts.append("Signal change at comparator n trigger = High")
    elif _same(_v, "High"):
        parts.append("Signal change at comparator n trigger = High")
    elif _same(_v, "Low"):
        parts.append("Signal change at comparator n trigger = Low")
    elif _same(_v, "Change"):
        parts.append("Signal change at comparator n trigger = Change")
    elif _same(_v, "NoChange"):
        parts.append("Signal change at comparator n trigger = NoChange")
    else:
        parts.append("Signal change at comparator n trigger = " + _one(_v))
    # Phase offset in degree (0-360)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset in degree (0-360)")
    if _v not in (None, ''):
        parts.append("PWM waveform offset scalar from 0 to 360 = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Type of events to generate = ADC start")
    elif _same(_v, "ADC start"):
        parts.append("Type of events to generate = ADC start")
    elif _same(_v, "PWM interrupt"):
        parts.append("Type of events to generate = PWM interrupt")
    elif _same(_v, "ADC start and PWM interrupt"):
        parts.append("Type of events to generate = ADC start and PWM interrupt")
    else:
        parts.append("Type of events to generate = " + _one(_v))
    # ADC start condition：要填值或数据，取实例值或占位符
    _v = _get(values, "ADC start condition")
    if _v in (None, ''):
        parts.append("Trigger mode relative to PWM waveform End of = PWM period")
    else:
        parts.append("Trigger mode relative to PWM waveform End of = " + _one(_v))
    # Generate on：选择量，按文档取值分支
    _v = _get(values, "Generate on")
    if _v is None:
        parts.append("Generate event on multiple of = PWM update 1st event")
    elif _same(_v, "PWM update 1st event"):
        parts.append("Generate event on multiple of = PWM update 1st event")
    elif _same(_v, "n th event"):
        parts.append("Generate event on multiple of = n th event")
    elif _same(_v, "16th event"):
        parts.append("Generate event on multiple of = 16th event")
    else:
        parts.append("Generate event on multiple of = " + _one(_v))
    # Number of replicas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of replicas")
    if _v in (None, ''):
        parts.append("Generate replica event ports = 1")
    else:
        parts.append("Generate replica event ports = " + _one(_v))
    # PWM interrupt condition：要填值或数据，取实例值或占位符
    _v = _get(values, "PWM interrupt condition")
    if _v in (None, ''):
        parts.append("Trigger mode relative to PWM waveform End of = PWM period")
    else:
        parts.append("Trigger mode relative to PWM waveform End of = " + _one(_v))
    # Interrupt latency (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interrupt latency (s)")
    if _v in (None, ''):
        parts.append("Interrupt generation latency = 0")
    else:
        parts.append("Interrupt generation latency = " + _one(_v))

