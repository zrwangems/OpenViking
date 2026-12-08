# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Continuous/Variable_Time_Delay.md
"""块描述：VariableTransportDelay（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VariableTransportDelay"
TITLE = "Variable Time Delay"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Continuous/Variable_Time_Delay.md",
    "Simulink/Continuous/Variable_Transport_Delay.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Delay input by variable amount of time"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Variable Transport Delay and Variable Time Delay blocks appear as two blocks in the Simulink® block library. However, they are the same Simulink block with different settings for the Select delay type parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("t 0", "input", "Time delay input scalar | vector | matrix"),
    ("t i", "input", "Instantaneous time delay input scalar | vector | matrix"),
    ("Port_1", "output", "Delayed signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select delay type", "Select delay type", "Type of delay", "choice", "Variable time delay"),
    ("Maximum delay", "Maximum delay", "Maximum value of time delay input", "value", "10"),
    ("Initial output", "Initial output", "Initial output", "value", "0"),
    ("Initial buffer size", "Initial buffer size", "Initial memory allocation", "value", "1024"),
    ("Use fixed buffer size", "Use fixed buffer size", "Use fixed-size buffer", "toggle", "off"),
    ("Handle zero delay", "Handle zero delay", "Option to allow zero delay", "toggle", "off"),
    ("Direct feedthrough of input during linearization", "Direct feedthrough of input during linearization", "Option to use zero delay during linearization and trimming operations", "toggle", "off"),
    ("Pade order (for linearization)", "Pade order (for linearization)", "Order of", "value", "Pade approximation 0"),
    ("Absolute tolerance", "Absolute tolerance", "Absolute tolerance for computing block state", "value", "auto"),
    ("State Name (e.g., 'position')", "State Name (e.g., 'position')", "Unique name for each state", "value", "' '"),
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
    # Select delay type：选择量，按文档取值分支
    _v = _get(values, "Select delay type")
    if _v is None:
        parts.append("Type of delay = Variable time delay")
    elif _same(_v, "Variable time delay"):
        parts.append("Type of delay = Variable time delay")
    elif _same(_v, "Variable transport delay"):
        parts.append("Type of delay = Variable transport delay")
    else:
        parts.append("Type of delay = " + _one(_v))
    # Maximum delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum delay")
    if _v in (None, ''):
        parts.append("Maximum value of time delay input = 10")
    else:
        parts.append("Maximum value of time delay input = " + _one(_v))
    # Initial output：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("Initial output = 0")
    else:
        parts.append("Initial output = " + _one(_v))
    # Initial buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial buffer size")
    if _v in (None, ''):
        parts.append("Initial memory allocation = 1024")
    else:
        parts.append("Initial memory allocation = " + _one(_v))
    # Use fixed buffer size：开关量，if/else 分支
    _v = _get(values, "Use fixed buffer size")
    if _v is None:
        parts.append("Use fixed-size buffer = off")
    elif _on(_v):
        parts.append("Use fixed-size buffer = on")
    else:
        parts.append("Use fixed-size buffer = off")
    # Handle zero delay：开关量，if/else 分支
    _v = _get(values, "Handle zero delay")
    if _v is None:
        parts.append("Option to allow zero delay = off")
    elif _on(_v):
        parts.append("Option to allow zero delay = on")
    else:
        parts.append("Option to allow zero delay = off")
    # Direct feedthrough of input during linearization：开关量，if/else 分支
    _v = _get(values, "Direct feedthrough of input during linearization")
    if _v is None:
        parts.append("Option to use zero delay during linearization and trimming operations = off")
    elif _on(_v):
        parts.append("Option to use zero delay during linearization and trimming operations = on")
    else:
        parts.append("Option to use zero delay during linearization and trimming operations = off")
    # Pade order (for linearization)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pade order (for linearization)")
    if _v in (None, ''):
        parts.append("Order of = Pade approximation 0")
    else:
        parts.append("Order of = " + _one(_v))
    # Absolute tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance")
    if _v in (None, ''):
        parts.append("Absolute tolerance for computing block state = auto")
    else:
        parts.append("Absolute tolerance for computing block state = " + _one(_v))
    # State Name (e.g., 'position')：要填值或数据，取实例值或占位符
    _v = _get(values, "State Name (e.g., 'position')")
    if _v in (None, ''):
        parts.append("Unique name for each state = ' '")
    else:
        parts.append("Unique name for each state = " + _one(_v))

