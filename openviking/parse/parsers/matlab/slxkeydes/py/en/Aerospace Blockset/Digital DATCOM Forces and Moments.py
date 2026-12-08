# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Aerodynamics/Digital_DATCOM_Forces_and_Moments.md
"""块描述：Digital DATCOM Forces and Moments（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Digital DATCOM Forces and Moments"
TITLE = "Digital DATCOM Forces and Moments"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Aerodynamics/Digital_DATCOM_Forces_and_Moments.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute aerodynamic forces and moments using Digital DATCOM static and dynamic stability derivatives"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Digital DATCOM Forces and Moments block computes the aerodynamic forces and moments about the center of gravity using aerodynamic coefficients from Digital DATCOM."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Angle of attack scalar"),
    ("Port_2", "input", "Sideslip angle scalar"),
    ("Port_3", "input", "Mach number scalar"),
    ("Port_4", "input", "Altitude scalar"),
    ("Port_5", "input", "Dynamic pressure scalar"),
    ("Port_6", "input", "Velocity three-element vector"),
    ("Port_7", "input", "Angle of attack rate scalar"),
    ("Port_8", "input", "Body angular rates three-element vector"),
    ("Port_9", "input", "Ground height scalar"),
    ("Port_10", "input", "Control surface deflection scalar"),
    ("Port_1", "output", "Aerodynamic forces at the center of gravity three-element vector"),
    ("Port_2", "output", "Aerodynamic moments at the center of gravity three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Units Metric", "choice", "(MKS)"),
    ("Digital DATCOM structure", "Digital DATCOM structure", "Digital", "value", None),
    ("Force axes", "Force axes", "Coordinate system for aerodynamic force", "choice", "Body"),
    ("Interpolation method", "Interpolation method", "Interpolation method", "choice", "None - flat"),
    ("Extrapolation method", "Extrapolation method", "Extrapolation method", "choice", "None - clip"),
    ("Process out-of-range input", "Process out-of-range input", "Handle out-of-range input Clip to", "choice", "Range"),
    ("Action for out-of-range input", "Action for out-of-range input", "Out-of-range block behavior", "choice", "None"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Units Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("Units Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("Units Metric = English (Velocity in kts)")
    else:
        parts.append("Units Metric = " + _one(_v))
    # Digital DATCOM structure：要填值或数据，取实例值或占位符
    _v = _get(values, "Digital DATCOM structure")
    if _v not in (None, ''):
        parts.append("Digital = " + _one(_v))
    # Force axes：选择量，按文档取值分支
    _v = _get(values, "Force axes")
    if _v is None:
        parts.append("Coordinate system for aerodynamic force = Body")
    elif _same(_v, "Body"):
        parts.append("Coordinate system for aerodynamic force = Body")
    elif _same(_v, "Wind"):
        parts.append("Coordinate system for aerodynamic force = Wind")
    else:
        parts.append("Coordinate system for aerodynamic force = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Interpolation method = None - flat")
    elif _same(_v, "None - flat"):
        parts.append("Interpolation method = None - flat")
    elif _same(_v, "Linear"):
        parts.append("Interpolation method = Linear")
    else:
        parts.append("Interpolation method = " + _one(_v))
    # Extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("Extrapolation method = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("Extrapolation method = None - clip")
    elif _same(_v, "Linear"):
        parts.append("Extrapolation method = Linear")
    else:
        parts.append("Extrapolation method = " + _one(_v))
    # Process out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Process out-of-range input")
    if _v is None:
        parts.append("Handle out-of-range input Clip to = Range")
    elif _same(_v, "Range"):
        parts.append("Handle out-of-range input Clip to = Range")
    elif _same(_v, "Linear Extrapolation"):
        parts.append("Handle out-of-range input Clip to = Linear Extrapolation")
    else:
        parts.append("Handle out-of-range input Clip to = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "None"):
        parts.append("Out-of-range block behavior = None")
    elif _same(_v, "Warning"):
        parts.append("Out-of-range block behavior = Warning")
    elif _same(_v, "Error"):
        parts.append("Out-of-range block behavior = Error")
    else:
        parts.append("Out-of-range block behavior = " + _one(_v))

