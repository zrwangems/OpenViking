# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Robotics System Toolbox/Manipulator Algorithms/Joint_Space_Motion_Model.md
"""块描述：Joint Space Motion Model（Robotics System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Joint Space Motion Model"
TITLE = "Joint Space Motion Model"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Robotics System Toolbox/Manipulator Algorithms/Joint_Space_Motion_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model rigid body tree motion given joint-space inputs"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Joint Space Motion Model block models the closed-loop joint-space motion of a manipulator robot, specified as a rigidBodyTree object. The motion model behavior is defined by the Motion Type parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("qRef", "input", "Joint positions n -element vector"),
    ("qRefDot", "input", "Joint velocities n -element vector"),
    ("qRefDDot", "input", "Joint accelerations n -element vector"),
    ("FExt", "input", "External forces acting on system 6-by- m matrix"),
    ("q", "output", "Joint positions n -element vector"),
    ("qd", "output", "Joint velocities n -element vector"),
    ("qdd", "output", "Joint accelerations n -element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rigid body tree", "Rigid body tree", "Robot model", "choice", "twoJointRigidBodyTree"),
    ("Motion Type", "Motion Type", "Type of motion computed by motion model Computed Torque", "choice", "Control"),
    ("Specification format", "Specification format", "Inputs to control robot Damping Ratio / Natural", "choice", "Frequency"),
    ("Damping ratio", "Damping ratio", "Damping ratio of system", "value", "1"),
    ("Natural frequency", "Natural frequency", "Natural frequency of system", "value", "10"),
    ("Settling time", "Settling time", "Settling time of system", "value", "0.59"),
    ("Overshoot", "Overshoot", "System overshoot", "value", "0.0"),
    ("Proportional gain", "Proportional gain", "Proportional gain for PD", "value", "Control 100"),
    ("Derivative gain", "Derivative gain", "Derivative gain for", "value", "PD control 10"),
    ("Show external force input", "Show external force input", "Display FExt port", "toggle", "off"),
    ("Initial joint configuration", "Initial joint configuration", "Initial joint positions", "value", "0"),
    ("Initial joint velocities", "Initial joint velocities", "Initial joint velocities", "value", "0"),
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
        parts.append("Robot model = twoJointRigidBodyTree")
    elif _same(_v, "twoJointRigidBodyTree"):
        parts.append("Robot model = twoJointRigidBodyTree")
    elif _same(_v, "RigidBodyTree object"):
        parts.append("Robot model = RigidBodyTree object")
    else:
        parts.append("Robot model = " + _one(_v))
    # Motion Type：选择量，按文档取值分支
    _v = _get(values, "Motion Type")
    if _v is None:
        parts.append("Type of motion computed by motion model Computed Torque = Control")
    elif _same(_v, "Control"):
        parts.append("Type of motion computed by motion model Computed Torque = Control")
    elif _same(_v, "Independent Joint Motion"):
        parts.append("Type of motion computed by motion model Computed Torque = Independent Joint Motion")
    elif _same(_v, "PD Control"):
        parts.append("Type of motion computed by motion model Computed Torque = PD Control")
    elif _same(_v, "Open Loop Dynamics"):
        parts.append("Type of motion computed by motion model Computed Torque = Open Loop Dynamics")
    else:
        parts.append("Type of motion computed by motion model Computed Torque = " + _one(_v))
    # Specification format：选择量，按文档取值分支
    _v = _get(values, "Specification format")
    if _v is None:
        parts.append("Inputs to control robot Damping Ratio / Natural = Frequency")
    elif _same(_v, "Frequency"):
        parts.append("Inputs to control robot Damping Ratio / Natural = Frequency")
    elif _same(_v, "Step Response"):
        parts.append("Inputs to control robot Damping Ratio / Natural = Step Response")
    else:
        parts.append("Inputs to control robot Damping Ratio / Natural = " + _one(_v))
    # Damping ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping ratio")
    if _v in (None, ''):
        parts.append("Damping ratio of system = 1")
    else:
        parts.append("Damping ratio of system = " + _one(_v))
    # Natural frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Natural frequency")
    if _v in (None, ''):
        parts.append("Natural frequency of system = 10")
    else:
        parts.append("Natural frequency of system = " + _one(_v))
    # Settling time：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time")
    if _v in (None, ''):
        parts.append("Settling time of system = 0.59")
    else:
        parts.append("Settling time of system = " + _one(_v))
    # Overshoot：要填值或数据，取实例值或占位符
    _v = _get(values, "Overshoot")
    if _v in (None, ''):
        parts.append("System overshoot = 0.0")
    else:
        parts.append("System overshoot = " + _one(_v))
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain for PD = Control 100")
    else:
        parts.append("Proportional gain for PD = " + _one(_v))
    # Derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain")
    if _v in (None, ''):
        parts.append("Derivative gain for = PD control 10")
    else:
        parts.append("Derivative gain for = " + _one(_v))
    # Show external force input：开关量，if/else 分支
    _v = _get(values, "Show external force input")
    if _v is None:
        parts.append("Display FExt port = off")
    elif _on(_v):
        parts.append("Display FExt port = on")
    else:
        parts.append("Display FExt port = off")
    # Initial joint configuration：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial joint configuration")
    if _v in (None, ''):
        parts.append("Initial joint positions = 0")
    else:
        parts.append("Initial joint positions = " + _one(_v))
    # Initial joint velocities：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial joint velocities")
    if _v in (None, ''):
        parts.append("Initial joint velocities = 0")
    else:
        parts.append("Initial joint velocities = " + _one(_v))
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

