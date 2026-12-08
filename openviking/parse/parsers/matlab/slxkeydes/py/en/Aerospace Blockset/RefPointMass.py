# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Equations of Motion/Point Mass/Fixed_Wing_Point_Mass.md
"""块描述：RefPointMass（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RefPointMass"
TITLE = "Fixed-Wing Point Mass"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/Point Mass/Fixed_Wing_Point_Mass.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Integrate fourth- or sixth-order point mass equations of motion in coordinated flight"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Fixed-Wing Point Mass block integrates fourth- or sixth-order point mass equations of motion in coordinated flight."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Lift", "input", "Lift scalar"),
    ("Drag", "input", "Drag scalar"),
    ("Weight", "input", "Weight scalar"),
    ("Thrust", "input", "Thrust scalar"),
    ("ɣ a", "input", "Flight path angle relative to the air mass scalar"),
    ("μ", "input", "Bank angle scalar"),
    ("ɑ", "input", "Angle of attack scalar"),
    ("V wind", "input", "Wind vector three-element vector"),
    ("V", "output", "Airspeed scalar"),
    ("G", "output", "Ground speed projection scalar"),
    ("V a", "output", "Velocity vector relative to air mass three-element vector"),
    ("V e", "output", "Velocity vector relative to Earth with [North East Down] orientation three-element vector"),
    ("V ENU", "output", "Velocity vector relative to Earth three-element vector"),
    ("X e", "output", "Position vector relative to Earth three-element vector"),
    ("X ENU", "output", "Position vector relative to Earth three-element vector"),
    ("γ a", "output", "Flight path angle relative to air mass scalar"),
    ("γ", "output", "Flight path angle relative to Earth scalar"),
    ("χ a", "output", "Heading angle relative to air mass scalar"),
    ("χ", "output", "Heading angle relative to Earth scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Units Metric", "choice", "(MKS)"),
    ("Reference frame orientation", "Reference frame orientation", "Reference frames", "choice", "[North East Down]"),
    ("Degrees of freedom", "Degrees of freedom", "Degrees of freedom 6th Order", "choice", "(Coordinated Flight)"),
    ("Initial crossrange", "Initial crossrange", "Initial East", "value", "(Earth) crossrange location 0"),
    ("Initial downrange", "Initial downrange", "Initial North", "value", "(Earth) downrange 0"),
    ("Initial altitude", "Initial altitude", "Initial altitude", "value", "0"),
    ("Initial airspeed", "Initial airspeed", "Initial airspeed", "value", "50"),
    ("Initial flight path angle", "Initial flight path angle", "Initial flight path angle", "value", "0"),
    ("Initial heading angle", "Initial heading angle", "Initial heading angle", "value", "0"),
    ("Mass", "Mass", "Point mass", "value", "10"),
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
    elif _same(_v, "English (velocity in ft/s)"):
        parts.append("Units Metric = English (velocity in ft/s)")
    elif _same(_v, "English (velocity in kts)"):
        parts.append("Units Metric = English (velocity in kts)")
    else:
        parts.append("Units Metric = " + _one(_v))
    # Reference frame orientation：选择量，按文档取值分支
    _v = _get(values, "Reference frame orientation")
    if _v is None:
        parts.append("Reference frames = [North East Down]")
    elif _same(_v, "[North East Down]"):
        parts.append("Reference frames = [North East Down]")
    elif _same(_v, "[East North Up]"):
        parts.append("Reference frames = [East North Up]")
    else:
        parts.append("Reference frames = " + _one(_v))
    # Degrees of freedom：选择量，按文档取值分支
    _v = _get(values, "Degrees of freedom")
    if _v is None:
        parts.append("Degrees of freedom 6th Order = (Coordinated Flight)")
    elif _same(_v, "(Coordinated Flight)"):
        parts.append("Degrees of freedom 6th Order = (Coordinated Flight)")
    elif _same(_v, "4th Order (Longitudinal)"):
        parts.append("Degrees of freedom 6th Order = 4th Order (Longitudinal)")
    else:
        parts.append("Degrees of freedom 6th Order = " + _one(_v))
    # Initial crossrange：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial crossrange")
    if _v in (None, ''):
        parts.append("Initial East = (Earth) crossrange location 0")
    else:
        parts.append("Initial East = " + _one(_v))
    # Initial downrange：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial downrange")
    if _v in (None, ''):
        parts.append("Initial North = (Earth) downrange 0")
    else:
        parts.append("Initial North = " + _one(_v))
    # Initial altitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial altitude")
    if _v in (None, ''):
        parts.append("Initial altitude = 0")
    else:
        parts.append("Initial altitude = " + _one(_v))
    # Initial airspeed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial airspeed")
    if _v in (None, ''):
        parts.append("Initial airspeed = 50")
    else:
        parts.append("Initial airspeed = " + _one(_v))
    # Initial flight path angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial flight path angle")
    if _v in (None, ''):
        parts.append("Initial flight path angle = 0")
    else:
        parts.append("Initial flight path angle = " + _one(_v))
    # Initial heading angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial heading angle")
    if _v in (None, ''):
        parts.append("Initial heading angle = 0")
    else:
        parts.append("Initial heading angle = " + _one(_v))
    # Mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass")
    if _v in (None, ''):
        parts.append("Point mass = 10")
    else:
        parts.append("Point mass = " + _one(_v))

