# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Robotics System Toolbox/Manipulator Algorithms/Inverse_Kinematics.md
"""块描述：Inverse Kinematics（Robotics System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Inverse Kinematics"
TITLE = "Inverse Kinematics"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Robotics System Toolbox/Manipulator Algorithms/Inverse_Kinematics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute joint configurations to achieve an end-effector pose"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Inverse Kinematics block uses an inverse kinematic (IK) solver to calculate joint configurations for a desired end-effector pose based on a specified rigid body tree model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pose", "input", "End-effector pose 4-by-4 homogeneous transform"),
    ("Weights", "input", "Weights for pose tolerances six-element vector"),
    ("InitialGuess", "input", "Initial guess of robot configuration vector"),
    ("Config", "output", "Robot configuration solution vector"),
    ("Info", "output", "Solution information bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rigid body tree", "Rigid body tree", "Rigid body tree model", "choice", "twoJointRigidBodyTree"),
    ("End effector", "End effector", "End-effector name", "choice", "'tool'"),
    ("Show solution diagnostic outputs", "Show solution diagnostic outputs", "Enable info port", "toggle", "on"),
    ("Solver", "Solver", "Algorithm for solving inverse kinematics BFGS Gradient", "choice", "Projection"),
    ("Enforce joint limits", "Enforce joint limits", "Enforce rigid body tree joint limits", "toggle", "on"),
    ("Maximum iterations", "Maximum iterations", "Maximum number of iterations", "value", "1500"),
    ("Maximum time", "Maximum time", "Maximum number of seconds", "value", "10"),
    ("Gradient tolerance", "Gradient tolerance", "Threshold on gradient of cost function", "value", "1e-7"),
    ("Solution tolerance", "Solution tolerance", "Threshold on pose error", "value", "1e-6"),
    ("Step tolerance", "Step tolerance", "Minimum step size", "value", "1e-14"),
    ("Error change tolerance", "Error change tolerance", "Threshold on change in pose error", "value", "1e-12"),
    ("Use error damping", "Use error damping", "Enable error damping", "toggle", "on"),
    ("Damping bias", "Damping bias", "Damping on cost function", "value", "0.0025"),
    ("Constraint tolerance", "Constraint tolerance", "Threshold of the constraint violations", "value", "1e-6"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Rigid body tree：选择量，按文档取值分支
    _v = _get(values, "Rigid body tree")
    if _v is None:
        parts.append("Rigid body tree model = twoJointRigidBodyTree")
    elif _same(_v, "twoJointRigidBodyTree"):
        parts.append("Rigid body tree model = twoJointRigidBodyTree")
    elif _same(_v, "rigidBodyTree object"):
        parts.append("Rigid body tree model = rigidBodyTree object")
    else:
        parts.append("Rigid body tree model = " + _one(_v))
    # End effector：选择量，按文档取值分支
    _v = _get(values, "End effector")
    if _v is None:
        parts.append("End-effector name = 'tool'")
    elif _same(_v, "'tool'"):
        parts.append("End-effector name = 'tool'")
    elif _same(_v, "Select body"):
        parts.append("End-effector name = Select body")
    else:
        parts.append("End-effector name = " + _one(_v))
    # Show solution diagnostic outputs：开关量，if/else 分支
    _v = _get(values, "Show solution diagnostic outputs")
    if _v is None:
        parts.append("Enable info port = on")
    elif _on(_v):
        parts.append("Enable info port = on")
    else:
        parts.append("Enable info port = off")
    # Solver：选择量，按文档取值分支
    _v = _get(values, "Solver")
    if _v is None:
        parts.append("Algorithm for solving inverse kinematics BFGS Gradient = Projection")
    elif _same(_v, "Projection"):
        parts.append("Algorithm for solving inverse kinematics BFGS Gradient = Projection")
    elif _same(_v, "Levenberg-Marquardt"):
        parts.append("Algorithm for solving inverse kinematics BFGS Gradient = Levenberg-Marquardt")
    elif _same(_v, "fminconsqp"):
        parts.append("Algorithm for solving inverse kinematics BFGS Gradient = fminconsqp")
    else:
        parts.append("Algorithm for solving inverse kinematics BFGS Gradient = " + _one(_v))
    # Enforce joint limits：开关量，if/else 分支
    _v = _get(values, "Enforce joint limits")
    if _v is None:
        parts.append("Enforce rigid body tree joint limits = on")
    elif _on(_v):
        parts.append("Enforce rigid body tree joint limits = on")
    else:
        parts.append("Enforce rigid body tree joint limits = off")
    # Maximum iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iterations")
    if _v in (None, ''):
        parts.append("Maximum number of iterations = 1500")
    else:
        parts.append("Maximum number of iterations = " + _one(_v))
    # Maximum time：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum time")
    if _v in (None, ''):
        parts.append("Maximum number of seconds = 10")
    else:
        parts.append("Maximum number of seconds = " + _one(_v))
    # Gradient tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Gradient tolerance")
    if _v in (None, ''):
        parts.append("Threshold on gradient of cost function = 1e-7")
    else:
        parts.append("Threshold on gradient of cost function = " + _one(_v))
    # Solution tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Solution tolerance")
    if _v in (None, ''):
        parts.append("Threshold on pose error = 1e-6")
    else:
        parts.append("Threshold on pose error = " + _one(_v))
    # Step tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Step tolerance")
    if _v in (None, ''):
        parts.append("Minimum step size = 1e-14")
    else:
        parts.append("Minimum step size = " + _one(_v))
    # Error change tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Error change tolerance")
    if _v in (None, ''):
        parts.append("Threshold on change in pose error = 1e-12")
    else:
        parts.append("Threshold on change in pose error = " + _one(_v))
    # Use error damping：开关量，if/else 分支
    _v = _get(values, "Use error damping")
    if _v is None:
        parts.append("Enable error damping = on")
    elif _on(_v):
        parts.append("Enable error damping = on")
    else:
        parts.append("Enable error damping = off")
    # Damping bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping bias")
    if _v in (None, ''):
        parts.append("Damping on cost function = 0.0025")
    else:
        parts.append("Damping on cost function = " + _one(_v))
    # Constraint tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint tolerance")
    if _v in (None, ''):
        parts.append("Threshold of the constraint violations = 1e-6")
    else:
        parts.append("Threshold of the constraint violations = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

