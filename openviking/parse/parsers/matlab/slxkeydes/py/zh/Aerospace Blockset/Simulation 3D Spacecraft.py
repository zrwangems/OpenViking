# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Spacecraft.md
"""块描述：Simulation 3D Spacecraft（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Spacecraft"
TITLE = "Simulation 3D Spacecraft"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Spacecraft.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 3D 环境中实现航天器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "注意 使用 Simulation 3D Spacecraft 模块仿真模型需要 Simulink® 3D Animation™。 Simulation 3D Spacecraft 模块在 3D 可视化环境中实现航天器，通过平移和旋转来放置航天器。 要使用此模块，您的模型必须包含 Simulation 3D Scene Configuration 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "input", "航天器平移 10-by-3 array | 20-by-3 array"),
    ("Rotation", "input", "航天器旋转 10-by-3 array | 20-by-3 array"),
    ("Scale", "input", "网格比例 [1 1 1] | 1-by-3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "航天器类型", "choice", "CubeSat"),
    ("Path to CubeSat mesh", "Path to CubeSat mesh", "CubeSat 网格的路径", "value", "CubeSat mesh /MathWorksAerospaceContent/Vehicles/Spacecraft/CubeSat/Mesh/SK_CubeSat.SK_CubeSat"),
    ("Path to SmallSat mesh", "Path to SmallSat mesh", "SmallSat 网格的路径", "value", "SmallSat mesh /MathWorksAerospaceContent/Vehicles/Spacecraft/SmallSat/Mesh/SK_SmallSat.SK_SmallSat"),
    ("Name", "Name", "航天器名称", "value", "SimulinkVehicle1"),
    ("Initial translation (m)", "Initial translation (m)", "航天器的初始平移", "value", "zeros(10,3)"),
    ("Initial rotation (rad)", "Initial rotation (rad)", "航天器的初始旋转", "value", "zeros(10,3)"),
    ("Scale source", "Scale source", "Scale source", "choice", "Dialog"),
    ("Initial scale", "Initial scale", "Initial mesh scale", "value", "[1 1 1]"),
    ("Scale", "Scale", "网格比例", "value", "[1 1 1]"),
    ("Sample time", "Sample time", "采样时间", "value", "0.02"),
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
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("航天器类型 = CubeSat")
    elif _same(_v, "CubeSat"):
        parts.append("航天器类型 = CubeSat")
    elif _same(_v, "SmallSat"):
        parts.append("航天器类型 = SmallSat")
    else:
        parts.append("航天器类型 = " + _one(_v))
    # Path to CubeSat mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to CubeSat mesh")
    if _v in (None, ''):
        parts.append("CubeSat 网格的路径 = /MathWorksAerospaceContent/Vehicles/Spacecraft/CubeSat/Mesh/SK_CubeSat.SK_CubeSat")
    else:
        parts.append("CubeSat 网格的路径 = " + _one(_v))
    # Path to SmallSat mesh：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to SmallSat mesh")
    if _v in (None, ''):
        parts.append("SmallSat 网格的路径 = /MathWorksAerospaceContent/Vehicles/Spacecraft/SmallSat/Mesh/SK_SmallSat.SK_SmallSat")
    else:
        parts.append("SmallSat 网格的路径 = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("航天器名称 = SimulinkVehicle1")
    else:
        parts.append("航天器名称 = " + _one(_v))
    # Initial translation (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial translation (m)")
    if _v in (None, ''):
        parts.append("航天器的初始平移 = zeros(10,3)")
    else:
        parts.append("航天器的初始平移 = " + _one(_v))
    # Initial rotation (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation (rad)")
    if _v in (None, ''):
        parts.append("航天器的初始旋转 = zeros(10,3)")
    else:
        parts.append("航天器的初始旋转 = " + _one(_v))
    # Scale source：选择量，按文档取值分支
    _v = _get(values, "Scale source")
    if _v is None:
        parts.append("Scale source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Scale source = Dialog")
    elif _same(_v, "Port"):
        parts.append("Scale source = Port")
    else:
        parts.append("Scale source = " + _one(_v))
    # Initial scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial scale")
    if _v in (None, ''):
        parts.append("Initial mesh scale = [1 1 1]")
    else:
        parts.append("Initial mesh scale = " + _one(_v))
    # Scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale")
    if _v in (None, ''):
        parts.append("网格比例 = [1 1 1]")
    else:
        parts.append("网格比例 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = 0.02")
    else:
        parts.append("采样时间 = " + _one(_v))

