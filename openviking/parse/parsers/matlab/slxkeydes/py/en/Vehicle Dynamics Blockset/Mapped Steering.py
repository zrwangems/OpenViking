# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Steering/Mapped_Steering.md
"""块描述：Mapped Steering（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Mapped Steering"
TITLE = "Mapped Steering"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Steering/Mapped_Steering.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Mapped steering with speed-dependent option"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Mapped Steering block implements lookup tables to calculate the right and left wheel angles. Use the Speed dependent parameter to implement a speed-dependent table for the steering angle calculations."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("AngIn", "input", "Steering angle scalar"),
    ("VehSpd", "input", "Vehicle speed scalar"),
    ("Info", "output", "Bus signal bus"),
    ("AngLft", "output", "Left wheel angle scalar"),
    ("AngRght", "output", "Right wheel angle scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Speed dependent", "Speed dependent", "Use speed-dependent tables", "toggle", "on"),
    ("Steering type", "Steering type", "Use speed-dependent tables", "choice", "Steering wheel angle"),
    ("Steering angle breakpoints, StrgAngBpts", "Steering angle breakpoints, StrgAngBpts", "Steering angle breakpoints", "value", "[-1.5*pi 1.5*pi]"),
    ("Rack travel displacement breakpoints, RackDispBpts", "Rack travel displacement breakpoints, RackDispBpts", "Rack travel displacement breakpoints", "value", "[-40 -19.2 -4.53 4.53 19.2 40]"),
    ("Gear ratio table, GrTbl", "Gear ratio table, GrTbl", "Gear ratio table", "value", "[9.87 9.87 7.16 7.16 9.87 9.87]*2*pi"),
    ("Gear ratio constant, Gr", "Gear ratio constant, Gr", "Gear ratio constant", "value", "8.28*2*pi"),
    ("Left wheel angle table, WhlLftTbl", "Left wheel angle table, WhlLftTbl", "Left wheel angle table", "value", "[-1.5*pi 1.5*pi]/13.5]"),
    ("Right wheel angle table, WhlRghtTbl", "Right wheel angle table, WhlRghtTbl", "Right wheel angle table", "value", "[-1.5*pi 1.5*pi]/13.5]"),
    ("Vehicle speed breakpoints, VehSpdBpts", "Vehicle speed breakpoints, VehSpdBpts", "Vehicle speed breakpoints", "value", "[-1 1]"),
    ("Superimposed speed factor table, SpdFctTbl", "Superimposed speed factor table, SpdFctTbl", "Speed factor", "value", "[1 1]"),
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
    # Speed dependent：开关量，if/else 分支
    _v = _get(values, "Speed dependent")
    if _v is None:
        parts.append("Use speed-dependent tables = on")
    elif _on(_v):
        parts.append("Use speed-dependent tables = on")
    else:
        parts.append("Use speed-dependent tables = off")
    # Steering type：选择量，按文档取值分支
    _v = _get(values, "Steering type")
    if _v is None:
        parts.append("Use speed-dependent tables = Steering wheel angle")
    elif _same(_v, "Steering wheel angle"):
        parts.append("Use speed-dependent tables = Steering wheel angle")
    elif _same(_v, "Rack travel displacement"):
        parts.append("Use speed-dependent tables = Rack travel displacement")
    else:
        parts.append("Use speed-dependent tables = " + _one(_v))
    # Steering angle breakpoints, StrgAngBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, StrgAngBpts")
    if _v in (None, ''):
        parts.append("Steering angle breakpoints = [-1.5*pi 1.5*pi]")
    else:
        parts.append("Steering angle breakpoints = " + _one(_v))
    # Rack travel displacement breakpoints, RackDispBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack travel displacement breakpoints, RackDispBpts")
    if _v in (None, ''):
        parts.append("Rack travel displacement breakpoints = [-40 -19.2 -4.53 4.53 19.2 40]")
    else:
        parts.append("Rack travel displacement breakpoints = " + _one(_v))
    # Gear ratio table, GrTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio table, GrTbl")
    if _v in (None, ''):
        parts.append("Gear ratio table = [9.87 9.87 7.16 7.16 9.87 9.87]*2*pi")
    else:
        parts.append("Gear ratio table = " + _one(_v))
    # Gear ratio constant, Gr：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio constant, Gr")
    if _v in (None, ''):
        parts.append("Gear ratio constant = 8.28*2*pi")
    else:
        parts.append("Gear ratio constant = " + _one(_v))
    # Left wheel angle table, WhlLftTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Left wheel angle table, WhlLftTbl")
    if _v in (None, ''):
        parts.append("Left wheel angle table = [-1.5*pi 1.5*pi]/13.5]")
    else:
        parts.append("Left wheel angle table = " + _one(_v))
    # Right wheel angle table, WhlRghtTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Right wheel angle table, WhlRghtTbl")
    if _v in (None, ''):
        parts.append("Right wheel angle table = [-1.5*pi 1.5*pi]/13.5]")
    else:
        parts.append("Right wheel angle table = " + _one(_v))
    # Vehicle speed breakpoints, VehSpdBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle speed breakpoints, VehSpdBpts")
    if _v in (None, ''):
        parts.append("Vehicle speed breakpoints = [-1 1]")
    else:
        parts.append("Vehicle speed breakpoints = " + _one(_v))
    # Superimposed speed factor table, SpdFctTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Superimposed speed factor table, SpdFctTbl")
    if _v in (None, ''):
        parts.append("Speed factor = [1 1]")
    else:
        parts.append("Speed factor = " + _one(_v))

