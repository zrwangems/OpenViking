# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/PLL/Measurements & Testbenches/PFD_and_Charge_Pump_Testbench.md
"""块描述：PFDChargePumpTestbench（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PFDChargePumpTestbench"
TITLE = "PFD and Charge Pump Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Measurements & Testbenches/PFD_and_Charge_Pump_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generic test environment for phase/frequency detectors and charge pumps"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PFD and Charge Pump Testbench block evaluates the behavioral model of a PFD and charge pump. A single stimulus generator determines whether the PFD is operating in the phase offset mode or frequency offset mode."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from PFD up", "input", "Measures PFD reference frequency scalar"),
    ("from PFD down", "input", "Measures PFD feedback frequency scalar"),
    ("from charge pump", "input", "Measures charge pump output current scalar"),
    ("to PFD reference", "output", "Provides reference frequency to PFD scalar"),
    ("to PFD feedback", "output", "Provides feedback frequency to PFD scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Phase sweep (°)", "Phase sweep (°)", "Maximum phase excursion from phase offset", "value", "300"),
    ("Phase offset (°)", "Phase offset (°)", "Relative phase value at center of phase sweep", "value", "0"),
    ("Clock frequency (Hz)", "Clock frequency (Hz)", "Desired reference clock frequency 2.5e9", "value", "Hz"),
    ("Number of phases in sweep", "Number of phases in sweep", "Total number of evenly spaced phase offsets to simulate", "value", "2000"),
    ("Duty cycle (%)", "Duty cycle (%)", "Duty cycle of stimulus clock", "value", "50"),
    ("Plot figures on top after simulation", "Plot figures on top after simulation", "Plot figures on top after simulation", "toggle", "on"),
    ("Report PFD metrics", "Report PFD metrics", "Report PFD metrics", "toggle", "on"),
    ("Report Charge Pump metrics", "Report Charge Pump metrics", "Report Charge Pump metrics", "toggle", "on"),
    ("Logic Threshold (V)", "Logic Threshold (V)", "Switching threshold at input of charge pump", "value", "0.5"),
    ("Enable increased buffer size", "Enable increased buffer size", "Enable increased buffer size", "toggle", "off"),
    ("Buffer size", "Buffer size", "Number of samples of the input buffering available during simulation", "value", "5"),
    ("Target deadband (°)", "Target deadband (°)", "Maximum acceptable size of reduced sensitivity region near zero phase offset", "value", "0"),
    ("Target linear range (°)", "Target linear range (°)", "Maximum phase offset at which the output remains approximately equal to the input offset", "value", "290"),
    ("Target propagation delay (s)", "Target propagation delay (s)", "Maximum acceptable delay from input to output", "value", "60e-12"),
    ("Target rise/fall time (s)", "Target rise/fall time (s)", "Maximum acceptable 20% – 80% rise/fall time", "value", "30e-12"),
    ("Target sensitivity (A/°)", "Target sensitivity (A/°)", "Maximum acceptable charge pump sensitivity", "value", "1e-9"),
    ("Target phase offset (°)", "Target phase offset (°)", "Maximum acceptable phase offset at output of charge pump", "value", "10"),
    ("Target spur current (A)", "Target spur current (A)", "Charge pump output current magnitude 1e-7", "value", None),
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
    # Phase sweep (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase sweep (°)")
    if _v in (None, ''):
        parts.append("Maximum phase excursion from phase offset = 300")
    else:
        parts.append("Maximum phase excursion from phase offset = " + _one(_v))
    # Phase offset (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (°)")
    if _v in (None, ''):
        parts.append("Relative phase value at center of phase sweep = 0")
    else:
        parts.append("Relative phase value at center of phase sweep = " + _one(_v))
    # Clock frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock frequency (Hz)")
    if _v in (None, ''):
        parts.append("Desired reference clock frequency 2.5e9 = Hz")
    else:
        parts.append("Desired reference clock frequency 2.5e9 = " + _one(_v))
    # Number of phases in sweep：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of phases in sweep")
    if _v in (None, ''):
        parts.append("Total number of evenly spaced phase offsets to simulate = 2000")
    else:
        parts.append("Total number of evenly spaced phase offsets to simulate = " + _one(_v))
    # Duty cycle (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle (%)")
    if _v in (None, ''):
        parts.append("Duty cycle of stimulus clock = 50")
    else:
        parts.append("Duty cycle of stimulus clock = " + _one(_v))
    # Plot figures on top after simulation：开关量，if/else 分支
    _v = _get(values, "Plot figures on top after simulation")
    if _v is None:
        parts.append("Plot figures on top after simulation = on")
    elif _on(_v):
        parts.append("Plot figures on top after simulation = on")
    else:
        parts.append("Plot figures on top after simulation = off")
    # Report PFD metrics：开关量，if/else 分支
    _v = _get(values, "Report PFD metrics")
    if _v is None:
        parts.append("Report PFD metrics = on")
    elif _on(_v):
        parts.append("Report PFD metrics = on")
    else:
        parts.append("Report PFD metrics = off")
    # Report Charge Pump metrics：开关量，if/else 分支
    _v = _get(values, "Report Charge Pump metrics")
    if _v is None:
        parts.append("Report Charge Pump metrics = on")
    elif _on(_v):
        parts.append("Report Charge Pump metrics = on")
    else:
        parts.append("Report Charge Pump metrics = off")
    # Logic Threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Logic Threshold (V)")
    if _v in (None, ''):
        parts.append("Switching threshold at input of charge pump = 0.5")
    else:
        parts.append("Switching threshold at input of charge pump = " + _one(_v))
    # Enable increased buffer size：开关量，if/else 分支
    _v = _get(values, "Enable increased buffer size")
    if _v is None:
        parts.append("Enable increased buffer size = off")
    elif _on(_v):
        parts.append("Enable increased buffer size = on")
    else:
        parts.append("Enable increased buffer size = off")
    # Buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size")
    if _v in (None, ''):
        parts.append("Number of samples of the input buffering available during simulation = 5")
    else:
        parts.append("Number of samples of the input buffering available during simulation = " + _one(_v))
    # Target deadband (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target deadband (°)")
    if _v in (None, ''):
        parts.append("Maximum acceptable size of reduced sensitivity region near zero phase offset = 0")
    else:
        parts.append("Maximum acceptable size of reduced sensitivity region near zero phase offset = " + _one(_v))
    # Target linear range (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target linear range (°)")
    if _v in (None, ''):
        parts.append("Maximum phase offset at which the output remains approximately equal to the input offset = 290")
    else:
        parts.append("Maximum phase offset at which the output remains approximately equal to the input offset = " + _one(_v))
    # Target propagation delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target propagation delay (s)")
    if _v in (None, ''):
        parts.append("Maximum acceptable delay from input to output = 60e-12")
    else:
        parts.append("Maximum acceptable delay from input to output = " + _one(_v))
    # Target rise/fall time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target rise/fall time (s)")
    if _v in (None, ''):
        parts.append("Maximum acceptable 20% – 80% rise/fall time = 30e-12")
    else:
        parts.append("Maximum acceptable 20% – 80% rise/fall time = " + _one(_v))
    # Target sensitivity (A/°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target sensitivity (A/°)")
    if _v in (None, ''):
        parts.append("Maximum acceptable charge pump sensitivity = 1e-9")
    else:
        parts.append("Maximum acceptable charge pump sensitivity = " + _one(_v))
    # Target phase offset (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase offset (°)")
    if _v in (None, ''):
        parts.append("Maximum acceptable phase offset at output of charge pump = 10")
    else:
        parts.append("Maximum acceptable phase offset at output of charge pump = " + _one(_v))
    # Target spur current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target spur current (A)")
    if _v not in (None, ''):
        parts.append("Charge pump output current magnitude 1e-7 = " + _one(_v))

