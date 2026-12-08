# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SimEvents/Conveyor_System.md
"""块描述：desConveyorSystem（SimEvents，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "desConveyorSystem"
TITLE = "Conveyor System"
TOOLBOX = "SimEvents"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SimEvents/Conveyor_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Transport entities"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Conveyor System block transports entities across the surface of a conveyor. Entities enter the block by sliding onto the conveyor surface and they depart the block by sliding off. You can specify the speed of the conveyor."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Incoming entity scalar | vector | matrix"),
    ("S", "input", "Incoming anonymous entity scalar"),
    ("Port_1", "output", "Exiting entity scalar | vector | matrix"),
    ("Port_d", "output", "Number of entities departed off | on"),
    ("Port_n", "output", "Number of entities in block off | on"),
    ("Port_pe", "output", "Pending entity in block off | on"),
    ("Port_s", "output", "Conveyor speed off | on"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Conveyor length", "Conveyor length", "Length of surface", "choice", "100"),
    ("Conveyor speed", "Conveyor speed", "Speed of the conveyor surface", "choice", "1000"),
    ("Minimum distance between entities", "Minimum distance between entities", "Minimum physical separation", "choice", "0"),
    ("Entity length source", "Entity length source", "Entity length source", "choice", "Dialog"),
    ("Entity length value", "Entity length value", "Length of entities", "choice", "1"),
    ("Entity length attribute name", "Entity length attribute name", "Name of entity length attribute", "value", "Length"),
    ("Blocked output behavior", "Blocked output behavior", "Behavior when the output is blocked", "choice", "Accumulate"),
    ("Error if conveyor full", "Error if conveyor full", "Conveyor behavior when the maximum number of entities is reached", "toggle", "on"),
    ("Variable conveyor speed", "Variable conveyor speed", "Constant or variable conveyor speed", "toggle", "off"),
    ("Number of entities departed, d", "Number of entities departed, d", "Number of entities departed", "toggle", "off"),
    ("Number of entities in block, n", "Number of entities in block, n", "Number of existing entities", "toggle", "off"),
    ("Pending entity in block, pe", "Pending entity in block, pe", "Pending entities", "toggle", "off"),
    ("Number of entities extracted, ex", "Number of entities extracted, ex", "Number of entities extracted from this block", "toggle", "off"),
    ("Conveyor speed, s", "Conveyor speed, s", "Speed of the conveyor for the duration of the simulation", "toggle", "off"),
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
    # Conveyor length：选择量，按文档取值分支
    _v = _get(values, "Conveyor length")
    if _v is None:
        parts.append("Length of surface = 100")
    elif _same(_v, "100"):
        parts.append("Length of surface = 100")
    elif _same(_v, "numeric"):
        parts.append("Length of surface = numeric")
    else:
        parts.append("Length of surface = " + _one(_v))
    # Conveyor speed：选择量，按文档取值分支
    _v = _get(values, "Conveyor speed")
    if _v is None:
        parts.append("Speed of the conveyor surface = 1000")
    elif _same(_v, "1000"):
        parts.append("Speed of the conveyor surface = 1000")
    elif _same(_v, "numeric"):
        parts.append("Speed of the conveyor surface = numeric")
    else:
        parts.append("Speed of the conveyor surface = " + _one(_v))
    # Minimum distance between entities：选择量，按文档取值分支
    _v = _get(values, "Minimum distance between entities")
    if _v is None:
        parts.append("Minimum physical separation = 0")
    elif _same(_v, "0"):
        parts.append("Minimum physical separation = 0")
    elif _same(_v, "numeric"):
        parts.append("Minimum physical separation = numeric")
    else:
        parts.append("Minimum physical separation = " + _one(_v))
    # Entity length source：选择量，按文档取值分支
    _v = _get(values, "Entity length source")
    if _v is None:
        parts.append("Entity length source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Entity length source = Dialog")
    elif _same(_v, "Attribute"):
        parts.append("Entity length source = Attribute")
    else:
        parts.append("Entity length source = " + _one(_v))
    # Entity length value：选择量，按文档取值分支
    _v = _get(values, "Entity length value")
    if _v is None:
        parts.append("Length of entities = 1")
    elif _same(_v, "1"):
        parts.append("Length of entities = 1")
    elif _same(_v, "numeric"):
        parts.append("Length of entities = numeric")
    else:
        parts.append("Length of entities = " + _one(_v))
    # Entity length attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity length attribute name")
    if _v in (None, ''):
        parts.append("Name of entity length attribute = Length")
    else:
        parts.append("Name of entity length attribute = " + _one(_v))
    # Blocked output behavior：选择量，按文档取值分支
    _v = _get(values, "Blocked output behavior")
    if _v is None:
        parts.append("Behavior when the output is blocked = Accumulate")
    elif _same(_v, "Accumulate"):
        parts.append("Behavior when the output is blocked = Accumulate")
    elif _same(_v, "Pause"):
        parts.append("Behavior when the output is blocked = Pause")
    elif _same(_v, "Error"):
        parts.append("Behavior when the output is blocked = Error")
    else:
        parts.append("Behavior when the output is blocked = " + _one(_v))
    # Error if conveyor full：开关量，if/else 分支
    _v = _get(values, "Error if conveyor full")
    if _v is None:
        parts.append("Conveyor behavior when the maximum number of entities is reached = on")
    elif _on(_v):
        parts.append("Conveyor behavior when the maximum number of entities is reached = on")
    else:
        parts.append("Conveyor behavior when the maximum number of entities is reached = off")
    # Variable conveyor speed：开关量，if/else 分支
    _v = _get(values, "Variable conveyor speed")
    if _v is None:
        parts.append("Constant or variable conveyor speed = off")
    elif _on(_v):
        parts.append("Constant or variable conveyor speed = on")
    else:
        parts.append("Constant or variable conveyor speed = off")
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("Number of entities departed = off")
    elif _on(_v):
        parts.append("Number of entities departed = on")
    else:
        parts.append("Number of entities departed = off")
    # Number of entities in block, n：开关量，if/else 分支
    _v = _get(values, "Number of entities in block, n")
    if _v is None:
        parts.append("Number of existing entities = off")
    elif _on(_v):
        parts.append("Number of existing entities = on")
    else:
        parts.append("Number of existing entities = off")
    # Pending entity in block, pe：开关量，if/else 分支
    _v = _get(values, "Pending entity in block, pe")
    if _v is None:
        parts.append("Pending entities = off")
    elif _on(_v):
        parts.append("Pending entities = on")
    else:
        parts.append("Pending entities = off")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("Number of entities extracted from this block = off")
    elif _on(_v):
        parts.append("Number of entities extracted from this block = on")
    else:
        parts.append("Number of entities extracted from this block = off")
    # Conveyor speed, s：开关量，if/else 分支
    _v = _get(values, "Conveyor speed, s")
    if _v is None:
        parts.append("Speed of the conveyor for the duration of the simulation = off")
    elif _on(_v):
        parts.append("Speed of the conveyor for the duration of the simulation = on")
    else:
        parts.append("Speed of the conveyor for the duration of the simulation = off")

