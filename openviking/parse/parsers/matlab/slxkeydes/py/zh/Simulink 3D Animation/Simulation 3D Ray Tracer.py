# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Ray_Tracer.md
"""块描述：Simulation 3D Ray Tracer（Simulink 3D Animation，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Ray Tracer"
TITLE = "Simulation 3D Ray Tracer"
TOOLBOX = "Simulink 3D Animation"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Ray_Tracer.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Core/Simulation_3D_Ray_Tracer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 3D 环境中实现射线追踪"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simulation 3D Ray Tracer 模块通过实现射线追踪来获取场景中对象的位置、表面法向、表面标识符和距离。您可以指定模块参数来配置射线原点、方向和长度，从而针对您的场景和测试方案调整射线追踪传感器模式。 提示 验证 Simulation 3D Scene Configuration 模块在 Simulation 3D Ray Tracer 模块之前执行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("HitLocations", "output", "命中位置 real-valued N(B+1) -by-3 array"),
    ("HitNormals", "output", "射线在命中位置处的法向 real-valued N(B+1) -by-3 array"),
    ("HitDistances", "output", "射线到命中位置的距离 real-valued N(B+1) -by-1 array"),
    ("SurfaceIds", "output", "命中表面的对象 ID integer-valued N(B+1) -by-1 vector | 0"),
    ("IsValidHit", "output", "命中标志 N -by-1 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor identifier", "Sensor identifier", "唯一传感器标识符", "value", "1"),
    ("Parent name", "Parent name", "父级名称 Scene Origin", "value", None),
    ("Coordinate system", "Coordinate system", "用于参与者变换的坐标系", "choice", "Default"),
    ("Mounting location", "Mounting location", "传感器安装位置", "value", "Origin"),
    ("Specify offset", "Specify offset", "指定相对于安装位置的偏移", "toggle", "off"),
    ("Relative translation [X, Y, Z]", "Relative translation [X, Y, Z]", "相对于安装位置的平移偏移量", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw]", "Relative rotation [Roll, Pitch, Yaw]", "相对于安装位置的旋转偏移量", "value", "[0, 0, 0]"),
    ("Ray origins", "Ray origins", "射线原点", "value", "zeros(10,3)"),
    ("Ray directions", "Ray directions", "归一化射线方向", "value", "ones(10,3)"),
    ("Max ray lengths", "Max ray lengths", "最大射线总长度", "value", "ones(10,1)*10"),
    ("Number of bounces", "Number of bounces", "每条射线的反弹次数", "value", "2"),
    ("Visualize trace line", "Visualize trace line", "可视化射线追踪", "toggle", "on"),
    ("Enable optimization", "Enable optimization", "启用优化", "toggle", "on"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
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
    # Sensor identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor identifier")
    if _v in (None, ''):
        parts.append("唯一传感器标识符 = 1")
    else:
        parts.append("唯一传感器标识符 = " + _one(_v))
    # Parent name：要填值或数据，取实例值或占位符
    _v = _get(values, "Parent name")
    if _v not in (None, ''):
        parts.append("父级名称 Scene Origin = " + _one(_v))
    # Coordinate system：选择量，按文档取值分支
    _v = _get(values, "Coordinate system")
    if _v is None:
        parts.append("用于参与者变换的坐标系 = Default")
    elif _same(_v, "Default"):
        parts.append("用于参与者变换的坐标系 = Default")
    elif _same(_v, "MATLAB"):
        parts.append("用于参与者变换的坐标系 = MATLAB")
    elif _same(_v, "ISO8855"):
        parts.append("用于参与者变换的坐标系 = ISO8855")
    elif _same(_v, "AERO"):
        parts.append("用于参与者变换的坐标系 = AERO")
    elif _same(_v, "VRML"):
        parts.append("用于参与者变换的坐标系 = VRML")
    elif _same(_v, "SAE"):
        parts.append("用于参与者变换的坐标系 = SAE")
    else:
        parts.append("用于参与者变换的坐标系 = " + _one(_v))
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v in (None, ''):
        parts.append("传感器安装位置 = Origin")
    else:
        parts.append("传感器安装位置 = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("指定相对于安装位置的偏移 = 关")
    elif _on(_v):
        parts.append("指定相对于安装位置的偏移 = 开")
    else:
        parts.append("指定相对于安装位置的偏移 = 关")
    # Relative translation [X, Y, Z]：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z]")
    if _v in (None, ''):
        parts.append("相对于安装位置的平移偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的平移偏移量 = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw]：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw]")
    if _v in (None, ''):
        parts.append("相对于安装位置的旋转偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的旋转偏移量 = " + _one(_v))
    # Ray origins：要填值或数据，取实例值或占位符
    _v = _get(values, "Ray origins")
    if _v in (None, ''):
        parts.append("射线原点 = zeros(10,3)")
    else:
        parts.append("射线原点 = " + _one(_v))
    # Ray directions：要填值或数据，取实例值或占位符
    _v = _get(values, "Ray directions")
    if _v in (None, ''):
        parts.append("归一化射线方向 = ones(10,3)")
    else:
        parts.append("归一化射线方向 = " + _one(_v))
    # Max ray lengths：要填值或数据，取实例值或占位符
    _v = _get(values, "Max ray lengths")
    if _v in (None, ''):
        parts.append("最大射线总长度 = ones(10,1)*10")
    else:
        parts.append("最大射线总长度 = " + _one(_v))
    # Number of bounces：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bounces")
    if _v in (None, ''):
        parts.append("每条射线的反弹次数 = 2")
    else:
        parts.append("每条射线的反弹次数 = " + _one(_v))
    # Visualize trace line：开关量，if/else 分支
    _v = _get(values, "Visualize trace line")
    if _v is None:
        parts.append("可视化射线追踪 = 开")
    elif _on(_v):
        parts.append("可视化射线追踪 = 开")
    else:
        parts.append("可视化射线追踪 = 关")
    # Enable optimization：开关量，if/else 分支
    _v = _get(values, "Enable optimization")
    if _v is None:
        parts.append("启用优化 = 开")
    elif _on(_v):
        parts.append("启用优化 = 开")
    else:
        parts.append("启用优化 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))

