# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Real-Time/RS232/FIFO_ASCII_read.md
"""块描述：FIFO Block: reader（Simulink Real-Time，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FIFO Block: reader"
TITLE = "FIFO ASCII read"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Real-Time/RS232/FIFO_ASCII_read.md",
    "Simulink Real-Time/RS232/FIFO_bin_read.md",
    "Simulink Real-Time/RS232/FIFO_read.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read simple data streams"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The FIFO Read block is the read side of a FIFO read/write pair. You use this block to parse simple data streams. The block functions in two modes that you set by using the Read to delimiter check box."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F", "input", "FIFO from which to read data serialfifoptr"),
    ("MAX", "input", "Maximum number of bytes to read from FIFO integer"),
    ("MIN", "input", "Minimum number of bytes to read from FIFO integer"),
    ("D", "output", "Parsed data read from FIFO vector"),
    ("ENA", "output", "Pass value of MAX through integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maximum read size", "Maximum read size", "Maximum number of characters returned by block", "value", "1024"),
    ("Minimum read size", "Minimum read size", "Minimum number of characters returned by block", "value", "1"),
    ("Read to delimiter", "Read to delimiter", "Return delimited element sets", "toggle", "on"),
    ("Delimiter", "Delimiter", "Terminator value for delimited element sets", "choice", "13"),
    ("Output vector type", "Output vector type", "Specify output data type 8 bit uint null", "choice", "terminated"),
    ("Max and Min read size ports", "Max and Min read size ports", "Enable maximum and minimum input ports", "toggle", "off"),
    ("Enable passthrough", "Enable passthrough", "Enable passthrough of MAX value", "toggle", "off"),
    ("Sample time", "Sample time", "Sample time of block", "choice", "-1"),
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
    # Maximum read size：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum read size")
    if _v in (None, ''):
        parts.append("Maximum number of characters returned by block = 1024")
    else:
        parts.append("Maximum number of characters returned by block = " + _one(_v))
    # Minimum read size：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum read size")
    if _v in (None, ''):
        parts.append("Minimum number of characters returned by block = 1")
    else:
        parts.append("Minimum number of characters returned by block = " + _one(_v))
    # Read to delimiter：开关量，if/else 分支
    _v = _get(values, "Read to delimiter")
    if _v is None:
        parts.append("Return delimited element sets = on")
    elif _on(_v):
        parts.append("Return delimited element sets = on")
    else:
        parts.append("Return delimited element sets = off")
    # Delimiter：选择量，按文档取值分支
    _v = _get(values, "Delimiter")
    if _v is None:
        parts.append("Terminator value for delimited element sets = 13")
    elif _same(_v, "13"):
        parts.append("Terminator value for delimited element sets = 13")
    elif _same(_v, "uint"):
        parts.append("Terminator value for delimited element sets = uint")
    else:
        parts.append("Terminator value for delimited element sets = " + _one(_v))
    # Output vector type：选择量，按文档取值分支
    _v = _get(values, "Output vector type")
    if _v is None:
        parts.append("Specify output data type 8 bit uint null = terminated")
    elif _same(_v, "terminated"):
        parts.append("Specify output data type 8 bit uint null = terminated")
    elif _same(_v, "count+32 bit int"):
        parts.append("Specify output data type 8 bit uint null = count+32 bit int")
    elif _same(_v, "count+32 bit uint"):
        parts.append("Specify output data type 8 bit uint null = count+32 bit uint")
    elif _same(_v, "count+16 bit int"):
        parts.append("Specify output data type 8 bit uint null = count+16 bit int")
    elif _same(_v, "count+16 bit uint"):
        parts.append("Specify output data type 8 bit uint null = count+16 bit uint")
    elif _same(_v, "8 bit int null terminated"):
        parts.append("Specify output data type 8 bit uint null = 8 bit int null terminated")
    else:
        parts.append("Specify output data type 8 bit uint null = " + _one(_v))
    # Max and Min read size ports：开关量，if/else 分支
    _v = _get(values, "Max and Min read size ports")
    if _v is None:
        parts.append("Enable maximum and minimum input ports = off")
    elif _on(_v):
        parts.append("Enable maximum and minimum input ports = on")
    else:
        parts.append("Enable maximum and minimum input ports = off")
    # Enable passthrough：开关量，if/else 分支
    _v = _get(values, "Enable passthrough")
    if _v is None:
        parts.append("Enable passthrough of MAX value = off")
    elif _on(_v):
        parts.append("Enable passthrough of MAX value = on")
    else:
        parts.append("Enable passthrough of MAX value = off")
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("Sample time of block = -1")
    elif _same(_v, "-1"):
        parts.append("Sample time of block = -1")
    elif _same(_v, "numeric"):
        parts.append("Sample time of block = numeric")
    else:
        parts.append("Sample time of block = " + _one(_v))

