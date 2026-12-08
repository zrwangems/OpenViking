# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Geographic_Pointing.md
"""块描述：Attitude Profile（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Attitude Profile"
TITLE = "Attitude Profile (Geographic Pointing)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Geographic_Pointing.md",
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Nadir_Pointing.md",
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Profile_Sun_Tracking.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算最短四元数旋转"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Attitude Profile 模块计算使主对准向量与主约束向量对齐的最短四元数旋转。四元数使用标量在前的约定定义。Aerospace Blockset™ 使用按标量在前的约定定义的四元数。 将主约束提供为以下指向模式之一： Point at nadir、Point at celestial body、Point at LatLonAlt。 或通过自定义约束向量提供。然后，模块在尽可能不破坏主对准的情况下对准次级对准向量和次级约束向量。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "速度状态向量位置 3-element vector"),
    ("V", "input", "速度状态向量 3-element vector"),
    ("q", "input", "航天器姿态 4-element vector"),
    ("t utc", "input", "当前数据或时间 scalar"),
    ("μ l", "input", "大地纬度和经度 2-element vector"),
    ("h", "input", "高度 scalar"),
    ("A1 b", "input", "主对准向量 3-element vector"),
    ("A2 b", "input", "次对准向量 3-element vector"),
    ("C1 lvlh", "input", "主约束向量 3-element vector"),
    ("C2 lvlh", "input", "次约束 3-element vector"),
    ("q tgt b", "output", "四元数旋转 4-element vector (scalar first)"),
    ("q new", "output", "更新后的航天器姿态 4-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output rotation from current to updated attitude", "Output rotation from current to updated attitude", "输出旋转", "toggle", "on"),
    ("Output attitude", "Output attitude", "输出更新后的姿态", "toggle", "off"),
    ("Port coordinate frame", "Port coordinate frame", "位置、速度和姿态端口的坐标系", "choice", "ICRF"),
    ("Pointing mode", "Pointing mode", "主矢量对准指向模式", "choice", "Point at nadir"),
    ("Allow pointing mode change during run", "Allow pointing mode change during run", "允许在运行期间更改指向模式", "toggle", "off"),
    ("Celestial target", "Celestial target", "天体", "value", "Sun"),
    ("Primary alignment (body-frame)", "Primary alignment (body-frame)", "主对准向量", "choice", "Dialog"),
    ("Secondary alignment (body-frame)", "Secondary alignment (body-frame)", "次对准向量", "choice", "Dialog"),
    ("Constraint coordinate frame, CCF", "Constraint coordinate frame, CCF", "约束坐标系", "choice", "ICRF"),
    ("Primary constraint (CCF)", "Primary constraint (CCF)", "主约束", "choice", "Dialog"),
    ("Secondary constraint (CCF)", "Secondary constraint (CCF)", "次约束", "choice", "Dialog"),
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
        parts.append("输出旋转 = 开")
    elif _on(_v):
        parts.append("输出旋转 = 开")
    else:
        parts.append("输出旋转 = 关")
    # Output attitude：开关量，if/else 分支
    _v = _get(values, "Output attitude")
    if _v is None:
        parts.append("输出更新后的姿态 = 关")
    elif _on(_v):
        parts.append("输出更新后的姿态 = 开")
    else:
        parts.append("输出更新后的姿态 = 关")
    # Port coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Port coordinate frame")
    if _v is None:
        parts.append("位置、速度和姿态端口的坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("位置、速度和姿态端口的坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("位置、速度和姿态端口的坐标系 = Fixed-frame")
    else:
        parts.append("位置、速度和姿态端口的坐标系 = " + _one(_v))
    # Pointing mode：选择量，按文档取值分支
    _v = _get(values, "Pointing mode")
    if _v is None:
        parts.append("主矢量对准指向模式 = Point at nadir")
    elif _same(_v, "Point at nadir"):
        parts.append("主矢量对准指向模式 = Point at nadir")
    elif _same(_v, "Point at celestial body"):
        parts.append("主矢量对准指向模式 = Point at celestial body")
    elif _same(_v, "Point at LatLonAlt"):
        parts.append("主矢量对准指向模式 = Point at LatLonAlt")
    elif _same(_v, "Custom"):
        parts.append("主矢量对准指向模式 = Custom")
    else:
        parts.append("主矢量对准指向模式 = " + _one(_v))
    # Allow pointing mode change during run：开关量，if/else 分支
    _v = _get(values, "Allow pointing mode change during run")
    if _v is None:
        parts.append("允许在运行期间更改指向模式 = 关")
    elif _on(_v):
        parts.append("允许在运行期间更改指向模式 = 开")
    else:
        parts.append("允许在运行期间更改指向模式 = 关")
    # Celestial target：要填值或数据，取实例值或占位符
    _v = _get(values, "Celestial target")
    if _v in (None, ''):
        parts.append("天体 = Sun")
    else:
        parts.append("天体 = " + _one(_v))
    # Primary alignment (body-frame)：选择量，按文档取值分支
    _v = _get(values, "Primary alignment (body-frame)")
    if _v is None:
        parts.append("主对准向量 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("主对准向量 = Dialog")
    elif _same(_v, "Port"):
        parts.append("主对准向量 = Port")
    else:
        parts.append("主对准向量 = " + _one(_v))
    # Secondary alignment (body-frame)：选择量，按文档取值分支
    _v = _get(values, "Secondary alignment (body-frame)")
    if _v is None:
        parts.append("次对准向量 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("次对准向量 = Dialog")
    elif _same(_v, "Port"):
        parts.append("次对准向量 = Port")
    else:
        parts.append("次对准向量 = " + _one(_v))
    # Constraint coordinate frame, CCF：选择量，按文档取值分支
    _v = _get(values, "Constraint coordinate frame, CCF")
    if _v is None:
        parts.append("约束坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("约束坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("约束坐标系 = Fixed-frame")
    elif _same(_v, "LVLH"):
        parts.append("约束坐标系 = LVLH")
    elif _same(_v, "NED"):
        parts.append("约束坐标系 = NED")
    elif _same(_v, "Body-fixed"):
        parts.append("约束坐标系 = Body-fixed")
    else:
        parts.append("约束坐标系 = " + _one(_v))
    # Primary constraint (CCF)：选择量，按文档取值分支
    _v = _get(values, "Primary constraint (CCF)")
    if _v is None:
        parts.append("主约束 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("主约束 = Dialog")
    elif _same(_v, "Port"):
        parts.append("主约束 = Port")
    else:
        parts.append("主约束 = " + _one(_v))
    # Secondary constraint (CCF)：选择量，按文档取值分支
    _v = _get(values, "Secondary constraint (CCF)")
    if _v is None:
        parts.append("次约束 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("次约束 = Dialog")
    elif _same(_v, "Port"):
        parts.append("次约束 = Port")
    else:
        parts.append("次约束 = " + _one(_v))

