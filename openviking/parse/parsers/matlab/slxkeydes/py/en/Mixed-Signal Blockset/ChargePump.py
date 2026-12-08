# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/PLL/Building Blocks/Charge_Pump.md
"""块描述：ChargePump（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ChargePump"
TITLE = "Charge Pump"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Building Blocks/Charge_Pump.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Output a current proportional to the difference in duty cycle between two input ports"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Charge Pump block produces an output current which is proportional to the difference in duty cycles between the signals at its up and down input ports."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("up", "input", "Input port scalar"),
    ("down", "input", "Input port scalar"),
    ("out", "output", "Output port scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output current (A)", "Output current (A)", "Design output current", "value", "1e-3"),
    ("Input threshold (V)", "Input threshold (V)", "Logic switching threshold at input ports", "value", "0.5"),
    ("Enable increased buffer size", "Enable increased buffer size", "Enable increased buffer size", "toggle", "off"),
    ("Buffer size", "Buffer size", "Number of samples of the input buffering available during simulation", "value", "10"),
    ("Enable current impairments", "Enable current impairments", "Add current impairments to simulation", "toggle", "on"),
    ("Current imbalance (A)", "Current imbalance (A)", "Difference between full scale positive and negative current", "value", "1e-7"),
    ("Leakage current (A)", "Leakage current (A)", "Output current without any input", "value", "1e-8"),
    ("Enable timing impairments", "Enable timing impairments", "Add timing impairments to simulation", "toggle", "on"),
    ("Output step size calculation", "Output step size calculation", "Determine how output step size is calculated", "choice", "Default"),
    ("Maximum frequency of interest (Hz)", "Maximum frequency of interest (Hz)", "Maximum frequency of interest at output", "value", "10e9"),
    ("Rise/fall time (s)", "Rise/fall time (s)", "20%-80% rise/fall time for up input port", "value", "5e-9"),
    ("Up propagation delay", "Up propagation delay", "Total propagation delay for up input port", "value", "6e-9"),
    ("Rise/fall time", "Rise/fall time", "20%-80% rise/fall time for down input port", "value", "2e-9"),
    ("Down propagation delay", "Down propagation delay", "Total propagation delay for down input port", "value", "4e-9"),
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
    # Output current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output current (A)")
    if _v in (None, ''):
        parts.append("Design output current = 1e-3")
    else:
        parts.append("Design output current = " + _one(_v))
    # Input threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input threshold (V)")
    if _v in (None, ''):
        parts.append("Logic switching threshold at input ports = 0.5")
    else:
        parts.append("Logic switching threshold at input ports = " + _one(_v))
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
        parts.append("Number of samples of the input buffering available during simulation = 10")
    else:
        parts.append("Number of samples of the input buffering available during simulation = " + _one(_v))
    # Enable current impairments：开关量，if/else 分支
    _v = _get(values, "Enable current impairments")
    if _v is None:
        parts.append("Add current impairments to simulation = on")
    elif _on(_v):
        parts.append("Add current impairments to simulation = on")
    else:
        parts.append("Add current impairments to simulation = off")
    # Current imbalance (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current imbalance (A)")
    if _v in (None, ''):
        parts.append("Difference between full scale positive and negative current = 1e-7")
    else:
        parts.append("Difference between full scale positive and negative current = " + _one(_v))
    # Leakage current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Leakage current (A)")
    if _v in (None, ''):
        parts.append("Output current without any input = 1e-8")
    else:
        parts.append("Output current without any input = " + _one(_v))
    # Enable timing impairments：开关量，if/else 分支
    _v = _get(values, "Enable timing impairments")
    if _v is None:
        parts.append("Add timing impairments to simulation = on")
    elif _on(_v):
        parts.append("Add timing impairments to simulation = on")
    else:
        parts.append("Add timing impairments to simulation = off")
    # Output step size calculation：选择量，按文档取值分支
    _v = _get(values, "Output step size calculation")
    if _v is None:
        parts.append("Determine how output step size is calculated = Default")
    elif _same(_v, "Default"):
        parts.append("Determine how output step size is calculated = Default")
    elif _same(_v, "Advanced"):
        parts.append("Determine how output step size is calculated = Advanced")
    else:
        parts.append("Determine how output step size is calculated = " + _one(_v))
    # Maximum frequency of interest (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum frequency of interest (Hz)")
    if _v in (None, ''):
        parts.append("Maximum frequency of interest at output = 10e9")
    else:
        parts.append("Maximum frequency of interest at output = " + _one(_v))
    # Rise/fall time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time (s)")
    if _v in (None, ''):
        parts.append("20%-80% rise/fall time for up input port = 5e-9")
    else:
        parts.append("20%-80% rise/fall time for up input port = " + _one(_v))
    # Up propagation delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Up propagation delay")
    if _v in (None, ''):
        parts.append("Total propagation delay for up input port = 6e-9")
    else:
        parts.append("Total propagation delay for up input port = " + _one(_v))
    # Rise/fall time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time")
    if _v in (None, ''):
        parts.append("20%-80% rise/fall time for down input port = 2e-9")
    else:
        parts.append("20%-80% rise/fall time for down input port = " + _one(_v))
    # Down propagation delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Down propagation delay")
    if _v in (None, ''):
        parts.append("Total propagation delay for down input port = 4e-9")
    else:
        parts.append("Total propagation delay for down input port = " + _one(_v))

