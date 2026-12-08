# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Equations of Motion/3DOF/Simple_Variable_Mass_3dof_Wind_Axes.md
"""块描述：EOM3DOF（Aerospace Blockset，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EOM3DOF"
TITLE = "Simple Variable Mass 3dof (Wind Axes)"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/3DOF/Simple_Variable_Mass_3dof_Wind_Axes.md",
    "Aerospace Blockset/Equations of Motion/3DOF/Simple_Variable_Mass_3dof_Body_Axes.md",
    "Aerospace Blockset/Equations of Motion/3DOF/b_3dof_Wind_Axes.md",
    "Aerospace Blockset/Equations of Motion/3DOF/Custom_Variable_Mass_3dof_Wind_Axes.md",
    "Aerospace Blockset/Equations of Motion/3DOF/b_3dof_Body_Axes.md",
    "Aerospace Blockset/Equations of Motion/3DOF/Custom_Variable_Mass_3dof_Body_Axes.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement three-degrees-of-freedom equations of motion of simple variable mass with respect to wind axes"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Simple Variable Mass 3DOF (Wind Axes) block implements three-degrees-of-freedom equations of motion of simple variable mass with respect to wind axes."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F x", "input", "Applied force along wind x -axis scalar"),
    ("F z", "input", "Applied force along wind z -axis scalar"),
    ("M", "input", "Applied pitching moment scalar"),
    ("dm/dt", "input", "Rate of change of mass scalar"),
    ("g", "input", "Gravity scalar"),
    ("V re", "input", "Relative velocity two-element vector"),
    ("γ", "output", "Flight path angle scalar"),
    ("q", "output", "Pitch angular rate scalar"),
    ("dq/dt", "output", "Pitch angular acceleration scalar"),
    ("X e Z e", "output", "Location of body two-element vector"),
    ("V w", "output", "Velocity in wind-fixed frame two-element vector"),
    ("A xb A zb", "output", "Acceleration of body two-element vector"),
    ("α", "output", "Angle of attack scalar"),
    ("Fuel", "output", "Fuel tank status scalar"),
    ("A xe A ze", "output", "Acceleration of body two-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Input and output units Metric", "choice", "(MKS)"),
    ("Axes", "Axes", "Body or wind axes", "choice", "Wind"),
    ("Mass type", "Mass type", "Mass type Simple", "choice", "Variable"),
    ("Initial airspeed", "Initial airspeed", "Initial speed", "value", "100"),
    ("Initial flight path angle", "Initial flight path angle", "Initial flight path angle", "value", "0"),
    ("Initial body rotation rate", "Initial body rotation rate", "Initial pitch rotation rate", "value", "0"),
    ("Initial incidence", "Initial incidence", "Initial angle", "value", "0"),
    ("Initial position (x,z)", "Initial position (x,z)", "Initial location", "value", "[0 0]"),
    ("Initial mass", "Initial mass", "Initial mass", "value", "1.0"),
    ("Empty mass", "Empty mass", "Mass of body when fuel tank is empty", "value", "0.5"),
    ("Full mass", "Full mass", "Mass of body when fuel tank is full", "value", "3.0"),
    ("Empty inertia body axes", "Empty inertia body axes", "Inertia of body when fuel tank is empty", "value", "0.5"),
    ("Full inertia body axes", "Full inertia body axes", "Body inertia when fuel tank is full", "value", "3.0"),
    ("Gravity Source", "Gravity Source", "Gravity source", "choice", "Internal"),
    ("Acceleration due to gravity", "Acceleration due to gravity", "Gravity source", "value", "9.81"),
    ("Include mass flow relative velocity", "Include mass flow relative velocity", "Mass flow relative velocity port", "toggle", "off"),
    ("Limit mass flow when mass is empty or full", "Limit mass flow when mass is empty or full", "Limit mass flow", "toggle", "on"),
    ("Include inertial acceleration", "Include inertial acceleration", "Include inertial acceleration port", "toggle", "off"),
    ("Velocity: e.g., 'V'", "Velocity: e.g., 'V'", "Velocity state name", "value", "''"),
    ("Position: e.g., （'Xe', 'Ze'）", "Position: e.g., （'Xe', 'Ze'）", "Position state name", "choice", "''"),
    ("Body rotation rate: e.g., 'q'", "Body rotation rate: e.g., 'q'", "Body rotation state name", "value", "''"),
    ("Flight path angle: e.g., 'gamma'", "Flight path angle: e.g., 'gamma'", "Flight path angle state name ''", "value", None),
    ("Incidence angle e.g., 'alpha'", "Incidence angle e.g., 'alpha'", "Incidence angle state name", "value", "''"),
    ("Mass: e.g., 'mass'", "Mass: e.g., 'mass'", "Mass state name", "value", "''"),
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
        parts.append("Input and output units Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("Input and output units Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("Input and output units Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("Input and output units Metric = English (Velocity in kts)")
    else:
        parts.append("Input and output units Metric = " + _one(_v))
    # Axes：选择量，按文档取值分支
    _v = _get(values, "Axes")
    if _v is None:
        parts.append("Body or wind axes = Wind")
    elif _same(_v, "Wind"):
        parts.append("Body or wind axes = Wind")
    elif _same(_v, "Body"):
        parts.append("Body or wind axes = Body")
    else:
        parts.append("Body or wind axes = " + _one(_v))
    # Mass type：选择量，按文档取值分支
    _v = _get(values, "Mass type")
    if _v is None:
        parts.append("Mass type Simple = Variable")
    elif _same(_v, "Variable"):
        parts.append("Mass type Simple = Variable")
    elif _same(_v, "Fixed"):
        parts.append("Mass type Simple = Fixed")
    elif _same(_v, "Custom Variable"):
        parts.append("Mass type Simple = Custom Variable")
    else:
        parts.append("Mass type Simple = " + _one(_v))
    # Initial airspeed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial airspeed")
    if _v in (None, ''):
        parts.append("Initial speed = 100")
    else:
        parts.append("Initial speed = " + _one(_v))
    # Initial flight path angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial flight path angle")
    if _v in (None, ''):
        parts.append("Initial flight path angle = 0")
    else:
        parts.append("Initial flight path angle = " + _one(_v))
    # Initial body rotation rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body rotation rate")
    if _v in (None, ''):
        parts.append("Initial pitch rotation rate = 0")
    else:
        parts.append("Initial pitch rotation rate = " + _one(_v))
    # Initial incidence：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial incidence")
    if _v in (None, ''):
        parts.append("Initial angle = 0")
    else:
        parts.append("Initial angle = " + _one(_v))
    # Initial position (x,z)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position (x,z)")
    if _v in (None, ''):
        parts.append("Initial location = [0 0]")
    else:
        parts.append("Initial location = " + _one(_v))
    # Initial mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mass")
    if _v in (None, ''):
        parts.append("Initial mass = 1.0")
    else:
        parts.append("Initial mass = " + _one(_v))
    # Empty mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty mass")
    if _v in (None, ''):
        parts.append("Mass of body when fuel tank is empty = 0.5")
    else:
        parts.append("Mass of body when fuel tank is empty = " + _one(_v))
    # Full mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Full mass")
    if _v in (None, ''):
        parts.append("Mass of body when fuel tank is full = 3.0")
    else:
        parts.append("Mass of body when fuel tank is full = " + _one(_v))
    # Empty inertia body axes：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty inertia body axes")
    if _v in (None, ''):
        parts.append("Inertia of body when fuel tank is empty = 0.5")
    else:
        parts.append("Inertia of body when fuel tank is empty = " + _one(_v))
    # Full inertia body axes：要填值或数据，取实例值或占位符
    _v = _get(values, "Full inertia body axes")
    if _v in (None, ''):
        parts.append("Body inertia when fuel tank is full = 3.0")
    else:
        parts.append("Body inertia when fuel tank is full = " + _one(_v))
    # Gravity Source：选择量，按文档取值分支
    _v = _get(values, "Gravity Source")
    if _v is None:
        parts.append("Gravity source = Internal")
    elif _same(_v, "Internal"):
        parts.append("Gravity source = Internal")
    elif _same(_v, "External"):
        parts.append("Gravity source = External")
    else:
        parts.append("Gravity source = " + _one(_v))
    # Acceleration due to gravity：要填值或数据，取实例值或占位符
    _v = _get(values, "Acceleration due to gravity")
    if _v in (None, ''):
        parts.append("Gravity source = 9.81")
    else:
        parts.append("Gravity source = " + _one(_v))
    # Include mass flow relative velocity：开关量，if/else 分支
    _v = _get(values, "Include mass flow relative velocity")
    if _v is None:
        parts.append("Mass flow relative velocity port = off")
    elif _on(_v):
        parts.append("Mass flow relative velocity port = on")
    else:
        parts.append("Mass flow relative velocity port = off")
    # Limit mass flow when mass is empty or full：开关量，if/else 分支
    _v = _get(values, "Limit mass flow when mass is empty or full")
    if _v is None:
        parts.append("Limit mass flow = on")
    elif _on(_v):
        parts.append("Limit mass flow = on")
    else:
        parts.append("Limit mass flow = off")
    # Include inertial acceleration：开关量，if/else 分支
    _v = _get(values, "Include inertial acceleration")
    if _v is None:
        parts.append("Include inertial acceleration port = off")
    elif _on(_v):
        parts.append("Include inertial acceleration port = on")
    else:
        parts.append("Include inertial acceleration port = off")
    # Velocity: e.g., 'V'：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity: e.g., 'V'")
    if _v in (None, ''):
        parts.append("Velocity state name = ''")
    else:
        parts.append("Velocity state name = " + _one(_v))
    # Position: e.g., （'Xe', 'Ze'）：选择量，按文档取值分支
    _v = _get(values, "Position: e.g., （'Xe', 'Ze'）")
    if _v is None:
        parts.append("Position state name = ''")
    elif _same(_v, "''"):
        parts.append("Position state name = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("Position state name = comma-separated list surrounded by braces")
    else:
        parts.append("Position state name = " + _one(_v))
    # Body rotation rate: e.g., 'q'：要填值或数据，取实例值或占位符
    _v = _get(values, "Body rotation rate: e.g., 'q'")
    if _v in (None, ''):
        parts.append("Body rotation state name = ''")
    else:
        parts.append("Body rotation state name = " + _one(_v))
    # Flight path angle: e.g., 'gamma'：要填值或数据，取实例值或占位符
    _v = _get(values, "Flight path angle: e.g., 'gamma'")
    if _v not in (None, ''):
        parts.append("Flight path angle state name '' = " + _one(_v))
    # Incidence angle e.g., 'alpha'：要填值或数据，取实例值或占位符
    _v = _get(values, "Incidence angle e.g., 'alpha'")
    if _v in (None, ''):
        parts.append("Incidence angle state name = ''")
    else:
        parts.append("Incidence angle state name = " + _one(_v))
    # Mass: e.g., 'mass'：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass: e.g., 'mass'")
    if _v in (None, ''):
        parts.append("Mass state name = ''")
    else:
        parts.append("Mass state name = " + _one(_v))

