# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Robotics System Toolbox/Manipulator Algorithms/Joint_Space_Motion_Model.md
"""块描述：Joint Space Motion Model（Robotics System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Joint Space Motion Model"
TITLE = "Joint Space Motion Model"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Robotics System Toolbox/Manipulator Algorithms/Joint_Space_Motion_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据关节空间输入对刚体树运动进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Joint Space Motion Model 模块对机械臂的闭环关节空间运动进行建模，该机械臂指定为 rigidBodyTree 对象。运动模型行为由 Motion Type 参数定义。 有关运动方程的更多详细信息，请参阅“关节空间运动模型”。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("qRef", "input", "关节位置 n -element vector"),
    ("qRefDot", "input", "关节速度 n -element vector"),
    ("qRefDDot", "input", "关节加速度 n -element vector"),
    ("FExt", "input", "作用在系统上的外力 6-by- m matrix"),
    ("q", "output", "关节位置 n -element vector"),
    ("qd", "output", "关节速度 n -element vector"),
    ("qdd", "output", "关节加速度 n -element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rigid body tree", "Rigid body tree", "机器人模型", "choice", "twoJointRigidBodyTree"),
    ("Motion Type", "Motion Type", "运动模型计算的运动类型 Computed Torque", "choice", "Control"),
    ("Specification format", "Specification format", "用于控制机器人的输入 Damping Ratio / Natural", "choice", "Frequency"),
    ("Damping ratio", "Damping ratio", "系统的阻尼比", "value", "1"),
    ("Natural frequency", "Natural frequency", "系统的固有频率", "value", "10"),
    ("Settling time", "Settling time", "系统的稳定时间", "value", "0.59"),
    ("Overshoot", "Overshoot", "系统超调量", "value", "0.0"),
    ("Proportional gain", "Proportional gain", "PD", "value", "Control 100"),
    ("Derivative gain", "Derivative gain", "用于", "value", "PD control 10"),
    ("Show external force input", "Show external force input", "显示 FExt 端口", "toggle", "off"),
    ("Initial joint configuration", "Initial joint configuration", "初始关节位置", "value", "0"),
    ("Initial joint velocities", "Initial joint velocities", "初始关节速度", "value", "0"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
        parts.append("机器人模型 = twoJointRigidBodyTree")
    elif _same(_v, "twoJointRigidBodyTree"):
        parts.append("机器人模型 = twoJointRigidBodyTree")
    elif _same(_v, "RigidBodyTree object"):
        parts.append("机器人模型 = RigidBodyTree object")
    else:
        parts.append("机器人模型 = " + _one(_v))
    # Motion Type：选择量，按文档取值分支
    _v = _get(values, "Motion Type")
    if _v is None:
        parts.append("运动模型计算的运动类型 Computed Torque = Control")
    elif _same(_v, "Control"):
        parts.append("运动模型计算的运动类型 Computed Torque = Control")
    elif _same(_v, "Independent Joint Motion"):
        parts.append("运动模型计算的运动类型 Computed Torque = Independent Joint Motion")
    elif _same(_v, "PD Control"):
        parts.append("运动模型计算的运动类型 Computed Torque = PD Control")
    elif _same(_v, "Open Loop Dynamics"):
        parts.append("运动模型计算的运动类型 Computed Torque = Open Loop Dynamics")
    else:
        parts.append("运动模型计算的运动类型 Computed Torque = " + _one(_v))
    # Specification format：选择量，按文档取值分支
    _v = _get(values, "Specification format")
    if _v is None:
        parts.append("用于控制机器人的输入 Damping Ratio / Natural = Frequency")
    elif _same(_v, "Frequency"):
        parts.append("用于控制机器人的输入 Damping Ratio / Natural = Frequency")
    elif _same(_v, "Step Response"):
        parts.append("用于控制机器人的输入 Damping Ratio / Natural = Step Response")
    else:
        parts.append("用于控制机器人的输入 Damping Ratio / Natural = " + _one(_v))
    # Damping ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping ratio")
    if _v in (None, ''):
        parts.append("系统的阻尼比 = 1")
    else:
        parts.append("系统的阻尼比 = " + _one(_v))
    # Natural frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Natural frequency")
    if _v in (None, ''):
        parts.append("系统的固有频率 = 10")
    else:
        parts.append("系统的固有频率 = " + _one(_v))
    # Settling time：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time")
    if _v in (None, ''):
        parts.append("系统的稳定时间 = 0.59")
    else:
        parts.append("系统的稳定时间 = " + _one(_v))
    # Overshoot：要填值或数据，取实例值或占位符
    _v = _get(values, "Overshoot")
    if _v in (None, ''):
        parts.append("系统超调量 = 0.0")
    else:
        parts.append("系统超调量 = " + _one(_v))
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("PD = Control 的比例增益 100")
    else:
        parts.append("PD = " + _one(_v))
    # Derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain")
    if _v in (None, ''):
        parts.append("用于 = PD 控制的微分增益 10")
    else:
        parts.append("用于 = " + _one(_v))
    # Show external force input：开关量，if/else 分支
    _v = _get(values, "Show external force input")
    if _v is None:
        parts.append("显示 FExt 端口 = 关")
    elif _on(_v):
        parts.append("显示 FExt 端口 = 开")
    else:
        parts.append("显示 FExt 端口 = 关")
    # Initial joint configuration：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial joint configuration")
    if _v in (None, ''):
        parts.append("初始关节位置 = 0")
    else:
        parts.append("初始关节位置 = " + _one(_v))
    # Initial joint velocities：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial joint velocities")
    if _v in (None, ''):
        parts.append("初始关节速度 = 0")
    else:
        parts.append("初始关节速度 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

