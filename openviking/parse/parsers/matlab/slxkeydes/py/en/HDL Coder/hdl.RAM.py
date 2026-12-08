# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/HDL Coder/HDL RAMs/Dual_Port_RAM_System.md
"""块描述：hdl.RAM（HDL Coder，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "hdl.RAM"
TITLE = "Dual Port RAM System"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "HDL Coder/HDL RAMs/Dual_Port_RAM_System.md",
    "HDL Coder/HDL RAMs/Single_Port_RAM_System.md",
    "HDL Coder/HDL RAMs/Simple_Dual_Port_RAM_System.md",
    "HDL Coder/HDL RAMs/Simple_Tri_Port_RAM_System.md",
    "HDL Coder/HDL RAMs/True_Dual_Port_RAM_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Dual-port RAM that supports simultaneous read and write operations"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Dual Port RAM System block models a dual-port RAM that supports simultaneous read and write operations through output ports for read and write data."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("din", "input", "Data to write scalar | vector"),
    ("wr_addr", "input", "Address to write scalar | vector"),
    ("we", "input", "Write enable scalar | Vector"),
    ("rd_addr", "input", "Address to read scalar | vector"),
    ("rd_dout", "output", "Read output data scalar | vector"),
    ("wr_dout", "output", "Write output data scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type of RAM", "Type of RAM", "RAM type", "choice", "Dual port"),
    ("Use asynchronous read feature in target hardware", "Use asynchronous read feature in target hardware", "Option to enable asynchronous read feature in target hardware", "toggle", "off"),
    ("Behavior for write output", "Behavior for write output", "Write output behavior", "choice", "New data"),
    ("Initial output of RAM", "Initial output of RAM", "Initial simulation output of RAM", "value", "'0.0'"),
    ("Model RAM with one cycle of delay", "Model RAM with one cycle of delay", "Model RAM with one cycle of delay", "toggle", "on"),
    ("Specify vector input access", "Specify vector input access", "Specify vector input access as serial or parallel", "choice", "serial"),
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
    # Type of RAM：选择量，按文档取值分支
    _v = _get(values, "Type of RAM")
    if _v is None:
        parts.append("RAM type = Dual port")
    elif _same(_v, "Dual port"):
        parts.append("RAM type = Dual port")
    elif _same(_v, "Simple dual port"):
        parts.append("RAM type = Simple dual port")
    elif _same(_v, "Single port"):
        parts.append("RAM type = Single port")
    elif _same(_v, "True dual port"):
        parts.append("RAM type = True dual port")
    elif _same(_v, "Simple tri port"):
        parts.append("RAM type = Simple tri port")
    else:
        parts.append("RAM type = " + _one(_v))
    # Use asynchronous read feature in target hardware：开关量，if/else 分支
    _v = _get(values, "Use asynchronous read feature in target hardware")
    if _v is None:
        parts.append("Option to enable asynchronous read feature in target hardware = off")
    elif _on(_v):
        parts.append("Option to enable asynchronous read feature in target hardware = on")
    else:
        parts.append("Option to enable asynchronous read feature in target hardware = off")
    # Behavior for write output：选择量，按文档取值分支
    _v = _get(values, "Behavior for write output")
    if _v is None:
        parts.append("Write output behavior = New data")
    elif _same(_v, "New data"):
        parts.append("Write output behavior = New data")
    elif _same(_v, "Old data"):
        parts.append("Write output behavior = Old data")
    else:
        parts.append("Write output behavior = " + _one(_v))
    # Initial output of RAM：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output of RAM")
    if _v in (None, ''):
        parts.append("Initial simulation output of RAM = '0.0'")
    else:
        parts.append("Initial simulation output of RAM = " + _one(_v))
    # Model RAM with one cycle of delay：开关量，if/else 分支
    _v = _get(values, "Model RAM with one cycle of delay")
    if _v is None:
        parts.append("Model RAM with one cycle of delay = on")
    elif _on(_v):
        parts.append("Model RAM with one cycle of delay = on")
    else:
        parts.append("Model RAM with one cycle of delay = off")
    # Specify vector input access：选择量，按文档取值分支
    _v = _get(values, "Specify vector input access")
    if _v is None:
        parts.append("Specify vector input access as serial or parallel = serial")
    elif _same(_v, "serial"):
        parts.append("Specify vector input access as serial or parallel = serial")
    elif _same(_v, "parallel"):
        parts.append("Specify vector input access as serial or parallel = parallel")
    else:
        parts.append("Specify vector input access as serial or parallel = " + _one(_v))

