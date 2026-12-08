# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_SmallSat_Pack.md
"""块描述：Simulation 3D SmallSat Pack（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D SmallSat Pack"
TITLE = "Simulation 3D SmallSat Pack"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_SmallSat_Pack.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Create translation and rotation input matrices for SmallSat"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Simulation 3D SmallSat Pack block creates translation and rotation information for the Simulation 3D Spacecraft block with Type set to SmallSat."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Body_T", "input", "Body translation 1-by-3 matrix"),
    ("Body_R", "input", "Body rotation 1-by-3 matrix"),
    ("Translation", "output", "Spacecraft translation 20-by-3 array"),
    ("Rotation", "output", "Spacecraft rotation 20-by-3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Antenna 1 translation", "Antenna 1 translation", "Option to enable Antenna1_T input port", "toggle", "off"),
    ("Antenna 1 rotation", "Antenna 1 rotation", "Option to enable Antenna1_R input port", "toggle", "off"),
    ("Antenna 2 translation", "Antenna 2 translation", "Option to enable Antenna2_T input port", "toggle", "off"),
    ("Antenna 2 rotation", "Antenna 2 rotation", "Option to enable Antenna2_R input port", "toggle", "off"),
    ("Antenna 3 translation", "Antenna 3 translation", "Option to enable Antenna3_T input port", "toggle", "off"),
    ("Antenna 3 rotation", "Antenna 3 rotation", "Option to enable Antenna3_R input port", "toggle", "off"),
    ("Antenna 4 translation", "Antenna 4 translation", "Option to enable Antenna4_T input port", "toggle", "off"),
    ("Antenna 4 rotation", "Antenna 4 rotation", "Option to enable Antenna4_R input port", "toggle", "off"),
    ("Sensor 1 translation", "Sensor 1 translation", "Option to enable Sensor1_T input port", "toggle", "off"),
    ("Sensor 1 rotation", "Sensor 1 rotation", "Option to enable Sensor1_R input port", "toggle", "off"),
    ("Sensor 2 translation", "Sensor 2 translation", "Option to enable Sensor2_T input port", "toggle", "off"),
    ("Sensor 2 rotation", "Sensor 2 rotation", "Option to enable Sensor2_R input port", "toggle", "off"),
    ("Sensor 3 translation", "Sensor 3 translation", "Option to enable Sensor3_T input port", "toggle", "off"),
    ("Sensor 3 rotation", "Sensor 3 rotation", "Option to enable Sensor3_R input port", "toggle", "off"),
    ("Sensor 4 translation", "Sensor 4 translation", "Option to enable Sensor4_T input port", "toggle", "off"),
    ("Sensor 4 rotation", "Sensor 4 rotation", "Option to enable Sensor4_R input port", "toggle", "off"),
    ("Solar array 1 translation", "Solar array 1 translation", "Option to enable SolarArray1_T input port", "toggle", "off"),
    ("Solar array 1 rotation", "Solar array 1 rotation", "Option to enable SolarArray1_R input port", "toggle", "off"),
    ("Solar array 1.1 translation", "Solar array 1.1 translation", "Option to enable SolarArray1_1_T input port", "toggle", "off"),
    ("Solar array 1.1 rotation", "Solar array 1.1 rotation", "Option to enable SolarArray1_1_R input port", "toggle", "off"),
    ("Solar array 1.1.1 translation", "Solar array 1.1.1 translation", "Option to enable SolarArray1_1_1_T input port", "toggle", "off"),
    ("Solar array 1.1.1 rotation", "Solar array 1.1.1 rotation", "Option to enable SolarArray1_1_1_R input port", "toggle", "off"),
    ("Solar array 1.1.1.1 translation", "Solar array 1.1.1.1 translation", "Option to enable SolarArray1_1_1_1_T input port", "toggle", "off"),
    ("Solar array 1.1.1.1 rotation", "Solar array 1.1.1.1 rotation", "Option to enable SolarArray1_1_1_1_R input port", "toggle", "off"),
    ("Solar array 1.1.1.1.1 translation", "Solar array 1.1.1.1.1 translation", "Option to enable SolarArray1_1_1_1_1_T input port", "toggle", "off"),
    ("Solar array 1.1.1.1.1 rotation", "Solar array 1.1.1.1.1 rotation", "Option to enable SolarArray1_1_1_1_1_R input port", "toggle", "off"),
    ("Solar array 2 translation", "Solar array 2 translation", "Option to enable SolarArray2_T input port", "toggle", "off"),
    ("Solar array 2 rotation", "Solar array 2 rotation", "Option to enable SolarArray2_R input port", "toggle", "off"),
    ("Solar array 2.2 translation", "Solar array 2.2 translation", "Option to enable SolarArray2_2_T input port", "toggle", "off"),
    ("Solar array 2.2 rotation", "Solar array 2.2 rotation", "Option to enable SolarArray2_2_R input port", "toggle", "off"),
    ("Solar array 2.2.2 translation", "Solar array 2.2.2 translation", "Option to enable SolarArray2_2_2_T input port", "toggle", "off"),
    ("Solar array 2.2.2 rotation", "Solar array 2.2.2 rotation", "Option to enable SolarArray2_2_2_R input port", "toggle", "off"),
    ("Solar array 2.2.2.2 translation", "Solar array 2.2.2.2 translation", "Option to enable SolarArray2_2_2_2_T input port", "toggle", "off"),
    ("Solar array 2.2.2.2 rotation", "Solar array 2.2.2.2 rotation", "Option to enable SolarArray2_2_2_2_R input port", "toggle", "off"),
    ("Solar array 2.2.2.2.2 translation", "Solar array 2.2.2.2.2 translation", "Option to enable SolarArray2_2_2_2_2_T input port", "toggle", "off"),
    ("Solar array 2.2.2.2.2 rotation", "Solar array 2.2.2.2.2 rotation", "Option to enable SolarArray2_2_2_2_2_R input port", "toggle", "off"),
    ("Thruster translation", "Thruster translation", "Option to enable Thruster_T input port", "toggle", "off"),
    ("Thruster rotation", "Thruster rotation", "Option to enable Thruster_R input port", "toggle", "off"),
    ("Select input coordinate frame", "Select input coordinate frame", "Input coordinate frame", "choice", "NED"),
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
    # Antenna 1 translation：开关量，if/else 分支
    _v = _get(values, "Antenna 1 translation")
    if _v is None:
        parts.append("Option to enable Antenna1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna1_T input port = on")
    else:
        parts.append("Option to enable Antenna1_T input port = off")
    # Antenna 1 rotation：开关量，if/else 分支
    _v = _get(values, "Antenna 1 rotation")
    if _v is None:
        parts.append("Option to enable Antenna1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna1_R input port = on")
    else:
        parts.append("Option to enable Antenna1_R input port = off")
    # Antenna 2 translation：开关量，if/else 分支
    _v = _get(values, "Antenna 2 translation")
    if _v is None:
        parts.append("Option to enable Antenna2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna2_T input port = on")
    else:
        parts.append("Option to enable Antenna2_T input port = off")
    # Antenna 2 rotation：开关量，if/else 分支
    _v = _get(values, "Antenna 2 rotation")
    if _v is None:
        parts.append("Option to enable Antenna2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna2_R input port = on")
    else:
        parts.append("Option to enable Antenna2_R input port = off")
    # Antenna 3 translation：开关量，if/else 分支
    _v = _get(values, "Antenna 3 translation")
    if _v is None:
        parts.append("Option to enable Antenna3_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna3_T input port = on")
    else:
        parts.append("Option to enable Antenna3_T input port = off")
    # Antenna 3 rotation：开关量，if/else 分支
    _v = _get(values, "Antenna 3 rotation")
    if _v is None:
        parts.append("Option to enable Antenna3_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna3_R input port = on")
    else:
        parts.append("Option to enable Antenna3_R input port = off")
    # Antenna 4 translation：开关量，if/else 分支
    _v = _get(values, "Antenna 4 translation")
    if _v is None:
        parts.append("Option to enable Antenna4_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna4_T input port = on")
    else:
        parts.append("Option to enable Antenna4_T input port = off")
    # Antenna 4 rotation：开关量，if/else 分支
    _v = _get(values, "Antenna 4 rotation")
    if _v is None:
        parts.append("Option to enable Antenna4_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Antenna4_R input port = on")
    else:
        parts.append("Option to enable Antenna4_R input port = off")
    # Sensor 1 translation：开关量，if/else 分支
    _v = _get(values, "Sensor 1 translation")
    if _v is None:
        parts.append("Option to enable Sensor1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor1_T input port = on")
    else:
        parts.append("Option to enable Sensor1_T input port = off")
    # Sensor 1 rotation：开关量，if/else 分支
    _v = _get(values, "Sensor 1 rotation")
    if _v is None:
        parts.append("Option to enable Sensor1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor1_R input port = on")
    else:
        parts.append("Option to enable Sensor1_R input port = off")
    # Sensor 2 translation：开关量，if/else 分支
    _v = _get(values, "Sensor 2 translation")
    if _v is None:
        parts.append("Option to enable Sensor2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor2_T input port = on")
    else:
        parts.append("Option to enable Sensor2_T input port = off")
    # Sensor 2 rotation：开关量，if/else 分支
    _v = _get(values, "Sensor 2 rotation")
    if _v is None:
        parts.append("Option to enable Sensor2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor2_R input port = on")
    else:
        parts.append("Option to enable Sensor2_R input port = off")
    # Sensor 3 translation：开关量，if/else 分支
    _v = _get(values, "Sensor 3 translation")
    if _v is None:
        parts.append("Option to enable Sensor3_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor3_T input port = on")
    else:
        parts.append("Option to enable Sensor3_T input port = off")
    # Sensor 3 rotation：开关量，if/else 分支
    _v = _get(values, "Sensor 3 rotation")
    if _v is None:
        parts.append("Option to enable Sensor3_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor3_R input port = on")
    else:
        parts.append("Option to enable Sensor3_R input port = off")
    # Sensor 4 translation：开关量，if/else 分支
    _v = _get(values, "Sensor 4 translation")
    if _v is None:
        parts.append("Option to enable Sensor4_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor4_T input port = on")
    else:
        parts.append("Option to enable Sensor4_T input port = off")
    # Sensor 4 rotation：开关量，if/else 分支
    _v = _get(values, "Sensor 4 rotation")
    if _v is None:
        parts.append("Option to enable Sensor4_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Sensor4_R input port = on")
    else:
        parts.append("Option to enable Sensor4_R input port = off")
    # Solar array 1 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 1 translation")
    if _v is None:
        parts.append("Option to enable SolarArray1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_T input port = on")
    else:
        parts.append("Option to enable SolarArray1_T input port = off")
    # Solar array 1 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 1 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_R input port = on")
    else:
        parts.append("Option to enable SolarArray1_R input port = off")
    # Solar array 1.1 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1 translation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_T input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_T input port = off")
    # Solar array 1.1 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_R input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_R input port = off")
    # Solar array 1.1.1 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1.1 translation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_1_T input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_1_T input port = off")
    # Solar array 1.1.1 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1.1 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_1_R input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_1_R input port = off")
    # Solar array 1.1.1.1 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1.1.1 translation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_1_1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_1_1_T input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_1_1_T input port = off")
    # Solar array 1.1.1.1 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1.1.1 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_1_1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_1_1_R input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_1_1_R input port = off")
    # Solar array 1.1.1.1.1 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1.1.1.1 translation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_1_1_1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_1_1_1_T input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_1_1_1_T input port = off")
    # Solar array 1.1.1.1.1 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 1.1.1.1.1 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray1_1_1_1_1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray1_1_1_1_1_R input port = on")
    else:
        parts.append("Option to enable SolarArray1_1_1_1_1_R input port = off")
    # Solar array 2 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 2 translation")
    if _v is None:
        parts.append("Option to enable SolarArray2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_T input port = on")
    else:
        parts.append("Option to enable SolarArray2_T input port = off")
    # Solar array 2 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 2 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_R input port = on")
    else:
        parts.append("Option to enable SolarArray2_R input port = off")
    # Solar array 2.2 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2 translation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_T input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_T input port = off")
    # Solar array 2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_R input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_R input port = off")
    # Solar array 2.2.2 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2.2 translation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_2_T input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_2_T input port = off")
    # Solar array 2.2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2.2 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_2_R input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_2_R input port = off")
    # Solar array 2.2.2.2 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2.2.2 translation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_2_2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_2_2_T input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_2_2_T input port = off")
    # Solar array 2.2.2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2.2.2 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_2_2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_2_2_R input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_2_2_R input port = off")
    # Solar array 2.2.2.2.2 translation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2.2.2.2 translation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_2_2_2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_2_2_2_T input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_2_2_2_T input port = off")
    # Solar array 2.2.2.2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Solar array 2.2.2.2.2 rotation")
    if _v is None:
        parts.append("Option to enable SolarArray2_2_2_2_2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable SolarArray2_2_2_2_2_R input port = on")
    else:
        parts.append("Option to enable SolarArray2_2_2_2_2_R input port = off")
    # Thruster translation：开关量，if/else 分支
    _v = _get(values, "Thruster translation")
    if _v is None:
        parts.append("Option to enable Thruster_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Thruster_T input port = on")
    else:
        parts.append("Option to enable Thruster_T input port = off")
    # Thruster rotation：开关量，if/else 分支
    _v = _get(values, "Thruster rotation")
    if _v is None:
        parts.append("Option to enable Thruster_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Thruster_R input port = on")
    else:
        parts.append("Option to enable Thruster_R input port = off")
    # Select input coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Select input coordinate frame")
    if _v is None:
        parts.append("Input coordinate frame = NED")
    elif _same(_v, "NED"):
        parts.append("Input coordinate frame = NED")
    elif _same(_v, "Fixed-frame"):
        parts.append("Input coordinate frame = Fixed-frame")
    elif _same(_v, "ICRF"):
        parts.append("Input coordinate frame = ICRF")
    else:
        parts.append("Input coordinate frame = " + _one(_v))

