# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Control System Toolbox/State Estimation/Kalman_Filter.md
"""块描述：ctrlKalmanFilter（Control System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ctrlKalmanFilter"
TITLE = "Kalman Filter"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Control System Toolbox/State Estimation/Kalman_Filter.md",
    "System Identification Toolbox/Estimators/Kalman_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计离散时间或连续时间线性系统的状态"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Kalman Filter 模块，在给定过程和测量噪声协方差数据的情况下估计状态空间被控对象模型的状态。状态空间模型可以是时变的。如果状态空间模型和噪声协方差矩阵均为时不变的，则使用稳态 Kalman 滤波器实现；否则使用时变 Kalman 滤波器。 Kalman 滤波器为 Continuous-Time Estimation 和 Discrete-Time Estimation 中的连续或离散估计问题提供最优解。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "已知输入 scalar | vector"),
    ("y", "input", "测量输出 scalar | vector"),
    ("A", "input", "状态矩阵 real matrix"),
    ("B", "input", "输入矩阵 real matrix"),
    ("C", "input", "输出矩阵 real matrix"),
    ("D", "input", "馈通矩阵 real matrix"),
    ("G", "input", "测量输出 real matrix"),
    ("H", "input", "测量输出 real matrix"),
    ("Q", "input", "过程噪声协方差矩阵 scalar | vector | matrix"),
    ("R", "input", "测量噪声协方差矩阵 scalar | vector | matrix"),
    ("N", "input", "过程噪声与测量噪声互协方差矩阵 scalar | vector | matrix"),
    ("P0", "input", "初始状态估计误差协方差 scalar | vector | matrix"),
    ("X0", "input", "初始状态估计 scalar | vector"),
    ("Enable", "input", "用于启用测量更新的控制信号 scalar"),
    ("Reset", "input", "用于重置状态估计的控制信号 scalar"),
    ("xhat", "output", "估计状态 scalar | vector"),
    ("yhat", "output", "估计输出 scalar | vector"),
    ("Z", "output", "状态估计误差协方差 matrix"),
    ("P", "output", "状态估计误差协方差 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time domain", "Time domain", "指定估计连续时间状态还是离散时间状态", "choice", "Discrete-Time"),
    ("Use the current measurement y[n] to improve xhat[n]", "Use the current measurement y[n] to improve xhat[n]", "使用测量输出更新输出状态估计", "toggle", "on"),
    ("Sample Time", "Sample Time", "模块采样时间", "value", "-1"),
    ("Model source", "Model source", "指定如何向模块提供 A、B、C、D 矩阵 LTI State-Space", "choice", "Variable"),
    ("A", "A", "状态矩阵 0.95", "value", None),
    ("B", "B", "输入矩阵 1", "value", None),
    ("C", "C", "输出矩阵 1", "value", None),
    ("D", "D", "直接馈通矩阵 0", "value", None),
    ("Number of states", "Number of states", "要估计的状态数", "value", "1"),
    ("Number of inputs", "Number of inputs", "已知输入数", "value", "1"),
    ("Number of outputs", "Number of outputs", "测量输出数", "value", "1"),
    ("Source", "Source", "指定如何输入初始状态估计和初始状态估计误差协方差", "choice", "Dialog"),
    ("Initial states x[0]", "Initial states x[0]", "指定初始状态估计", "value", "0"),
    ("State estimation error covariance P[0]", "State estimation error covariance P[0]", "指定初始状态估计误差协方差", "value", "10"),
    ("Use the Kalman Gain K from the model variable", "Use the Kalman Gain K from the model variable", "指定是否使用状态空间被控对象模型中包含的预辨识卡尔曼增益", "toggle", "off"),
    ("Use G and H matrices (default G=I and H=0)", "Use G and H matrices (default G=I and H=0)", "指定是否对 G 和 H 矩阵使用非默认值", "toggle", "off"),
    ("G", "G", "指定", "value", None),
    ("Time-invariant G", "Time-invariant G", "指定 G 矩阵为时不变", "toggle", "on"),
    ("H", "H", "指定", "value", None),
    ("Time-invariant H", "Time-invariant H", "指定 H 矩阵为时不变", "toggle", "on"),
    ("Number of process noise inputs", "Number of process noise inputs", "过程噪声输入", "value", "1"),
    ("Q", "Q", "过程噪声协方差矩阵", "value", "0.05"),
    ("Time-invariant Q", "Time-invariant Q", "指定 Q 矩阵是否为时不变", "toggle", "on"),
    ("R", "R", "测量噪声协方差矩阵", "value", "1"),
    ("Time-invariant R", "Time-invariant R", "指定 R 矩阵是否为时不变", "toggle", "on"),
    ("N", "N", "过程噪声与测量噪声互协方差矩阵", "value", "0"),
    ("Time-invariant N", "Time-invariant N", "指定 N 矩阵是否为时不变", "toggle", "on"),
    ("Add input port u", "Add input port u", "指定模型是否包含已知输入", "toggle", "on"),
    ("Add input port Enable to control measurement updates", "Add input port Enable to control measurement updates", "控制测量更新", "toggle", "off"),
    ("External Reset", "External Reset", "使用指定初始值重置估计状态和参数协方差矩阵的选项", "choice", "None"),
    ("Output estimated model output y", "Output estimated model output y", "包括估计的模型输出", "toggle", "off"),
    ("Output state estimation error covariance Z", "Output state estimation error covariance Z", "向模块添加 Z 输出端口", "toggle", "off"),
    ("Output state estimation error covariance P", "Output state estimation error covariance P", "向模块添加 P 输出端口", "toggle", "off"),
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
    # Time domain：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("指定估计连续时间状态还是离散时间状态 = Discrete-Time")
    elif _same(_v, "Discrete-Time"):
        parts.append("指定估计连续时间状态还是离散时间状态 = Discrete-Time")
    elif _same(_v, "Continuous-Time"):
        parts.append("指定估计连续时间状态还是离散时间状态 = Continuous-Time")
    else:
        parts.append("指定估计连续时间状态还是离散时间状态 = " + _one(_v))
    # Use the current measurement y[n] to improve xhat[n]：开关量，if/else 分支
    _v = _get(values, "Use the current measurement y[n] to improve xhat[n]")
    if _v is None:
        parts.append("使用测量输出更新输出状态估计 = 开")
    elif _on(_v):
        parts.append("使用测量输出更新输出状态估计 = 开")
    else:
        parts.append("使用测量输出更新输出状态估计 = 关")
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Model source：选择量，按文档取值分支
    _v = _get(values, "Model source")
    if _v is None:
        parts.append("指定如何向模块提供 A、B、C、D 矩阵 LTI State-Space = Variable")
    elif _same(_v, "Variable"):
        parts.append("指定如何向模块提供 A、B、C、D 矩阵 LTI State-Space = Variable")
    elif _same(_v, "Individual A, B, C, D matrices"):
        parts.append("指定如何向模块提供 A、B、C、D 矩阵 LTI State-Space = Individual A, B, C, D matrices")
    elif _same(_v, "Input port"):
        parts.append("指定如何向模块提供 A、B、C、D 矩阵 LTI State-Space = Input port")
    else:
        parts.append("指定如何向模块提供 A、B、C、D 矩阵 LTI State-Space = " + _one(_v))
    # A：要填值或数据，取实例值或占位符
    _v = _get(values, "A")
    if _v not in (None, ''):
        parts.append("状态矩阵 0.95 = " + _one(_v))
    # B：要填值或数据，取实例值或占位符
    _v = _get(values, "B")
    if _v not in (None, ''):
        parts.append("输入矩阵 1 = " + _one(_v))
    # C：要填值或数据，取实例值或占位符
    _v = _get(values, "C")
    if _v not in (None, ''):
        parts.append("输出矩阵 1 = " + _one(_v))
    # D：要填值或数据，取实例值或占位符
    _v = _get(values, "D")
    if _v not in (None, ''):
        parts.append("直接馈通矩阵 0 = " + _one(_v))
    # Number of states：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of states")
    if _v in (None, ''):
        parts.append("要估计的状态数 = 1")
    else:
        parts.append("要估计的状态数 = " + _one(_v))
    # Number of inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("已知输入数 = 1")
    else:
        parts.append("已知输入数 = " + _one(_v))
    # Number of outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of outputs")
    if _v in (None, ''):
        parts.append("测量输出数 = 1")
    else:
        parts.append("测量输出数 = " + _one(_v))
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("指定如何输入初始状态估计和初始状态估计误差协方差 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("指定如何输入初始状态估计和初始状态估计误差协方差 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("指定如何输入初始状态估计和初始状态估计误差协方差 = Input port")
    else:
        parts.append("指定如何输入初始状态估计和初始状态估计误差协方差 = " + _one(_v))
    # Initial states x[0]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states x[0]")
    if _v in (None, ''):
        parts.append("指定初始状态估计 = 0")
    else:
        parts.append("指定初始状态估计 = " + _one(_v))
    # State estimation error covariance P[0]：要填值或数据，取实例值或占位符
    _v = _get(values, "State estimation error covariance P[0]")
    if _v in (None, ''):
        parts.append("指定初始状态估计误差协方差 = 10")
    else:
        parts.append("指定初始状态估计误差协方差 = " + _one(_v))
    # Use the Kalman Gain K from the model variable：开关量，if/else 分支
    _v = _get(values, "Use the Kalman Gain K from the model variable")
    if _v is None:
        parts.append("指定是否使用状态空间被控对象模型中包含的预辨识卡尔曼增益 = 关")
    elif _on(_v):
        parts.append("指定是否使用状态空间被控对象模型中包含的预辨识卡尔曼增益 = 开")
    else:
        parts.append("指定是否使用状态空间被控对象模型中包含的预辨识卡尔曼增益 = 关")
    # Use G and H matrices (default G=I and H=0)：开关量，if/else 分支
    _v = _get(values, "Use G and H matrices (default G=I and H=0)")
    if _v is None:
        parts.append("指定是否对 G 和 H 矩阵使用非默认值 = 关")
    elif _on(_v):
        parts.append("指定是否对 G 和 H 矩阵使用非默认值 = 开")
    else:
        parts.append("指定是否对 G 和 H 矩阵使用非默认值 = 关")
    # G：要填值或数据，取实例值或占位符
    _v = _get(values, "G")
    if _v not in (None, ''):
        parts.append("指定 = " + _one(_v))
    # Time-invariant G：开关量，if/else 分支
    _v = _get(values, "Time-invariant G")
    if _v is None:
        parts.append("指定 G 矩阵为时不变 = 开")
    elif _on(_v):
        parts.append("指定 G 矩阵为时不变 = 开")
    else:
        parts.append("指定 G 矩阵为时不变 = 关")
    # H：要填值或数据，取实例值或占位符
    _v = _get(values, "H")
    if _v not in (None, ''):
        parts.append("指定 = " + _one(_v))
    # Time-invariant H：开关量，if/else 分支
    _v = _get(values, "Time-invariant H")
    if _v is None:
        parts.append("指定 H 矩阵为时不变 = 开")
    elif _on(_v):
        parts.append("指定 H 矩阵为时不变 = 开")
    else:
        parts.append("指定 H 矩阵为时不变 = 关")
    # Number of process noise inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of process noise inputs")
    if _v in (None, ''):
        parts.append("过程噪声输入 = 1")
    else:
        parts.append("过程噪声输入 = " + _one(_v))
    # Q：要填值或数据，取实例值或占位符
    _v = _get(values, "Q")
    if _v in (None, ''):
        parts.append("过程噪声协方差矩阵 = 0.05")
    else:
        parts.append("过程噪声协方差矩阵 = " + _one(_v))
    # Time-invariant Q：开关量，if/else 分支
    _v = _get(values, "Time-invariant Q")
    if _v is None:
        parts.append("指定 Q 矩阵是否为时不变 = 开")
    elif _on(_v):
        parts.append("指定 Q 矩阵是否为时不变 = 开")
    else:
        parts.append("指定 Q 矩阵是否为时不变 = 关")
    # R：要填值或数据，取实例值或占位符
    _v = _get(values, "R")
    if _v in (None, ''):
        parts.append("测量噪声协方差矩阵 = 1")
    else:
        parts.append("测量噪声协方差矩阵 = " + _one(_v))
    # Time-invariant R：开关量，if/else 分支
    _v = _get(values, "Time-invariant R")
    if _v is None:
        parts.append("指定 R 矩阵是否为时不变 = 开")
    elif _on(_v):
        parts.append("指定 R 矩阵是否为时不变 = 开")
    else:
        parts.append("指定 R 矩阵是否为时不变 = 关")
    # N：要填值或数据，取实例值或占位符
    _v = _get(values, "N")
    if _v in (None, ''):
        parts.append("过程噪声与测量噪声互协方差矩阵 = 0")
    else:
        parts.append("过程噪声与测量噪声互协方差矩阵 = " + _one(_v))
    # Time-invariant N：开关量，if/else 分支
    _v = _get(values, "Time-invariant N")
    if _v is None:
        parts.append("指定 N 矩阵是否为时不变 = 开")
    elif _on(_v):
        parts.append("指定 N 矩阵是否为时不变 = 开")
    else:
        parts.append("指定 N 矩阵是否为时不变 = 关")
    # Add input port u：开关量，if/else 分支
    _v = _get(values, "Add input port u")
    if _v is None:
        parts.append("指定模型是否包含已知输入 = 开")
    elif _on(_v):
        parts.append("指定模型是否包含已知输入 = 开")
    else:
        parts.append("指定模型是否包含已知输入 = 关")
    # Add input port Enable to control measurement updates：开关量，if/else 分支
    _v = _get(values, "Add input port Enable to control measurement updates")
    if _v is None:
        parts.append("控制测量更新 = 关")
    elif _on(_v):
        parts.append("控制测量更新 = 开")
    else:
        parts.append("控制测量更新 = 关")
    # External Reset：选择量，按文档取值分支
    _v = _get(values, "External Reset")
    if _v is None:
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = None")
    elif _same(_v, "None"):
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = None")
    elif _same(_v, "Rising"):
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = Rising")
    elif _same(_v, "Falling"):
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = Falling")
    elif _same(_v, "Either"):
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = Either")
    elif _same(_v, "Level"):
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = Level")
    elif _same(_v, "Level hold"):
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = Level hold")
    else:
        parts.append("使用指定初始值重置估计状态和参数协方差矩阵的选项 = " + _one(_v))
    # Output estimated model output y：开关量，if/else 分支
    _v = _get(values, "Output estimated model output y")
    if _v is None:
        parts.append("包括估计的模型输出 = 关")
    elif _on(_v):
        parts.append("包括估计的模型输出 = 开")
    else:
        parts.append("包括估计的模型输出 = 关")
    # Output state estimation error covariance Z：开关量，if/else 分支
    _v = _get(values, "Output state estimation error covariance Z")
    if _v is None:
        parts.append("向模块添加 Z 输出端口 = 关")
    elif _on(_v):
        parts.append("向模块添加 Z 输出端口 = 开")
    else:
        parts.append("向模块添加 Z 输出端口 = 关")
    # Output state estimation error covariance P：开关量，if/else 分支
    _v = _get(values, "Output state estimation error covariance P")
    if _v is None:
        parts.append("向模块添加 P 输出端口 = 关")
    elif _on(_v):
        parts.append("向模块添加 P 输出端口 = 开")
    else:
        parts.append("向模块添加 P 输出端口 = 关")

