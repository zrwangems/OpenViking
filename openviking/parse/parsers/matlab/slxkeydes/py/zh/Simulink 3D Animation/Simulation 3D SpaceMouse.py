# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink 3D Animation/Simulation 3D/Hardware Interface/Simulation_3D_SpaceMouse.md
"""块描述：Simulation 3D SpaceMouse（Simulink 3D Animation，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D SpaceMouse"
TITLE = "Simulation 3D SpaceMouse"
TOOLBOX = "Simulink 3D Animation"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink 3D Animation/Simulation 3D/Hardware Interface/Simulation_3D_SpaceMouse.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "处理来自空间鼠标设备的输入"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "空间鼠标是一种用途类似于操纵杆的设备，但它还提供六自由度的运动控制。此模块读取空间鼠标的状态，并提供输入的一些常用变换。Simulation 3D Space Mouse 模块支持由 3Dconnexion（https://www.3dconnexion.com）制造的当前型号的 3D 导航设备。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "output", "对象平移的状态 1 or true | 0 or false"),
    ("Rotation", "output", "对象旋转的状态 1 or true | 0 or false"),
    ("Buttons", "output", "按钮的状态 1 or true | 0 or false"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port", "Port", "鼠标连接的串行端口", "value", "COM1"),
    ("Output type", "Output type", "输出类型", "choice", "Speed"),
    ("Dominant mode", "Dominant mode", "用于仅接受主要运动和旋转的选项", "toggle", "off"),
    ("Disable position movement", "Disable position movement", "用于将旋转固定为初始值的选项", "toggle", "off"),
    ("Disable rotation movement", "Disable rotation movement", "用于将位置固定为初始值的选项", "toggle", "off"),
    ("Normalize output angle", "Normalize output angle", "用于确定旋转角度是否应按整圆环绕的选项", "toggle", "off"),
    ("Limit position", "Limit position", "用于限制鼠标位置的选项", "toggle", "off"),
    ("Position sensitivity", "Position sensitivity", "平移的鼠标灵敏度 0.0001", "value", None),
    ("Rotation sensitivity", "Rotation sensitivity", "旋转的鼠标灵敏度 0.00001", "value", None),
    ("Initial position", "Initial position", "平移的初始条件 [0 0 0]", "value", None),
    ("Initial rotation", "Initial rotation", "旋转的初始条件 [0 0 0]", "value", None),
    ("Lower position limit", "Lower position limit", "鼠标的下限 [-100 -100 -100]", "value", None),
    ("Upper position limit", "Upper position limit", "鼠标的上限 [100 100 100]", "value", None),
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
        parts.append("鼠标连接的串行端口 = COM1")
    else:
        parts.append("鼠标连接的串行端口 = " + _one(_v))
    # Output type：选择量，按文档取值分支
    _v = _get(values, "Output type")
    if _v is None:
        parts.append("输出类型 = Speed")
    elif _same(_v, "Speed"):
        parts.append("输出类型 = Speed")
    elif _same(_v, "Position"):
        parts.append("输出类型 = Position")
    elif _same(_v, "Viewpoint coordinates"):
        parts.append("输出类型 = Viewpoint coordinates")
    else:
        parts.append("输出类型 = " + _one(_v))
    # Dominant mode：开关量，if/else 分支
    _v = _get(values, "Dominant mode")
    if _v is None:
        parts.append("用于仅接受主要运动和旋转的选项 = 关")
    elif _on(_v):
        parts.append("用于仅接受主要运动和旋转的选项 = 开")
    else:
        parts.append("用于仅接受主要运动和旋转的选项 = 关")
    # Disable position movement：开关量，if/else 分支
    _v = _get(values, "Disable position movement")
    if _v is None:
        parts.append("用于将旋转固定为初始值的选项 = 关")
    elif _on(_v):
        parts.append("用于将旋转固定为初始值的选项 = 开")
    else:
        parts.append("用于将旋转固定为初始值的选项 = 关")
    # Disable rotation movement：开关量，if/else 分支
    _v = _get(values, "Disable rotation movement")
    if _v is None:
        parts.append("用于将位置固定为初始值的选项 = 关")
    elif _on(_v):
        parts.append("用于将位置固定为初始值的选项 = 开")
    else:
        parts.append("用于将位置固定为初始值的选项 = 关")
    # Normalize output angle：开关量，if/else 分支
    _v = _get(values, "Normalize output angle")
    if _v is None:
        parts.append("用于确定旋转角度是否应按整圆环绕的选项 = 关")
    elif _on(_v):
        parts.append("用于确定旋转角度是否应按整圆环绕的选项 = 开")
    else:
        parts.append("用于确定旋转角度是否应按整圆环绕的选项 = 关")
    # Limit position：开关量，if/else 分支
    _v = _get(values, "Limit position")
    if _v is None:
        parts.append("用于限制鼠标位置的选项 = 关")
    elif _on(_v):
        parts.append("用于限制鼠标位置的选项 = 开")
    else:
        parts.append("用于限制鼠标位置的选项 = 关")
    # Position sensitivity：要填值或数据，取实例值或占位符
    _v = _get(values, "Position sensitivity")
    if _v not in (None, ''):
        parts.append("平移的鼠标灵敏度 0.0001 = " + _one(_v))
    # Rotation sensitivity：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation sensitivity")
    if _v not in (None, ''):
        parts.append("旋转的鼠标灵敏度 0.00001 = " + _one(_v))
    # Initial position：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position")
    if _v not in (None, ''):
        parts.append("平移的初始条件 [0 0 0] = " + _one(_v))
    # Initial rotation：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation")
    if _v not in (None, ''):
        parts.append("旋转的初始条件 [0 0 0] = " + _one(_v))
    # Lower position limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower position limit")
    if _v not in (None, ''):
        parts.append("鼠标的下限 [-100 -100 -100] = " + _one(_v))
    # Upper position limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper position limit")
    if _v not in (None, ''):
        parts.append("鼠标的上限 [100 100 100] = " + _one(_v))

