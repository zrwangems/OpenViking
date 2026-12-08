# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_Wind_Quaternion.md
"""块描述：6DOF EoM (Wind Axis)（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "6DOF EoM (Wind Axis)"
TITLE = "Simple Variable Mass 6DOF Wind (Quaternion)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_Wind_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_Wind_Wind_Angles.md",
    "Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_Wind_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_Wind_Wind_Angles.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Custom_Variable_Mass_6DOF_Wind_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Custom_Variable_Mass_6DOF_Wind_Wind_Angles.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement quaternion representation of six-degrees-of-freedom equations of motion of simple variable mass with respect to wind axes"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Simple Variable Mass 6DOF Wind (Quaternion) block implements a quaternion representation of six-degrees-of-freedom equations of motion of simple variable mass with respect to wind axes."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F xyz (N)", "input", "Applied forces three-element vector"),
    ("M xyz (N-m)", "input", "Applied moments three-element vector"),
    ("dm/dt (kg/s)", "input", "Rate of change of mass scalar"),
    ("V re", "input", "Relative velocity three-element vector"),
    ("V e", "output", "Velocity in flat Earth reference frame three-element vector"),
    ("X e", "output", "Position in flat Earth reference frame three-element vector"),
    ("μ γ x (rad)", "output", "Wind rotation angles three-element vector"),
    ("DCM we", "output", "Coordinate transformation 3-by-3 matrix"),
    ("V w", "output", "Velocity in wind-fixed frame three-element vector"),
    ("α β (rad)", "output", "Angle of attack and sideslip angle two-element vector"),
    ("dα/dt dβ/dt", "output", "Rate of change of angle of attack and rate of change of sideslip angle two-element vector"),
    ("ω b (rad/s)", "output", "Angular rates in body-fixed axes three-element vector"),
    ("dω b /dt", "output", "Angular accelerations in body-fixed axes three-element vector"),
    ("A bb", "output", "Accelerations in body-fixed axes three-element vector"),
    ("Fuel", "output", "Fuel tank status scalar"),
    ("A be", "output", "Accelerations with respect to inertial frame three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "Input and output units Metric", "choice", "(MKS)"),
    ("Mass type", "Mass type", "Mass type Simple", "choice", "Variable"),
    ("Representation", "Representation", "Equations of motion representation", "choice", "Quaternion"),
    ("Initial position in inertial axes [Xe,Ye,Ze]", "Initial position in inertial axes [Xe,Ye,Ze]", "Position in inertial axes", "value", "[0 0 0]"),
    ("Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]", "Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]", "Initial airspeed, angle of attack, and sideslip angle", "value", "[0 0 0]"),
    ("Initial wind orientation [bank angle,flight path angle,heading angle]", "Initial wind orientation [bank angle,flight path angle,heading angle]", "Initial wind orientation", "value", "[0 0 0]"),
    ("Initial body rotation rates [p,q,r]", "Initial body rotation rates [p,q,r]", "Initial body rotation", "value", "[0 0 0]"),
    ("Initial mass", "Initial mass", "Initial mass", "value", "1.0"),
    ("Empty mass", "Empty mass", "Empty mass", "value", "0.5"),
    ("Full mass", "Full mass", "Full mass of body", "value", "2.0"),
    ("Inertia in body axis", "Inertia in body axis", "Inertia of body", "value", "eye(3)"),
    ("Empty inertia matrix in body axis", "Empty inertia matrix in body axis", "Inertia tensor matrix for empty inertia", "value", "eye(3)"),
    ("Full inertia matrix in body axis", "Full inertia matrix in body axis", "Inertia tensor matrix for full inertia", "value", "2*eye(3)"),
    ("Include mass flow relative velocity", "Include mass flow relative velocity", "Mass flow relative velocity port", "toggle", "off"),
    ("Include inertial acceleration", "Include inertial acceleration", "Include inertial acceleration port", "toggle", "off"),
    ("Position: e.g., （'Xe','Ye','Ze'）", "Position: e.g., （'Xe','Ye','Ze'）", "Position state name", "choice", "''"),
    ("Velocity: e.g., 'V'", "Velocity: e.g., 'V'", "Velocity state name", "value", "''"),
    ("Incidence angle e.g., 'alpha'", "Incidence angle e.g., 'alpha'", "Incidence angle state name", "value", "''"),
    ("Sideslip angle e.g., 'beta'", "Sideslip angle e.g., 'beta'", "Sideslip angle state name", "value", "''"),
    ("Wind orientation e.g., （'mu', 'gamma', 'chi'）", "Wind orientation e.g., （'mu', 'gamma', 'chi'）", "Wind orientation state names", "choice", "''"),
    ("Quaternion vector: e.g., （'qr','qi','qj','qk'）", "Quaternion vector: e.g., （'qr','qi','qj','qk'）", "Quaternion vector state name", "choice", "''"),
    ("Body rotation rates: e.g., （'p','q','r'）", "Body rotation rates: e.g., （'p','q','r'）", "Body rotation state names", "choice", "''"),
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
    # Representation：选择量，按文档取值分支
    _v = _get(values, "Representation")
    if _v is None:
        parts.append("Equations of motion representation = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("Equations of motion representation = Quaternion")
    elif _same(_v, "Wind Angles"):
        parts.append("Equations of motion representation = Wind Angles")
    else:
        parts.append("Equations of motion representation = " + _one(_v))
    # Initial position in inertial axes [Xe,Ye,Ze]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position in inertial axes [Xe,Ye,Ze]")
    if _v in (None, ''):
        parts.append("Position in inertial axes = [0 0 0]")
    else:
        parts.append("Position in inertial axes = " + _one(_v))
    # Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]")
    if _v in (None, ''):
        parts.append("Initial airspeed, angle of attack, and sideslip angle = [0 0 0]")
    else:
        parts.append("Initial airspeed, angle of attack, and sideslip angle = " + _one(_v))
    # Initial wind orientation [bank angle,flight path angle,heading angle]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wind orientation [bank angle,flight path angle,heading angle]")
    if _v in (None, ''):
        parts.append("Initial wind orientation = [0 0 0]")
    else:
        parts.append("Initial wind orientation = " + _one(_v))
    # Initial body rotation rates [p,q,r]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body rotation rates [p,q,r]")
    if _v in (None, ''):
        parts.append("Initial body rotation = [0 0 0]")
    else:
        parts.append("Initial body rotation = " + _one(_v))
    # Initial mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mass")
    if _v in (None, ''):
        parts.append("Initial mass = 1.0")
    else:
        parts.append("Initial mass = " + _one(_v))
    # Empty mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty mass")
    if _v in (None, ''):
        parts.append("Empty mass = 0.5")
    else:
        parts.append("Empty mass = " + _one(_v))
    # Full mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Full mass")
    if _v in (None, ''):
        parts.append("Full mass of body = 2.0")
    else:
        parts.append("Full mass of body = " + _one(_v))
    # Inertia in body axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia in body axis")
    if _v in (None, ''):
        parts.append("Inertia of body = eye(3)")
    else:
        parts.append("Inertia of body = " + _one(_v))
    # Empty inertia matrix in body axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty inertia matrix in body axis")
    if _v in (None, ''):
        parts.append("Inertia tensor matrix for empty inertia = eye(3)")
    else:
        parts.append("Inertia tensor matrix for empty inertia = " + _one(_v))
    # Full inertia matrix in body axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Full inertia matrix in body axis")
    if _v in (None, ''):
        parts.append("Inertia tensor matrix for full inertia = 2*eye(3)")
    else:
        parts.append("Inertia tensor matrix for full inertia = " + _one(_v))
    # Include mass flow relative velocity：开关量，if/else 分支
    _v = _get(values, "Include mass flow relative velocity")
    if _v is None:
        parts.append("Mass flow relative velocity port = off")
    elif _on(_v):
        parts.append("Mass flow relative velocity port = on")
    else:
        parts.append("Mass flow relative velocity port = off")
    # Include inertial acceleration：开关量，if/else 分支
    _v = _get(values, "Include inertial acceleration")
    if _v is None:
        parts.append("Include inertial acceleration port = off")
    elif _on(_v):
        parts.append("Include inertial acceleration port = on")
    else:
        parts.append("Include inertial acceleration port = off")
    # Position: e.g., （'Xe','Ye','Ze'）：选择量，按文档取值分支
    _v = _get(values, "Position: e.g., （'Xe','Ye','Ze'）")
    if _v is None:
        parts.append("Position state name = ''")
    elif _same(_v, "''"):
        parts.append("Position state name = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("Position state name = comma-separated list surrounded by braces")
    else:
        parts.append("Position state name = " + _one(_v))
    # Velocity: e.g., 'V'：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity: e.g., 'V'")
    if _v in (None, ''):
        parts.append("Velocity state name = ''")
    else:
        parts.append("Velocity state name = " + _one(_v))
    # Incidence angle e.g., 'alpha'：要填值或数据，取实例值或占位符
    _v = _get(values, "Incidence angle e.g., 'alpha'")
    if _v in (None, ''):
        parts.append("Incidence angle state name = ''")
    else:
        parts.append("Incidence angle state name = " + _one(_v))
    # Sideslip angle e.g., 'beta'：要填值或数据，取实例值或占位符
    _v = _get(values, "Sideslip angle e.g., 'beta'")
    if _v in (None, ''):
        parts.append("Sideslip angle state name = ''")
    else:
        parts.append("Sideslip angle state name = " + _one(_v))
    # Wind orientation e.g., （'mu', 'gamma', 'chi'）：选择量，按文档取值分支
    _v = _get(values, "Wind orientation e.g., （'mu', 'gamma', 'chi'）")
    if _v is None:
        parts.append("Wind orientation state names = ''")
    elif _same(_v, "''"):
        parts.append("Wind orientation state names = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("Wind orientation state names = comma-separated list surrounded by braces")
    else:
        parts.append("Wind orientation state names = " + _one(_v))
    # Quaternion vector: e.g., （'qr','qi','qj','qk'）：选择量，按文档取值分支
    _v = _get(values, "Quaternion vector: e.g., （'qr','qi','qj','qk'）")
    if _v is None:
        parts.append("Quaternion vector state name = ''")
    elif _same(_v, "''"):
        parts.append("Quaternion vector state name = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("Quaternion vector state name = comma-separated list surrounded by braces")
    else:
        parts.append("Quaternion vector state name = " + _one(_v))
    # Body rotation rates: e.g., （'p','q','r'）：选择量，按文档取值分支
    _v = _get(values, "Body rotation rates: e.g., （'p','q','r'）")
    if _v is None:
        parts.append("Body rotation state names = ''")
    elif _same(_v, "''"):
        parts.append("Body rotation state names = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("Body rotation state names = comma-separated list surrounded by braces")
    else:
        parts.append("Body rotation state names = " + _one(_v))
    # Mass: e.g., 'mass'：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass: e.g., 'mass'")
    if _v in (None, ''):
        parts.append("Mass state name = ''")
    else:
        parts.append("Mass state name = " + _one(_v))

