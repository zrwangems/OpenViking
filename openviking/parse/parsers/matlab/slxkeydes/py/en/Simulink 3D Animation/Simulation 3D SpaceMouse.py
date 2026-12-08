# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink 3D Animation/Simulation 3D/Hardware Interface/Simulation_3D_SpaceMouse.md
"""块描述：Simulation 3D SpaceMouse（Simulink 3D Animation，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D SpaceMouse"
TITLE = "Simulation 3D SpaceMouse"
TOOLBOX = "Simulink 3D Animation"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink 3D Animation/Simulation 3D/Hardware Interface/Simulation_3D_SpaceMouse.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Process input from space mouse device"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "A space mouse is a device similar to a joystick in purpose, but it also provides movement control with six degrees of freedom. This block reads the status of the space mouse and provides some commonly used transformations of the input."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "output", "Status of object translation 1 or true | 0 or false"),
    ("Rotation", "output", "Status of object rotation 1 or true | 0 or false"),
    ("Buttons", "output", "Status of button 1 or true | 0 or false"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port", "Port", "Serial port where mouse is connected", "value", "COM1"),
    ("Output type", "Output type", "Type of output", "choice", "Speed"),
    ("Dominant mode", "Dominant mode", "Option to accept only prevailing movement and rotation", "toggle", "off"),
    ("Disable position movement", "Disable position movement", "Option to fix rotations at initial values", "toggle", "off"),
    ("Disable rotation movement", "Disable rotation movement", "Option to fix positions at initial values", "toggle", "off"),
    ("Normalize output angle", "Normalize output angle", "Option to determine whether rotation angles should wrap in full circle", "toggle", "off"),
    ("Limit position", "Limit position", "Option to limit position of mouse", "toggle", "off"),
    ("Position sensitivity", "Position sensitivity", "Mouse sensitivity for translations 0.0001", "value", None),
    ("Rotation sensitivity", "Rotation sensitivity", "Mouse sensitivity for rotations 0.00001", "value", None),
    ("Initial position", "Initial position", "Initial condition for translations [0 0 0]", "value", None),
    ("Initial rotation", "Initial rotation", "Initial condition for rotations [0 0 0]", "value", None),
    ("Lower position limit", "Lower position limit", "Lower limit of mouse [-100 -100 -100]", "value", None),
    ("Upper position limit", "Upper position limit", "Upper limit of mouse [100 100 100]", "value", None),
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
    # Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Port")
    if _v in (None, ''):
        parts.append("Serial port where mouse is connected = COM1")
    else:
        parts.append("Serial port where mouse is connected = " + _one(_v))
    # Output type：选择量，按文档取值分支
    _v = _get(values, "Output type")
    if _v is None:
        parts.append("Type of output = Speed")
    elif _same(_v, "Speed"):
        parts.append("Type of output = Speed")
    elif _same(_v, "Position"):
        parts.append("Type of output = Position")
    elif _same(_v, "Viewpoint coordinates"):
        parts.append("Type of output = Viewpoint coordinates")
    else:
        parts.append("Type of output = " + _one(_v))
    # Dominant mode：开关量，if/else 分支
    _v = _get(values, "Dominant mode")
    if _v is None:
        parts.append("Option to accept only prevailing movement and rotation = off")
    elif _on(_v):
        parts.append("Option to accept only prevailing movement and rotation = on")
    else:
        parts.append("Option to accept only prevailing movement and rotation = off")
    # Disable position movement：开关量，if/else 分支
    _v = _get(values, "Disable position movement")
    if _v is None:
        parts.append("Option to fix rotations at initial values = off")
    elif _on(_v):
        parts.append("Option to fix rotations at initial values = on")
    else:
        parts.append("Option to fix rotations at initial values = off")
    # Disable rotation movement：开关量，if/else 分支
    _v = _get(values, "Disable rotation movement")
    if _v is None:
        parts.append("Option to fix positions at initial values = off")
    elif _on(_v):
        parts.append("Option to fix positions at initial values = on")
    else:
        parts.append("Option to fix positions at initial values = off")
    # Normalize output angle：开关量，if/else 分支
    _v = _get(values, "Normalize output angle")
    if _v is None:
        parts.append("Option to determine whether rotation angles should wrap in full circle = off")
    elif _on(_v):
        parts.append("Option to determine whether rotation angles should wrap in full circle = on")
    else:
        parts.append("Option to determine whether rotation angles should wrap in full circle = off")
    # Limit position：开关量，if/else 分支
    _v = _get(values, "Limit position")
    if _v is None:
        parts.append("Option to limit position of mouse = off")
    elif _on(_v):
        parts.append("Option to limit position of mouse = on")
    else:
        parts.append("Option to limit position of mouse = off")
    # Position sensitivity：要填值或数据，取实例值或占位符
    _v = _get(values, "Position sensitivity")
    if _v not in (None, ''):
        parts.append("Mouse sensitivity for translations 0.0001 = " + _one(_v))
    # Rotation sensitivity：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation sensitivity")
    if _v not in (None, ''):
        parts.append("Mouse sensitivity for rotations 0.00001 = " + _one(_v))
    # Initial position：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position")
    if _v not in (None, ''):
        parts.append("Initial condition for translations [0 0 0] = " + _one(_v))
    # Initial rotation：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation")
    if _v not in (None, ''):
        parts.append("Initial condition for rotations [0 0 0] = " + _one(_v))
    # Lower position limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower position limit")
    if _v not in (None, ''):
        parts.append("Lower limit of mouse [-100 -100 -100] = " + _one(_v))
    # Upper position limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper position limit")
    if _v not in (None, ''):
        parts.append("Upper limit of mouse [100 100 100] = " + _one(_v))

