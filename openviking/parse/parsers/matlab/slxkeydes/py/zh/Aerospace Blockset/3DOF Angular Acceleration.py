# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Equations of Motion/3DOF/b_3DOF_Angular_Acceleration.md
"""块描述：3DOF Angular Acceleration（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "3DOF Angular Acceleration"
TITLE = "3DOF Angular Acceleration"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/3DOF/b_3DOF_Angular_Acceleration.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现相对于机体轴的三自由度运动方程"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "3DOF (Body Axes) 模块实现相对于机体轴的三自由度运动方程。它考虑体固坐标系在垂直平面内绕平坦地球参考系的旋转。有关旋转和运动方程的详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F x", "input", "沿 x 轴施加的力 scalar"),
    ("F z", "input", "沿 z 轴施加的力 scalar"),
    ("M", "input", "施加的俯仰力矩 scalar"),
    ("g", "input", "重力 scalar"),
    ("θ", "output", "俯仰姿态 scalar"),
    ("q", "output", "俯仰角速率 scalar"),
    ("dq/dt", "output", "俯仰角加速度 scalar"),
    ("X e Z e", "output", "机体位置 two-element vector"),
    ("U w", "output", "机体速度 two-element vector"),
    ("A xb A zb", "output", "机体加速度 two-element vector"),
    ("A xe A ze", "output", "机体加速度 two-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输入和输出单位 Metric", "choice", "(MKS)"),
    ("Axes", "Axes", "机体轴或风轴", "choice", "Body"),
    ("Mass type", "Mass type", "质量类型", "choice", "Fixed"),
    ("Initial velocity", "Initial velocity", "机体初始速度", "value", "100"),
    ("Initial body attitude", "Initial body attitude", "初始俯仰姿态", "value", "0"),
    ("Initial body rotation rate", "Initial body rotation rate", "初始俯仰旋转速率", "value", "0"),
    ("Initial incidence", "Initial incidence", "初始角度", "value", "0"),
    ("Initial position (x,z)", "Initial position (x,z)", "初始位置", "value", "[0 0]"),
    ("Initial mass", "Initial mass", "初始质量", "value", "1.0"),
    ("Inertia", "Inertia", "惯性", "value", "1.0"),
    ("Gravity Source", "Gravity Source", "重力来源", "choice", "Internal"),
    ("Acceleration due to gravity", "Acceleration due to gravity", "重力来源", "value", "9.81"),
    ("Include inertial acceleration", "Include inertial acceleration", "包括惯性加速度端口", "toggle", "off"),
    ("Velocity: e.g., （'u, 'w'）", "Velocity: e.g., （'u, 'w'）", "速度状态名称", "choice", "''"),
    ("Position: e.g., （'Xe', 'Ze'）", "Position: e.g., （'Xe', 'Ze'）", "位置状态名称", "choice", "''"),
    ("Pitch angular rate e.g., 'q'", "Pitch angular rate e.g., 'q'", "俯仰角速率状态名称 ''", "value", None),
    ("Pitch attitude: e.g., 'theta'", "Pitch attitude: e.g., 'theta'", "俯仰姿态状态名称 ''", "value", None),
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
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("输入和输出单位 Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("输入和输出单位 Metric = English (Velocity in kts)")
    else:
        parts.append("输入和输出单位 Metric = " + _one(_v))
    # Axes：选择量，按文档取值分支
    _v = _get(values, "Axes")
    if _v is None:
        parts.append("机体轴或风轴 = Body")
    elif _same(_v, "Body"):
        parts.append("机体轴或风轴 = Body")
    elif _same(_v, "Wind"):
        parts.append("机体轴或风轴 = Wind")
    else:
        parts.append("机体轴或风轴 = " + _one(_v))
    # Mass type：选择量，按文档取值分支
    _v = _get(values, "Mass type")
    if _v is None:
        parts.append("质量类型 = Fixed")
    elif _same(_v, "Fixed"):
        parts.append("质量类型 = Fixed")
    elif _same(_v, "Simple Variable"):
        parts.append("质量类型 = Simple Variable")
    elif _same(_v, "Custom Variable"):
        parts.append("质量类型 = Custom Variable")
    else:
        parts.append("质量类型 = " + _one(_v))
    # Initial velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity")
    if _v in (None, ''):
        parts.append("机体初始速度 = 100")
    else:
        parts.append("机体初始速度 = " + _one(_v))
    # Initial body attitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body attitude")
    if _v in (None, ''):
        parts.append("初始俯仰姿态 = 0")
    else:
        parts.append("初始俯仰姿态 = " + _one(_v))
    # Initial body rotation rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body rotation rate")
    if _v in (None, ''):
        parts.append("初始俯仰旋转速率 = 0")
    else:
        parts.append("初始俯仰旋转速率 = " + _one(_v))
    # Initial incidence：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial incidence")
    if _v in (None, ''):
        parts.append("初始角度 = 0")
    else:
        parts.append("初始角度 = " + _one(_v))
    # Initial position (x,z)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position (x,z)")
    if _v in (None, ''):
        parts.append("初始位置 = [0 0]")
    else:
        parts.append("初始位置 = " + _one(_v))
    # Initial mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mass")
    if _v in (None, ''):
        parts.append("初始质量 = 1.0")
    else:
        parts.append("初始质量 = " + _one(_v))
    # Inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia")
    if _v in (None, ''):
        parts.append("惯性 = 1.0")
    else:
        parts.append("惯性 = " + _one(_v))
    # Gravity Source：选择量，按文档取值分支
    _v = _get(values, "Gravity Source")
    if _v is None:
        parts.append("重力来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("重力来源 = Internal")
    elif _same(_v, "External"):
        parts.append("重力来源 = External")
    else:
        parts.append("重力来源 = " + _one(_v))
    # Acceleration due to gravity：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration due to gravity")
    if _v in (None, ''):
        parts.append("重力来源 = 9.81")
    else:
        parts.append("重力来源 = " + _one(_v))
    # Include inertial acceleration：开关量，if/else 分支
    _v = _get(values, "Include inertial acceleration")
    if _v is None:
        parts.append("包括惯性加速度端口 = 关")
    elif _on(_v):
        parts.append("包括惯性加速度端口 = 开")
    else:
        parts.append("包括惯性加速度端口 = 关")
    # Velocity: e.g., （'u, 'w'）：选择量，按文档取值分支
    _v = _get(values, "Velocity: e.g., （'u, 'w'）")
    if _v is None:
        parts.append("速度状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("速度状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("速度状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("速度状态名称 = " + _one(_v))
    # Position: e.g., （'Xe', 'Ze'）：选择量，按文档取值分支
    _v = _get(values, "Position: e.g., （'Xe', 'Ze'）")
    if _v is None:
        parts.append("位置状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("位置状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("位置状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("位置状态名称 = " + _one(_v))
    # Pitch angular rate e.g., 'q'：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angular rate e.g., 'q'")
    if _v not in (None, ''):
        parts.append("俯仰角速率状态名称 '' = " + _one(_v))
    # Pitch attitude: e.g., 'theta'：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch attitude: e.g., 'theta'")
    if _v not in (None, ''):
        parts.append("俯仰姿态状态名称 '' = " + _one(_v))

