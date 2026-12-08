# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink 3D Animation/Simulation 3D/Actors/Simulation_3D_Actor.md
"""块描述：Simulation 3D Actor（Simulink 3D Animation，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Actor"
TITLE = "Simulation 3D Actor"
TOOLBOX = "Simulink 3D Animation"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink 3D Animation/Simulation 3D/Actors/Simulation_3D_Actor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 3D 环境中创建角色"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simulation 3D Actor 模块在 Unreal Engine® 环境中实现一个角色。您可以使用此模块指定角色名称和源文件，设置角色在仿真期间的创建方式和行为，并初始化该角色。该模块会创建一个可移动角色。此外，您还可以创建其他 sim3d 角色对象，并将其作为此角色的子级添加到 3D 环境中。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Instance", "input", "角色的实例编号 real integer"),
    ("Valid", "output", "指定角色的有效性 false | true"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Actor Name", "Actor Name", "角色名称", "choice", "Sim3dActor1"),
    ("Parent Name", "Parent Name", "角色的父级 Scene", "choice", "Origin"),
    ("Operation", "Operation", "模块的操作模式", "choice", "Create at setup"),
    ("Path to source file", "Path to source file", "角色来源文件 string", "value", None),
    ("Initialization script", "Initialization script", "用于初始化角色的代码 MATLAB script", "value", None),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
    ("Translation", "Translation", "相对平移", "value", "[0,0,0]"),
    ("Rotation", "Rotation", "相对旋转", "value", "[0,0,0]"),
    ("Scale", "Scale", "相对缩放", "value", "[1,1,1]"),
    ("Input ports", "Input ports", "用户选择的输入端口列表 text area", "value", None),
    ("Output ports", "Output ports", "用户选择的输出端口列表 text area", "value", None),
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
    # Actor Name：选择量，按文档取值分支
    _v = _get(values, "Actor Name")
    if _v is None:
        parts.append("角色名称 = Sim3dActor1")
    elif _same(_v, "Sim3dActor1"):
        parts.append("角色名称 = Sim3dActor1")
    elif _same(_v, "string"):
        parts.append("角色名称 = string")
    else:
        parts.append("角色名称 = " + _one(_v))
    # Parent Name：选择量，按文档取值分支
    _v = _get(values, "Parent Name")
    if _v is None:
        parts.append("角色的父级 Scene = Origin")
    elif _same(_v, "Origin"):
        parts.append("角色的父级 Scene = Origin")
    elif _same(_v, "string"):
        parts.append("角色的父级 Scene = string")
    else:
        parts.append("角色的父级 Scene = " + _one(_v))
    # Operation：选择量，按文档取值分支
    _v = _get(values, "Operation")
    if _v is None:
        parts.append("模块的操作模式 = Create at setup")
    elif _same(_v, "Create at setup"):
        parts.append("模块的操作模式 = Create at setup")
    elif _same(_v, "Create at step"):
        parts.append("模块的操作模式 = Create at step")
    elif _same(_v, "Reference by name"):
        parts.append("模块的操作模式 = Reference by name")
    elif _same(_v, "Reference by instance number"):
        parts.append("模块的操作模式 = Reference by instance number")
    else:
        parts.append("模块的操作模式 = " + _one(_v))
    # Path to source file：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to source file")
    if _v not in (None, ''):
        parts.append("角色来源文件 string = " + _one(_v))
    # Initialization script：要填值或数据，取实例值或占位符
    _v = _get(values, "Initialization script")
    if _v not in (None, ''):
        parts.append("用于初始化角色的代码 MATLAB script = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Translation：要填值或数据，取实例值或占位符
    _v = _get(values, "Translation")
    if _v in (None, ''):
        parts.append("相对平移 = [0,0,0]")
    else:
        parts.append("相对平移 = " + _one(_v))
    # Rotation：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation")
    if _v in (None, ''):
        parts.append("相对旋转 = [0,0,0]")
    else:
        parts.append("相对旋转 = " + _one(_v))
    # Scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale")
    if _v in (None, ''):
        parts.append("相对缩放 = [1,1,1]")
    else:
        parts.append("相对缩放 = " + _one(_v))
    # Input ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Input ports")
    if _v not in (None, ''):
        parts.append("用户选择的输入端口列表 text area = " + _one(_v))
    # Output ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Output ports")
    if _v not in (None, ''):
        parts.append("用户选择的输出端口列表 text area = " + _one(_v))

