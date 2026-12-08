# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Geographic_Pointing.md
"""块描述：Attitude Profile（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Attitude Profile"
TITLE = "Attitude Profile (Geographic Pointing)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Geographic_Pointing.md",
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Nadir_Pointing.md",
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Sun_Tracking.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Calculate shortest quaternion rotation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Attitude Profile blocks calculate the shortest quaternion rotation that aligns the primary alignment vector with the primary constraint vector. A quaternion is defined using the scalar-first convention."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Velocity state vector position 3-element vector"),
    ("V", "input", "Velocity state vector 3-element vector"),
    ("q", "input", "Spacecraft attitude 4-element vector"),
    ("t utc", "input", "Current data or time scalar"),
    ("μ l", "input", "Geodetic latitude and longitude 2-element vector"),
    ("h", "input", "Altitude scalar"),
    ("A1 b", "input", "Primary alignment vector 3-element vector"),
    ("A2 b", "input", "Secondary alignment vector 3-element vector"),
    ("C1 lvlh", "input", "Primary constraint vector 3-element vector"),
    ("C2 lvlh", "input", "Secondary constraint 3-element vector"),
    ("q tgt b", "output", "Quaternion rotation 4-element vector (scalar first)"),
    ("q new", "output", "Updated spacecraft attitude 4-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output rotation from current to updated attitude", "Output rotation from current to updated attitude", "Output rotation", "toggle", "on"),
    ("Output attitude", "Output attitude", "Output updated attitude", "toggle", "off"),
    ("Port coordinate frame", "Port coordinate frame", "Coordinate frame for position, velocity, and attitude ports", "choice", "ICRF"),
    ("Pointing mode", "Pointing mode", "Primary vector alignment pointing mode", "choice", "Point at nadir"),
    ("Allow pointing mode change during run", "Allow pointing mode change during run", "Allow pointing mode change during run", "toggle", "off"),
    ("Celestial target", "Celestial target", "Celestial body", "value", "Sun"),
    ("Primary alignment (body-frame)", "Primary alignment (body-frame)", "Primary alignment vector", "choice", "Dialog"),
    ("Secondary alignment (body-frame)", "Secondary alignment (body-frame)", "Secondary alignment vector", "choice", "Dialog"),
    ("Constraint coordinate frame, CCF", "Constraint coordinate frame, CCF", "Constraint coordinate frame", "choice", "ICRF"),
    ("Primary constraint (CCF)", "Primary constraint (CCF)", "Primary constraint", "choice", "Dialog"),
    ("Secondary constraint (CCF)", "Secondary constraint (CCF)", "Secondary constraint", "choice", "Dialog"),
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
    # Output rotation from current to updated attitude：开关量，if/else 分支
    _v = _get(values, "Output rotation from current to updated attitude")
    if _v is None:
        parts.append("Output rotation = on")
    elif _on(_v):
        parts.append("Output rotation = on")
    else:
        parts.append("Output rotation = off")
    # Output attitude：开关量，if/else 分支
    _v = _get(values, "Output attitude")
    if _v is None:
        parts.append("Output updated attitude = off")
    elif _on(_v):
        parts.append("Output updated attitude = on")
    else:
        parts.append("Output updated attitude = off")
    # Port coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Port coordinate frame")
    if _v is None:
        parts.append("Coordinate frame for position, velocity, and attitude ports = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Coordinate frame for position, velocity, and attitude ports = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Coordinate frame for position, velocity, and attitude ports = Fixed-frame")
    else:
        parts.append("Coordinate frame for position, velocity, and attitude ports = " + _one(_v))
    # Pointing mode：选择量，按文档取值分支
    _v = _get(values, "Pointing mode")
    if _v is None:
        parts.append("Primary vector alignment pointing mode = Point at nadir")
    elif _same(_v, "Point at nadir"):
        parts.append("Primary vector alignment pointing mode = Point at nadir")
    elif _same(_v, "Point at celestial body"):
        parts.append("Primary vector alignment pointing mode = Point at celestial body")
    elif _same(_v, "Point at LatLonAlt"):
        parts.append("Primary vector alignment pointing mode = Point at LatLonAlt")
    elif _same(_v, "Custom"):
        parts.append("Primary vector alignment pointing mode = Custom")
    else:
        parts.append("Primary vector alignment pointing mode = " + _one(_v))
    # Allow pointing mode change during run：开关量，if/else 分支
    _v = _get(values, "Allow pointing mode change during run")
    if _v is None:
        parts.append("Allow pointing mode change during run = off")
    elif _on(_v):
        parts.append("Allow pointing mode change during run = on")
    else:
        parts.append("Allow pointing mode change during run = off")
    # Celestial target：要填值或数据，取实例值或占位符
    _v = _get(values, "Celestial target")
    if _v in (None, ''):
        parts.append("Celestial body = Sun")
    else:
        parts.append("Celestial body = " + _one(_v))
    # Primary alignment (body-frame)：选择量，按文档取值分支
    _v = _get(values, "Primary alignment (body-frame)")
    if _v is None:
        parts.append("Primary alignment vector = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Primary alignment vector = Dialog")
    elif _same(_v, "Port"):
        parts.append("Primary alignment vector = Port")
    else:
        parts.append("Primary alignment vector = " + _one(_v))
    # Secondary alignment (body-frame)：选择量，按文档取值分支
    _v = _get(values, "Secondary alignment (body-frame)")
    if _v is None:
        parts.append("Secondary alignment vector = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Secondary alignment vector = Dialog")
    elif _same(_v, "Port"):
        parts.append("Secondary alignment vector = Port")
    else:
        parts.append("Secondary alignment vector = " + _one(_v))
    # Constraint coordinate frame, CCF：选择量，按文档取值分支
    _v = _get(values, "Constraint coordinate frame, CCF")
    if _v is None:
        parts.append("Constraint coordinate frame = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("Constraint coordinate frame = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("Constraint coordinate frame = Fixed-frame")
    elif _same(_v, "LVLH"):
        parts.append("Constraint coordinate frame = LVLH")
    elif _same(_v, "NED"):
        parts.append("Constraint coordinate frame = NED")
    elif _same(_v, "Body-fixed"):
        parts.append("Constraint coordinate frame = Body-fixed")
    else:
        parts.append("Constraint coordinate frame = " + _one(_v))
    # Primary constraint (CCF)：选择量，按文档取值分支
    _v = _get(values, "Primary constraint (CCF)")
    if _v is None:
        parts.append("Primary constraint = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Primary constraint = Dialog")
    elif _same(_v, "Port"):
        parts.append("Primary constraint = Port")
    else:
        parts.append("Primary constraint = " + _one(_v))
    # Secondary constraint (CCF)：选择量，按文档取值分支
    _v = _get(values, "Secondary constraint (CCF)")
    if _v is None:
        parts.append("Secondary constraint = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Secondary constraint = Dialog")
    elif _same(_v, "Port"):
        parts.append("Secondary constraint = Port")
    else:
        parts.append("Secondary constraint = " + _one(_v))

