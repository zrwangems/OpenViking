# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Equations of Motion/Point Mass/Fixed_Wing_Point_Mass.md
"""块描述：RefPointMass（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RefPointMass"
TITLE = "Fixed-Wing Point Mass"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/Point Mass/Fixed_Wing_Point_Mass.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在协调飞行中积分四阶或六阶质点运动方程"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Fixed-Wing Point Mass 模块在协调飞行中积分四阶或六阶质点运动方程。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Lift", "input", "升力 scalar"),
    ("Drag", "input", "阻力 scalar"),
    ("Weight", "input", "重力 scalar"),
    ("Thrust", "input", "推力 scalar"),
    ("ɣ a", "input", "相对于气团的航迹角 scalar"),
    ("μ", "input", "滚转角 scalar"),
    ("ɑ", "input", "迎角 scalar"),
    ("V wind", "input", "风矢量 three-element vector"),
    ("V", "output", "空速 scalar"),
    ("G", "output", "地速投影 scalar"),
    ("V a", "output", "相对于气团的速度矢量 three-element vector"),
    ("V e", "output", "相对于地球且采用 [North East Down] 方向的速度矢量 three-element vector"),
    ("V ENU", "output", "相对于地球的速度矢量 three-element vector"),
    ("X e", "output", "相对于地球的位置矢量 three-element vector"),
    ("X ENU", "output", "相对于地球的位置矢量 three-element vector"),
    ("γ a", "output", "相对于气团的航迹角 scalar"),
    ("γ", "output", "相对于地球的航迹角 scalar"),
    ("χ a", "output", "相对于气团的航向角 scalar"),
    ("χ", "output", "相对于地球的航向角 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "单位 Metric", "choice", "(MKS)"),
    ("Reference frame orientation", "Reference frame orientation", "参考坐标系", "choice", "[North East Down]"),
    ("Degrees of freedom", "Degrees of freedom", "自由度 6th Order", "choice", "(Coordinated Flight)"),
    ("Initial crossrange", "Initial crossrange", "初始东向（地球）横向位置", "value", "(Earth) crossrange location 0"),
    ("Initial downrange", "Initial downrange", "初始北向（地球）下程", "value", "(Earth) downrange 0"),
    ("Initial altitude", "Initial altitude", "初始高度", "value", "0"),
    ("Initial airspeed", "Initial airspeed", "初始空速", "value", "50"),
    ("Initial flight path angle", "Initial flight path angle", "初始航迹角", "value", "0"),
    ("Initial heading angle", "Initial heading angle", "初始航向角", "value", "0"),
    ("Mass", "Mass", "点质量", "value", "10"),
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
        parts.append("单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("单位 Metric = (MKS)")
    elif _same(_v, "English (velocity in ft/s)"):
        parts.append("单位 Metric = English (velocity in ft/s)")
    elif _same(_v, "English (velocity in kts)"):
        parts.append("单位 Metric = English (velocity in kts)")
    else:
        parts.append("单位 Metric = " + _one(_v))
    # Reference frame orientation：选择量，按文档取值分支
    _v = _get(values, "Reference frame orientation")
    if _v is None:
        parts.append("参考坐标系 = [North East Down]")
    elif _same(_v, "[North East Down]"):
        parts.append("参考坐标系 = [North East Down]")
    elif _same(_v, "[East North Up]"):
        parts.append("参考坐标系 = [East North Up]")
    else:
        parts.append("参考坐标系 = " + _one(_v))
    # Degrees of freedom：选择量，按文档取值分支
    _v = _get(values, "Degrees of freedom")
    if _v is None:
        parts.append("自由度 6th Order = (Coordinated Flight)")
    elif _same(_v, "(Coordinated Flight)"):
        parts.append("自由度 6th Order = (Coordinated Flight)")
    elif _same(_v, "4th Order (Longitudinal)"):
        parts.append("自由度 6th Order = 4th Order (Longitudinal)")
    else:
        parts.append("自由度 6th Order = " + _one(_v))
    # Initial crossrange：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial crossrange")
    if _v in (None, ''):
        parts.append("初始东向（地球）横向位置 = 0")
    else:
        parts.append("初始东向（地球）横向位置 = " + _one(_v))
    # Initial downrange：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial downrange")
    if _v in (None, ''):
        parts.append("初始北向（地球）下程 = 0")
    else:
        parts.append("初始北向（地球）下程 = " + _one(_v))
    # Initial altitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial altitude")
    if _v in (None, ''):
        parts.append("初始高度 = 0")
    else:
        parts.append("初始高度 = " + _one(_v))
    # Initial airspeed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial airspeed")
    if _v in (None, ''):
        parts.append("初始空速 = 50")
    else:
        parts.append("初始空速 = " + _one(_v))
    # Initial flight path angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial flight path angle")
    if _v in (None, ''):
        parts.append("初始航迹角 = 0")
    else:
        parts.append("初始航迹角 = " + _one(_v))
    # Initial heading angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial heading angle")
    if _v in (None, ''):
        parts.append("初始航向角 = 0")
    else:
        parts.append("初始航向角 = " + _one(_v))
    # Mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass")
    if _v in (None, ''):
        parts.append("点质量 = 10")
    else:
        parts.append("点质量 = " + _one(_v))

