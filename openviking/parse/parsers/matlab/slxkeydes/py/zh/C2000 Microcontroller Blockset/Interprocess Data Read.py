# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Target Communication/Interprocess_Data_Read.md
"""块描述：Interprocess Data Read（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interprocess Data Read"
TITLE = "Interprocess Data Read"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Target Communication/Interprocess_Data_Read.md",
    "SoC Blockset/Processor Interconnect/Interprocess_Data_Read.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用进程间通信通道从另一个处理器接收消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Interprocess Data Read 模块使用进程间数据通道异步接收来自 SoC 中另一个处理器的消息。Interprocess Data Read 模块连接到 Interprocess Data Channel 模块，而该模块同样连接到包含在单独处理器参考模型中的 Interprocess Data Write 模块。在仿真中，来自另一个处理器的数据会在包含 Interprocess Data Read 模块及相关异步任务的处理器中异步接收和处理。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("msg", "input", "来自进程间数据通道的数据消息 scalar"),
    ("data", "output", "从另一个处理器读取的数据帧 vector"),
    ("status", "output", "进程间数据读取状态 0 | 1 | 2 | 4 | 6"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable simulation port", "Enable simulation port", "为模块启用外设仿真端口", "toggle", "on"),
    ("Data type", "Data type", "进程间数据通道的数据类型", "value", "double"),
    ("Circular FIFO depth", "Circular FIFO depth", "存储缓冲区数量", "value", "1"),
    ("Circular FIFO element size", "Circular FIFO element size", "从进程间数据通道读取的数据向量大小", "value", "1"),
    ("Channel number", "Channel number", "选择通道号", "choice", "0"),
    ("Acknowledge interrupts", "Acknowledge interrupts", "选择以确认中断", "toggle", "off"),
    ("Participating cores", "Participating cores", "选择处理器的参与内核 The options vary based on the hardware board you select", "value", None),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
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
    # Enable simulation port：开关量，if/else 分支
    _v = _get(values, "Enable simulation port")
    if _v is None:
        parts.append("为模块启用外设仿真端口 = 开")
    elif _on(_v):
        parts.append("为模块启用外设仿真端口 = 开")
    else:
        parts.append("为模块启用外设仿真端口 = 关")
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("进程间数据通道的数据类型 = double")
    else:
        parts.append("进程间数据通道的数据类型 = " + _one(_v))
    # Circular FIFO depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Circular FIFO depth")
    if _v in (None, ''):
        parts.append("存储缓冲区数量 = 1")
    else:
        parts.append("存储缓冲区数量 = " + _one(_v))
    # Circular FIFO element size：要填值或数据，取实例值或占位符
    _v = _get(values, "Circular FIFO element size")
    if _v in (None, ''):
        parts.append("从进程间数据通道读取的数据向量大小 = 1")
    else:
        parts.append("从进程间数据通道读取的数据向量大小 = " + _one(_v))
    # Channel number：选择量，按文档取值分支
    _v = _get(values, "Channel number")
    if _v is None:
        parts.append("选择通道号 = 0")
    elif _same(_v, "0"):
        parts.append("选择通道号 = 0")
    elif _same(_v, "1"):
        parts.append("选择通道号 = 1")
    elif _same(_v, "2"):
        parts.append("选择通道号 = 2")
    else:
        parts.append("选择通道号 = " + _one(_v))
    # Acknowledge interrupts：开关量，if/else 分支
    _v = _get(values, "Acknowledge interrupts")
    if _v is None:
        parts.append("选择以确认中断 = 关")
    elif _on(_v):
        parts.append("选择以确认中断 = 开")
    else:
        parts.append("选择以确认中断 = 关")
    # Participating cores：要填值或数据，取实例值或占位符
    _v = _get(values, "Participating cores")
    if _v not in (None, ''):
        parts.append("选择处理器的参与内核 The options vary based on the hardware board you select = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))

