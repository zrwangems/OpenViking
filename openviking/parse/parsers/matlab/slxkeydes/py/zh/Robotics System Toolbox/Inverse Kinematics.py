# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Robotics System Toolbox/Manipulator Algorithms/Inverse_Kinematics.md
"""块描述：Inverse Kinematics（Robotics System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Inverse Kinematics"
TITLE = "Inverse Kinematics"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Robotics System Toolbox/Manipulator Algorithms/Inverse_Kinematics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算关节位形以实现末端执行器位姿"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Inverse Kinematics 模块使用逆运动学（IK）求解器，基于指定的刚体树模型计算所需末端执行器位姿的关节位形。使用 rigidBodyTree 类为机器人创建刚体树模型。刚体树模型定义求解器所遵循的所有关节约束。 在模块封装内指定 RigidBodyTree 参数和所需末端执行器。还可以在 Solver Parameters 选项卡中调整算法参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pose", "input", "末端执行器位姿 4-by-4 homogeneous transform"),
    ("Weights", "input", "位姿容差的权重 six-element vector"),
    ("InitialGuess", "input", "机器人位形的初始猜测 vector"),
    ("Config", "output", "机器人位形解 vector"),
    ("Info", "output", "解信息 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rigid body tree", "Rigid body tree", "刚体树模型", "choice", "twoJointRigidBodyTree"),
    ("End effector", "End effector", "末端执行器名称", "choice", "'tool'"),
    ("Show solution diagnostic outputs", "Show solution diagnostic outputs", "启用 Info 端口", "toggle", "on"),
    ("Solver", "Solver", "求解逆运动学的算法 BFGS Gradient", "choice", "Projection"),
    ("Enforce joint limits", "Enforce joint limits", "强制实施刚体树关节限位", "toggle", "on"),
    ("Maximum iterations", "Maximum iterations", "最大迭代次数", "value", "1500"),
    ("Maximum time", "Maximum time", "最大秒数", "value", "10"),
    ("Gradient tolerance", "Gradient tolerance", "代价函数梯度的阈值", "value", "1e-7"),
    ("Solution tolerance", "Solution tolerance", "位姿误差阈值", "value", "1e-6"),
    ("Step tolerance", "Step tolerance", "最小步长", "value", "1e-14"),
    ("Error change tolerance", "Error change tolerance", "位姿误差变化阈值", "value", "1e-12"),
    ("Use error damping", "Use error damping", "启用误差阻尼", "toggle", "on"),
    ("Damping bias", "Damping bias", "代价函数上的阻尼", "value", "0.0025"),
    ("Constraint tolerance", "Constraint tolerance", "约束违反量阈值", "value", "1e-6"),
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
        parts.append("刚体树模型 = twoJointRigidBodyTree")
    elif _same(_v, "twoJointRigidBodyTree"):
        parts.append("刚体树模型 = twoJointRigidBodyTree")
    elif _same(_v, "rigidBodyTree object"):
        parts.append("刚体树模型 = rigidBodyTree object")
    else:
        parts.append("刚体树模型 = " + _one(_v))
    # End effector：选择量，按文档取值分支
    _v = _get(values, "End effector")
    if _v is None:
        parts.append("末端执行器名称 = 'tool'")
    elif _same(_v, "'tool'"):
        parts.append("末端执行器名称 = 'tool'")
    elif _same(_v, "Select body"):
        parts.append("末端执行器名称 = Select body")
    else:
        parts.append("末端执行器名称 = " + _one(_v))
    # Show solution diagnostic outputs：开关量，if/else 分支
    _v = _get(values, "Show solution diagnostic outputs")
    if _v is None:
        parts.append("启用 Info 端口 = 开")
    elif _on(_v):
        parts.append("启用 Info 端口 = 开")
    else:
        parts.append("启用 Info 端口 = 关")
    # Solver：选择量，按文档取值分支
    _v = _get(values, "Solver")
    if _v is None:
        parts.append("求解逆运动学的算法 BFGS Gradient = Projection")
    elif _same(_v, "Projection"):
        parts.append("求解逆运动学的算法 BFGS Gradient = Projection")
    elif _same(_v, "Levenberg-Marquardt"):
        parts.append("求解逆运动学的算法 BFGS Gradient = Levenberg-Marquardt")
    elif _same(_v, "fminconsqp"):
        parts.append("求解逆运动学的算法 BFGS Gradient = fminconsqp")
    else:
        parts.append("求解逆运动学的算法 BFGS Gradient = " + _one(_v))
    # Enforce joint limits：开关量，if/else 分支
    _v = _get(values, "Enforce joint limits")
    if _v is None:
        parts.append("强制实施刚体树关节限位 = 开")
    elif _on(_v):
        parts.append("强制实施刚体树关节限位 = 开")
    else:
        parts.append("强制实施刚体树关节限位 = 关")
    # Maximum iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iterations")
    if _v in (None, ''):
        parts.append("最大迭代次数 = 1500")
    else:
        parts.append("最大迭代次数 = " + _one(_v))
    # Maximum time：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum time")
    if _v in (None, ''):
        parts.append("最大秒数 = 10")
    else:
        parts.append("最大秒数 = " + _one(_v))
    # Gradient tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Gradient tolerance")
    if _v in (None, ''):
        parts.append("代价函数梯度的阈值 = 1e-7")
    else:
        parts.append("代价函数梯度的阈值 = " + _one(_v))
    # Solution tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Solution tolerance")
    if _v in (None, ''):
        parts.append("位姿误差阈值 = 1e-6")
    else:
        parts.append("位姿误差阈值 = " + _one(_v))
    # Step tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Step tolerance")
    if _v in (None, ''):
        parts.append("最小步长 = 1e-14")
    else:
        parts.append("最小步长 = " + _one(_v))
    # Error change tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Error change tolerance")
    if _v in (None, ''):
        parts.append("位姿误差变化阈值 = 1e-12")
    else:
        parts.append("位姿误差变化阈值 = " + _one(_v))
    # Use error damping：开关量，if/else 分支
    _v = _get(values, "Use error damping")
    if _v is None:
        parts.append("启用误差阻尼 = 开")
    elif _on(_v):
        parts.append("启用误差阻尼 = 开")
    else:
        parts.append("启用误差阻尼 = 关")
    # Damping bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping bias")
    if _v in (None, ''):
        parts.append("代价函数上的阻尼 = 0.0025")
    else:
        parts.append("代价函数上的阻尼 = " + _one(_v))
    # Constraint tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint tolerance")
    if _v in (None, ''):
        parts.append("约束违反量阈值 = 1e-6")
    else:
        parts.append("约束违反量阈值 = " + _one(_v))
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

