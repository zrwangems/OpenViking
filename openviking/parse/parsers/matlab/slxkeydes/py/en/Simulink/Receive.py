# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Messages & Events/Receive.md
"""块描述：Receive（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Receive"
TITLE = "Receive"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Messages & Events/Receive.md",
    "SimEvents/Message_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive messages"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Receive block extracts data from received messages and writes them to the output signal port. If there are no new messages when the block executes, the block uses the Value source when queue is empty value."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input message scalar | vector | matrix"),
    ("Port_S", "output", "Show whether a message was received scalar"),
    ("Port_1", "output", "Output signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use internal queue", "Use internal queue", "Select to use an internal queue on", "choice", "(default for SimEvents ® )"),
    ("Overwrite the oldest element if queue is full", "Overwrite the oldest element if queue is full", "Specify queue overwriting policy on", "choice", "(default for Simulink)"),
    ("Queue length", "Queue length", "Specify the length of the message queue", "value", "16"),
    ("Queue type", "Queue type", "Specify message queue sorting policy", "choice", "FIFO"),
    ("Priority order", "Priority order", "Specify message queue priority", "choice", "Ascending"),
    ("Show receive status", "Show receive status", "Show whether a message was received", "toggle", "off"),
    ("Initial value", "Initial value", "Set initial data value", "value", "[](unspecified)"),
    ("Value source when queue is empty", "Value source when queue is empty", "Value source for empty queue", "choice", "Hold last value"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Specify the time interval between samples", "value", "-1"),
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
    # Use internal queue：选择量，按文档取值分支
    _v = _get(values, "Use internal queue")
    if _v is None:
        parts.append("Select to use an internal queue on = (default for SimEvents ® )")
    elif _same(_v, "(default for SimEvents ® )"):
        parts.append("Select to use an internal queue on = (default for SimEvents ® )")
    elif _same(_v, "off (default for Simulink ® )"):
        parts.append("Select to use an internal queue on = off (default for Simulink ® )")
    else:
        parts.append("Select to use an internal queue on = " + _one(_v))
    # Overwrite the oldest element if queue is full：选择量，按文档取值分支
    _v = _get(values, "Overwrite the oldest element if queue is full")
    if _v is None:
        parts.append("Specify queue overwriting policy on = (default for Simulink)")
    elif _same(_v, "(default for Simulink)"):
        parts.append("Specify queue overwriting policy on = (default for Simulink)")
    elif _same(_v, "off (default for SimEvents)"):
        parts.append("Specify queue overwriting policy on = off (default for SimEvents)")
    else:
        parts.append("Specify queue overwriting policy on = " + _one(_v))
    # Queue length：要填值或数据，取实例值或占位符
    _v = _get(values, "Queue length")
    if _v in (None, ''):
        parts.append("Specify the length of the message queue = 16")
    else:
        parts.append("Specify the length of the message queue = " + _one(_v))
    # Queue type：选择量，按文档取值分支
    _v = _get(values, "Queue type")
    if _v is None:
        parts.append("Specify message queue sorting policy = FIFO")
    elif _same(_v, "FIFO"):
        parts.append("Specify message queue sorting policy = FIFO")
    elif _same(_v, "LIFO"):
        parts.append("Specify message queue sorting policy = LIFO")
    elif _same(_v, "Priority"):
        parts.append("Specify message queue sorting policy = Priority")
    else:
        parts.append("Specify message queue sorting policy = " + _one(_v))
    # Priority order：选择量，按文档取值分支
    _v = _get(values, "Priority order")
    if _v is None:
        parts.append("Specify message queue priority = Ascending")
    elif _same(_v, "Ascending"):
        parts.append("Specify message queue priority = Ascending")
    elif _same(_v, "Descending"):
        parts.append("Specify message queue priority = Descending")
    else:
        parts.append("Specify message queue priority = " + _one(_v))
    # Show receive status：开关量，if/else 分支
    _v = _get(values, "Show receive status")
    if _v is None:
        parts.append("Show whether a message was received = off")
    elif _on(_v):
        parts.append("Show whether a message was received = on")
    else:
        parts.append("Show whether a message was received = off")
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v in (None, ''):
        parts.append("Set initial data value = [](unspecified)")
    else:
        parts.append("Set initial data value = " + _one(_v))
    # Value source when queue is empty：选择量，按文档取值分支
    _v = _get(values, "Value source when queue is empty")
    if _v is None:
        parts.append("Value source for empty queue = Hold last value")
    elif _same(_v, "Hold last value"):
        parts.append("Value source for empty queue = Hold last value")
    elif _same(_v, "Use initial value"):
        parts.append("Value source for empty queue = Use initial value")
    else:
        parts.append("Value source for empty queue = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Specify the time interval between samples = -1")
    else:
        parts.append("Specify the time interval between samples = " + _one(_v))

