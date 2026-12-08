# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Robotics System Toolbox/Simulation 3D/Simulation_3D_Robot.md
"""块描述：Simulation 3D Robot（Robotics System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Robot"
TITLE = "Simulation 3D Robot"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Robotics System Toolbox/Simulation 3D/Simulation_3D_Robot.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement robot in 3D environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Robot block requires Simulink® 3D Animation™. The Simulation 3D Robot implements a robot in a 3D simulation environment using Unreal Engine®."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Config", "input", "Robot input joint configuration vector"),
    ("Translation", "input", "Robot base translation vector"),
    ("Rotation", "input", "Robot base rotation vector"),
    ("TargetActor", "input", "Name of target actor to grasp fixed-sized string scalar | variable-sized uint8 array"),
    ("ActivateTargetGrasp", "input", "Grasp target actor boolean"),
    ("GraspRegionTranslation", "input", "Translational distance needed to automatically grasp target actor vector"),
    ("GraspRegionRotation", "input", "Rotational distance needed to automatically grasp target actor vector"),
    ("TargetEETranslation", "input", "Translational difference between end effector and target actor vector"),
    ("TargetEERotation", "input", "Rotational difference between end effector and target actor vector"),
    ("GroundTruthConfiguration", "output", "Ground truth for robot configuration vector"),
    ("IsTargetGrasped", "output", "Target actor grasped status boolean"),
    ("GroundTruthTranslation", "output", "Robot input joint configuration vector"),
    ("GroundTruthRotation", "output", "Robot input joint configuration vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input type", "Input type", "Robot model source RigidBodyTree", "choice", "Object"),
    ("Rigid body tree", "Rigid body tree", "Robot rigid body tree model", "choice", "twoJointRigidBodyTree"),
    ("Actor name", "Actor name", "Name of actor to represent robot in Unreal Engine scene", "value", "SimulinkRobot1"),
    ("Use existing Simulink 3D actor specified in the actor name prompt", "Use existing Simulink 3D actor specified in the actor name prompt", "Use an existing actor in the Unreal Engine scene to represent the robot", "toggle", "off"),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Initial base translation", "Initial base translation", "Initial translation of robot base [0 0 0]", "value", None),
    ("Initial base rotation", "Initial base rotation", "Initial rotation of robot base [0 0 0]", "value", None),
    ("Initial joint configuration", "Initial joint configuration", "Initial joint configuration", "value", "[0 0]"),
    ("End effector", "End effector", "End-effector body name tool", "value", None),
    ("End effector to target actor offset as an input signal", "End effector to target actor offset as an input signal", "off", "choice", "on"),
    ("End effector to target actor translation", "End effector to target actor translation", "", "choice", "[0 0 0]"),
    ("End effector to target actor rotation", "End effector to target actor rotation", "", "choice", "[0 0 0]"),
    ("Enable region-based target actor grasp approach", "Enable region-based target actor grasp approach", "Grasp target actors automatically when target actors are within specified bounds of end effector", "toggle", "off"),
    ("Enable target actor grasp region as an input signal", "Enable target actor grasp region as an input signal", "Specify regions for grasping target actor at input ports", "toggle", "off"),
    ("End effector to target actor grasp region translation difference", "End effector to target actor grasp region translation difference", "Translation difference of grasp region [0.2 0.2 0.2]", "value", None),
    ("End effector to target actor grasp region rotation difference", "End effector to target actor grasp region rotation difference", "Rotation difference of grasp region [0 0 0]", "value", None),
    ("Enable visual geometry visualization in 3D scene", "Enable visual geometry visualization in 3D scene", "Add rigid body tree visual geometry in 3D visualization environment", "toggle", "on"),
    ("Enable collision geometry visualization in 3D scene", "Enable collision geometry visualization in 3D scene", "Visualize rigid body tree collision geometry in 3D visualization environment", "toggle", "off"),
    ("Collision geometry color", "Collision geometry color", "Color of the rigid body tree collision geometry", "value", "[0 1 0]"),
    ("Collision geometry transparency", "Collision geometry transparency", "Transparency of the rigid body tree collision geometry", "value", "0.1"),
    ("Enable config input signal", "Enable config input signal", "Specify desired robot configurations at input port", "toggle", "on"),
    ("Enable grasp settings input signals", "Enable grasp settings input signals", "off", "choice", "on"),
    ("Enable translation and rotation input signals", "Enable translation and rotation input signals", "Specify translation and rotation of robot base at input ports", "toggle", "off"),
    ("Enable ground truth config output signal", "Enable ground truth config output signal", "Output ground truth configuration", "toggle", "off"),
    ("Enable target grasped status output signal", "Enable target grasped status output signal", "Output grasp status", "toggle", "off"),
    ("Enable ground truth translation and rotation output signal", "Enable ground truth translation and rotation output signal", "Output ground truth pose of robot base", "toggle", "off"),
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
    # Input type：选择量，按文档取值分支
    _v = _get(values, "Input type")
    if _v is None:
        parts.append("Robot model source RigidBodyTree = Object")
    elif _same(_v, "Object"):
        parts.append("Robot model source RigidBodyTree = Object")
    elif _same(_v, "Robot Library"):
        parts.append("Robot model source RigidBodyTree = Robot Library")
    else:
        parts.append("Robot model source RigidBodyTree = " + _one(_v))
    # Rigid body tree：选择量，按文档取值分支
    _v = _get(values, "Rigid body tree")
    if _v is None:
        parts.append("Robot rigid body tree model = twoJointRigidBodyTree")
    elif _same(_v, "twoJointRigidBodyTree"):
        parts.append("Robot rigid body tree model = twoJointRigidBodyTree")
    elif _same(_v, "rigidBodyTree object"):
        parts.append("Robot rigid body tree model = rigidBodyTree object")
    elif _same(_v, "Robot name in Robot Library"):
        parts.append("Robot rigid body tree model = Robot name in Robot Library")
    else:
        parts.append("Robot rigid body tree model = " + _one(_v))
    # Actor name：要填值或数据，取实例值或占位符
    _v = _get(values, "Actor name")
    if _v in (None, ''):
        parts.append("Name of actor to represent robot in Unreal Engine scene = SimulinkRobot1")
    else:
        parts.append("Name of actor to represent robot in Unreal Engine scene = " + _one(_v))
    # Use existing Simulink 3D actor specified in the actor name prompt：开关量，if/else 分支
    _v = _get(values, "Use existing Simulink 3D actor specified in the actor name prompt")
    if _v is None:
        parts.append("Use an existing actor in the Unreal Engine scene to represent the robot = off")
    elif _on(_v):
        parts.append("Use an existing actor in the Unreal Engine scene to represent the robot = on")
    else:
        parts.append("Use an existing actor in the Unreal Engine scene to represent the robot = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Initial base translation：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial base translation")
    if _v not in (None, ''):
        parts.append("Initial translation of robot base [0 0 0] = " + _one(_v))
    # Initial base rotation：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial base rotation")
    if _v not in (None, ''):
        parts.append("Initial rotation of robot base [0 0 0] = " + _one(_v))
    # Initial joint configuration：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial joint configuration")
    if _v in (None, ''):
        parts.append("Initial joint configuration = [0 0]")
    else:
        parts.append("Initial joint configuration = " + _one(_v))
    # End effector：要填值或数据，取实例值或占位符
    _v = _get(values, "End effector")
    if _v not in (None, ''):
        parts.append("End-effector body name tool = " + _one(_v))
    # End effector to target actor offset as an input signal：选择量，按文档取值分支
    _v = _get(values, "End effector to target actor offset as an input signal")
    if _v is None:
        parts.append("off = on")
    elif _same(_v, "on"):
        parts.append("off = on")
    else:
        parts.append("off = " + _one(_v))
    # End effector to target actor translation：选择量，按文档取值分支
    _v = _get(values, "End effector to target actor translation")
    if _v is None:
        parts.append("End effector to target actor translation = [0 0 0]")
    elif _same(_v, "[0 0 0]"):
        parts.append("End effector to target actor translation = [0 0 0]")
    else:
        parts.append("End effector to target actor translation = " + _one(_v))
    # End effector to target actor rotation：选择量，按文档取值分支
    _v = _get(values, "End effector to target actor rotation")
    if _v is None:
        parts.append("End effector to target actor rotation = [0 0 0]")
    elif _same(_v, "[0 0 0]"):
        parts.append("End effector to target actor rotation = [0 0 0]")
    else:
        parts.append("End effector to target actor rotation = " + _one(_v))
    # Enable region-based target actor grasp approach：开关量，if/else 分支
    _v = _get(values, "Enable region-based target actor grasp approach")
    if _v is None:
        parts.append("Grasp target actors automatically when target actors are within specified bounds of end effector = off")
    elif _on(_v):
        parts.append("Grasp target actors automatically when target actors are within specified bounds of end effector = on")
    else:
        parts.append("Grasp target actors automatically when target actors are within specified bounds of end effector = off")
    # Enable target actor grasp region as an input signal：开关量，if/else 分支
    _v = _get(values, "Enable target actor grasp region as an input signal")
    if _v is None:
        parts.append("Specify regions for grasping target actor at input ports = off")
    elif _on(_v):
        parts.append("Specify regions for grasping target actor at input ports = on")
    else:
        parts.append("Specify regions for grasping target actor at input ports = off")
    # End effector to target actor grasp region translation difference：要填值或数据，取实例值或占位符
    _v = _get(values, "End effector to target actor grasp region translation difference")
    if _v not in (None, ''):
        parts.append("Translation difference of grasp region [0.2 0.2 0.2] = " + _one(_v))
    # End effector to target actor grasp region rotation difference：要填值或数据，取实例值或占位符
    _v = _get(values, "End effector to target actor grasp region rotation difference")
    if _v not in (None, ''):
        parts.append("Rotation difference of grasp region [0 0 0] = " + _one(_v))
    # Enable visual geometry visualization in 3D scene：开关量，if/else 分支
    _v = _get(values, "Enable visual geometry visualization in 3D scene")
    if _v is None:
        parts.append("Add rigid body tree visual geometry in 3D visualization environment = on")
    elif _on(_v):
        parts.append("Add rigid body tree visual geometry in 3D visualization environment = on")
    else:
        parts.append("Add rigid body tree visual geometry in 3D visualization environment = off")
    # Enable collision geometry visualization in 3D scene：开关量，if/else 分支
    _v = _get(values, "Enable collision geometry visualization in 3D scene")
    if _v is None:
        parts.append("Visualize rigid body tree collision geometry in 3D visualization environment = off")
    elif _on(_v):
        parts.append("Visualize rigid body tree collision geometry in 3D visualization environment = on")
    else:
        parts.append("Visualize rigid body tree collision geometry in 3D visualization environment = off")
    # Collision geometry color：要填值或数据，取实例值或占位符
    _v = _get(values, "Collision geometry color")
    if _v in (None, ''):
        parts.append("Color of the rigid body tree collision geometry = [0 1 0]")
    else:
        parts.append("Color of the rigid body tree collision geometry = " + _one(_v))
    # Collision geometry transparency：要填值或数据，取实例值或占位符
    _v = _get(values, "Collision geometry transparency")
    if _v in (None, ''):
        parts.append("Transparency of the rigid body tree collision geometry = 0.1")
    else:
        parts.append("Transparency of the rigid body tree collision geometry = " + _one(_v))
    # Enable config input signal：开关量，if/else 分支
    _v = _get(values, "Enable config input signal")
    if _v is None:
        parts.append("Specify desired robot configurations at input port = on")
    elif _on(_v):
        parts.append("Specify desired robot configurations at input port = on")
    else:
        parts.append("Specify desired robot configurations at input port = off")
    # Enable grasp settings input signals：选择量，按文档取值分支
    _v = _get(values, "Enable grasp settings input signals")
    if _v is None:
        parts.append("off = on")
    elif _same(_v, "on"):
        parts.append("off = on")
    else:
        parts.append("off = " + _one(_v))
    # Enable translation and rotation input signals：开关量，if/else 分支
    _v = _get(values, "Enable translation and rotation input signals")
    if _v is None:
        parts.append("Specify translation and rotation of robot base at input ports = off")
    elif _on(_v):
        parts.append("Specify translation and rotation of robot base at input ports = on")
    else:
        parts.append("Specify translation and rotation of robot base at input ports = off")
    # Enable ground truth config output signal：开关量，if/else 分支
    _v = _get(values, "Enable ground truth config output signal")
    if _v is None:
        parts.append("Output ground truth configuration = off")
    elif _on(_v):
        parts.append("Output ground truth configuration = on")
    else:
        parts.append("Output ground truth configuration = off")
    # Enable target grasped status output signal：开关量，if/else 分支
    _v = _get(values, "Enable target grasped status output signal")
    if _v is None:
        parts.append("Output grasp status = off")
    elif _on(_v):
        parts.append("Output grasp status = on")
    else:
        parts.append("Output grasp status = off")
    # Enable ground truth translation and rotation output signal：开关量，if/else 分支
    _v = _get(values, "Enable ground truth translation and rotation output signal")
    if _v is None:
        parts.append("Output ground truth pose of robot base = off")
    elif _on(_v):
        parts.append("Output ground truth pose of robot base = on")
    else:
        parts.append("Output ground truth pose of robot base = off")

