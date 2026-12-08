# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Model Predictive Control Toolbox/Automated Driving/Path_Following_Control_System.md
"""块描述：Path following control (PFC) system（Model Predictive Control Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Path following control (PFC) system"
TITLE = "Path Following Control System"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/Automated Driving/Path_Following_Control_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用自适应模型预测控制器仿真路径跟随控制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Path Following Control System 模块仿真路径跟随控制 (PFC) 系统，该系统使自车沿直线或弯曲道路的中心行驶，同时跟踪设定速度并与前车保持安全距离。为此，控制器调整自车的纵向加速度和前轮转向角。该模块使用自适应模型预测控制 (MPC)，在满足安全距离、速度、加速度和转向角约束的同时计算最优控制动作。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Set velocity", "input", "自车速度设定值 nonnegative scalar"),
    ("Time gap", "input", "安全时距 nonnegative scalar"),
    ("Relative distance", "input", "前车与自车之间的距离 positive scalar"),
    ("Relative velocity", "input", "前车与自车之间的速度差 scalar"),
    ("Longitudinal velocity", "input", "自车速度 nonnegative scalar"),
    ("Curvature", "input", "道路曲率 scalar | vector"),
    ("Lateral deviation", "input", "自车横向偏差 scalar"),
    ("Relative yaw angle", "input", "相对于车道中心线的角度 scalar"),
    ("Minimum longitudinal acceleration", "input", "自车最小加速度 scalar"),
    ("Maximum longitudinal acceleration", "input", "自车最大加速度 scalar"),
    ("Minimum steering angle", "input", "最小前轮转向角 scalar"),
    ("Maximum steering angle", "input", "最大前轮转向角 scalar"),
    ("Enable optimization", "input", "控制器优化启用信号 scalar"),
    ("External control signal", "input", "施加到自车的控制信号 vector of length two"),
    ("Vehicle dynamics matrix A", "input", "自车预测模型的状态矩阵 square matrix"),
    ("Vehicle dynamics matrix B", "input", "自车预测模型的输入到状态矩阵 matrix with two columns"),
    ("Vehicle dynamics matrix C", "input", "自车预测模型的状态到输出矩阵 matrix with three rows"),
    ("Longitudinal acceleration", "output", "加速度控制信号 scalar"),
    ("Steering angle", "output", "前轮转向角控制信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use vehicle parameters", "Use vehicle parameters", "使用车辆属性定义自车模型", "toggle", "on"),
    ("Use vehicle model", "Use vehicle model", "使用状态空间矩阵定义自车模型", "toggle", "off"),
    ("Total mass", "Total mass", "自车质量", "value", "1575"),
    ("Yaw moment of inertia", "Yaw moment of inertia", "绕自车垂直轴的转动惯量", "value", "2875"),
    ("Longitudinal distance from center of gravity to front tires", "Longitudinal distance from center of gravity to front tires", "从自车质心到其前轮的距离", "value", "1.2"),
    ("Longitudinal distance from center of gravity to rear tires", "Longitudinal distance from center of gravity to rear tires", "自车质心到其后轮的距离", "value", "1.6"),
    ("Cornering stiffness of front tires", "Cornering stiffness of front tires", "前轮刚度", "value", "19000"),
    ("Cornering stiffness of rear tires", "Cornering stiffness of rear tires", "后轮刚度", "value", "33000"),
    ("Longitudinal acceleration tracking time constant", "Longitudinal acceleration tracking time constant", "加速度跟踪时间常数", "value", "0.5"),
    ("A", "A", "自车预测模型的初始状态矩阵 square matrix", "value", None),
    ("B", "B", "自车预测模型的初始输入到状态矩阵 matrix with two columns", "value", None),
    ("C", "C", "自车预测模型的初始状态到输出矩阵 matrix with three rows", "value", None),
    ("Initial longitudinal velocity", "Initial longitudinal velocity", "自车模型的初始速度", "value", "15"),
    ("Transport lag between model inputs and outputs", "Transport lag between model inputs and outputs", "自车模型中的总传输延迟", "value", "0"),
    ("Maintain safe distance between lead vehicle and ego vehicle", "Maintain safe distance between lead vehicle and ego vehicle", "启用间距控制", "toggle", "on"),
    ("Default spacing", "Default spacing", "与前车的最小间距", "value", "10"),
    ("Minimum steering angle", "Minimum steering angle", "最小前轮转向角", "value", "-0.26"),
    ("Maximum steering angle", "Maximum steering angle", "最大前轮转向角", "value", "0.26"),
    ("Minimum longitudinal acceleration", "Minimum longitudinal acceleration", "自车最小加速度", "value", "-3"),
    ("Maximum longitudinal acceleration", "Maximum longitudinal acceleration", "自车最大加速度", "value", "2"),
    ("Sample time", "Sample time", "控制器采样时间", "value", "0.1"),
    ("Prediction horizon", "Prediction horizon", "控制器预测时域", "value", "10"),
    ("Control horizon", "Control horizon", "控制器控制时域", "value", "3"),
    ("Weight on velocity tracking", "Weight on velocity tracking", "纵向速度跟踪的整定权重", "value", "0.1"),
    ("Weight on lateral error", "Weight on lateral error", "横向误差的整定权重", "value", "1"),
    ("Weight on change of longitudinal acceleration", "Weight on change of longitudinal acceleration", "纵向加速度变化的整定权重", "value", "0.1"),
    ("Weight on change of steering angle", "Weight on change of steering angle", "转向角变化的整定权重", "value", "0.1"),
    ("Use suboptimal solution", "Use suboptimal solution", "在指定迭代次数后应用次优解", "toggle", "off"),
    ("Maximum iteration number", "Maximum iteration number", "最大优化迭代次数", "value", "10"),
    ("Use external signal to enable or disable optimization", "Use external signal to enable or disable optimization", "添加用于启用优化的端口", "toggle", "off"),
    ("Use external signal for bumpless transfer between PFC and other controllers", "Use external signal for bumpless transfer between PFC and other controllers", "添加外部控制信号输入端口", "toggle", "off"),
    ("Create PFC subsystem", "Create PFC subsystem", "创建自定义控制器 button", "action", None),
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
    # Use vehicle parameters：开关量，if/else 分支
    _v = _get(values, "Use vehicle parameters")
    if _v is None:
        parts.append("使用车辆属性定义自车模型 = 开")
    elif _on(_v):
        parts.append("使用车辆属性定义自车模型 = 开")
    else:
        parts.append("使用车辆属性定义自车模型 = 关")
    # Use vehicle model：开关量，if/else 分支
    _v = _get(values, "Use vehicle model")
    if _v is None:
        parts.append("使用状态空间矩阵定义自车模型 = 关")
    elif _on(_v):
        parts.append("使用状态空间矩阵定义自车模型 = 开")
    else:
        parts.append("使用状态空间矩阵定义自车模型 = 关")
    # Total mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Total mass")
    if _v in (None, ''):
        parts.append("自车质量 = 1575")
    else:
        parts.append("自车质量 = " + _one(_v))
    # Yaw moment of inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw moment of inertia")
    if _v in (None, ''):
        parts.append("绕自车垂直轴的转动惯量 = 2875")
    else:
        parts.append("绕自车垂直轴的转动惯量 = " + _one(_v))
    # Longitudinal distance from center of gravity to front tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of gravity to front tires")
    if _v in (None, ''):
        parts.append("从自车质心到其前轮的距离 = 1.2")
    else:
        parts.append("从自车质心到其前轮的距离 = " + _one(_v))
    # Longitudinal distance from center of gravity to rear tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal distance from center of gravity to rear tires")
    if _v in (None, ''):
        parts.append("自车质心到其后轮的距离 = 1.6")
    else:
        parts.append("自车质心到其后轮的距离 = " + _one(_v))
    # Cornering stiffness of front tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness of front tires")
    if _v in (None, ''):
        parts.append("前轮刚度 = 19000")
    else:
        parts.append("前轮刚度 = " + _one(_v))
    # Cornering stiffness of rear tires：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness of rear tires")
    if _v in (None, ''):
        parts.append("后轮刚度 = 33000")
    else:
        parts.append("后轮刚度 = " + _one(_v))
    # Longitudinal acceleration tracking time constant：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal acceleration tracking time constant")
    if _v in (None, ''):
        parts.append("加速度跟踪时间常数 = 0.5")
    else:
        parts.append("加速度跟踪时间常数 = " + _one(_v))
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v not in (None, ''):
        parts.append("自车预测模型的初始状态矩阵 square matrix = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v not in (None, ''):
        parts.append("自车预测模型的初始输入到状态矩阵 matrix with two columns = " + _one(_v))
    # C：要填值或数据，取实例值或占位符
    _v = _get(values, "C")
    if _v not in (None, ''):
        parts.append("自车预测模型的初始状态到输出矩阵 matrix with three rows = " + _one(_v))
    # Initial longitudinal velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial longitudinal velocity")
    if _v in (None, ''):
        parts.append("自车模型的初始速度 = 15")
    else:
        parts.append("自车模型的初始速度 = " + _one(_v))
    # Transport lag between model inputs and outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Transport lag between model inputs and outputs")
    if _v in (None, ''):
        parts.append("自车模型中的总传输延迟 = 0")
    else:
        parts.append("自车模型中的总传输延迟 = " + _one(_v))
    # Maintain safe distance between lead vehicle and ego vehicle：开关量，if/else 分支
    _v = _get(values, "Maintain safe distance between lead vehicle and ego vehicle")
    if _v is None:
        parts.append("启用间距控制 = 开")
    elif _on(_v):
        parts.append("启用间距控制 = 开")
    else:
        parts.append("启用间距控制 = 关")
    # Default spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Default spacing")
    if _v in (None, ''):
        parts.append("与前车的最小间距 = 10")
    else:
        parts.append("与前车的最小间距 = " + _one(_v))
    # Minimum steering angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum steering angle")
    if _v in (None, ''):
        parts.append("最小前轮转向角 = -0.26")
    else:
        parts.append("最小前轮转向角 = " + _one(_v))
    # Maximum steering angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum steering angle")
    if _v in (None, ''):
        parts.append("最大前轮转向角 = 0.26")
    else:
        parts.append("最大前轮转向角 = " + _one(_v))
    # Minimum longitudinal acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum longitudinal acceleration")
    if _v in (None, ''):
        parts.append("自车最小加速度 = -3")
    else:
        parts.append("自车最小加速度 = " + _one(_v))
    # Maximum longitudinal acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal acceleration")
    if _v in (None, ''):
        parts.append("自车最大加速度 = 2")
    else:
        parts.append("自车最大加速度 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("控制器采样时间 = 0.1")
    else:
        parts.append("控制器采样时间 = " + _one(_v))
    # Prediction horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Prediction horizon")
    if _v in (None, ''):
        parts.append("控制器预测时域 = 10")
    else:
        parts.append("控制器预测时域 = " + _one(_v))
    # Control horizon：要填值或数据，取实例值或占位符
    _v = _get(values, "Control horizon")
    if _v in (None, ''):
        parts.append("控制器控制时域 = 3")
    else:
        parts.append("控制器控制时域 = " + _one(_v))
    # Weight on velocity tracking：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on velocity tracking")
    if _v in (None, ''):
        parts.append("纵向速度跟踪的整定权重 = 0.1")
    else:
        parts.append("纵向速度跟踪的整定权重 = " + _one(_v))
    # Weight on lateral error：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on lateral error")
    if _v in (None, ''):
        parts.append("横向误差的整定权重 = 1")
    else:
        parts.append("横向误差的整定权重 = " + _one(_v))
    # Weight on change of longitudinal acceleration：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on change of longitudinal acceleration")
    if _v in (None, ''):
        parts.append("纵向加速度变化的整定权重 = 0.1")
    else:
        parts.append("纵向加速度变化的整定权重 = " + _one(_v))
    # Weight on change of steering angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Weight on change of steering angle")
    if _v in (None, ''):
        parts.append("转向角变化的整定权重 = 0.1")
    else:
        parts.append("转向角变化的整定权重 = " + _one(_v))
    # Use suboptimal solution：开关量，if/else 分支
    _v = _get(values, "Use suboptimal solution")
    if _v is None:
        parts.append("在指定迭代次数后应用次优解 = 关")
    elif _on(_v):
        parts.append("在指定迭代次数后应用次优解 = 开")
    else:
        parts.append("在指定迭代次数后应用次优解 = 关")
    # Maximum iteration number：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum iteration number")
    if _v in (None, ''):
        parts.append("最大优化迭代次数 = 10")
    else:
        parts.append("最大优化迭代次数 = " + _one(_v))
    # Use external signal to enable or disable optimization：开关量，if/else 分支
    _v = _get(values, "Use external signal to enable or disable optimization")
    if _v is None:
        parts.append("添加用于启用优化的端口 = 关")
    elif _on(_v):
        parts.append("添加用于启用优化的端口 = 开")
    else:
        parts.append("添加用于启用优化的端口 = 关")
    # Use external signal for bumpless transfer between PFC and other controllers：开关量，if/else 分支
    _v = _get(values, "Use external signal for bumpless transfer between PFC and other controllers")
    if _v is None:
        parts.append("添加外部控制信号输入端口 = 关")
    elif _on(_v):
        parts.append("添加外部控制信号输入端口 = 开")
    else:
        parts.append("添加外部控制信号输入端口 = 关")
    # Create PFC subsystem：按钮型，只有帮助说明
    parts.append("创建自定义控制器")

