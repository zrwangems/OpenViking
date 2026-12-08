# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Control System Toolbox/State Estimation/Unscented_Kalman_Filter.md
"""块描述：Unscented Kalman Filter（Control System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Unscented Kalman Filter"
TITLE = "Unscented Kalman Filter"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Control System Toolbox/State Estimation/Unscented_Kalman_Filter.md",
    "System Identification Toolbox/Estimators/Unscented_Kalman_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用无迹卡尔曼滤波器估计离散时间非线性系统的状态"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Unscented Kalman Filter 模块使用离散时间无迹卡尔曼滤波算法估计离散时间非线性系统的状态。 考虑一个具有状态 x、输入 u、输出 y、过程噪声 w 和测量噪声 v 的被控对象。假设您可以将该被控对象表示为非线性系统。 该模块使用系统的状态转移函数和测量函数以及无迹卡尔曼滤波算法，生成当前时间步的状态估计 x^。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("y1,y2,y3,y4,y5", "input", "测量的系统输出 vector"),
    ("StateTransitionFcnInputs", "input", "状态转移函数的附加可选输入参数 scalar | vector | matrix"),
    ("MeasurementFcn1Inputs,MeasurementFcn2Inputs,MeasurementFcn3Inputs,MeasurementFcn4Inputs,MeasurementFcn5Inputs", "input", "每个测量函数的附加可选输入参数 scalar | vector | matrix"),
    ("Q", "input", "时变过程噪声协方差 scalar | vector | matrix"),
    ("R1,R2,R3,R4,R5", "input", "时变测量噪声协方差 matrix"),
    ("Enable1,Enable2,Enable3,Enable4,Enable5", "input", "在测量数据可用时启用估计状态修正 scalar"),
    ("xhat", "output", "估计状态 vector"),
    ("P", "output", "状态估计误差协方差 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "Function", "状态转移函数名称", "choice", "myStateTransitionFcn"),
    ("Process noise", "Process noise", "过程噪声特性", "choice", "Additive"),
    ("Covariance", "Covariance", "时不变过程噪声协方差", "value", "1"),
    ("Time-varying", "Time-varying", "时变过程噪声协方差", "choice", "'off'"),
    ("Initial state", "Initial state", "初始状态估计", "value", "0"),
    ("Initial covariance", "Initial covariance", "状态估计误差协方差", "value", "1"),
    ("Alpha", "Alpha", "Sigma 点的散布", "value", "1e-3"),
    ("Beta", "Beta", "状态分布的表征", "value", "2"),
    ("Kappa", "Kappa", "Sigma 点的散布", "value", "0"),
    ("Measurement noise", "Measurement noise", "测量噪声特性", "choice", "Additive"),
    ("Enable measurement wrapping", "Enable measurement wrapping", "启用测量环绕", "toggle", "off"),
    ("Add Enable Port", "Add Enable Port", "仅在测量数据可用时启用估计状态校正", "toggle", "off"),
    ("Use the current measurements to improve state estimates", "Use the current measurements to improve state estimates", "在校正状态估计或预测状态估计之间选择", "toggle", "on"),
    ("Output state estimation error covariance", "Output state estimation error covariance", "输出状态估计误差协方差", "toggle", "off"),
    ("Data type", "Data type", "模块参数的数据类型", "choice", "double"),
    ("Sample time", "Sample time", "模块采样时间", "value", "1"),
    ("Enable multirate operation", "Enable multirate operation", "启用为状态转移函数和测量函数指定不同采样时间", "toggle", "off"),
    ("Sample times", "Sample times", "状态转移函数和测量函数的采样时间 positive scalar", "value", None),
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
    # Function：选择量，按文档取值分支
    _v = _get(values, "Function")
    if _v is None:
        parts.append("状态转移函数名称 = myStateTransitionFcn")
    elif _same(_v, "myStateTransitionFcn"):
        parts.append("状态转移函数名称 = myStateTransitionFcn")
    elif _same(_v, "function name"):
        parts.append("状态转移函数名称 = function name")
    else:
        parts.append("状态转移函数名称 = " + _one(_v))
    # Process noise：选择量，按文档取值分支
    _v = _get(values, "Process noise")
    if _v is None:
        parts.append("过程噪声特性 = Additive")
    elif _same(_v, "Additive"):
        parts.append("过程噪声特性 = Additive")
    elif _same(_v, "Nonadditive"):
        parts.append("过程噪声特性 = Nonadditive")
    else:
        parts.append("过程噪声特性 = " + _one(_v))
    # Covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Covariance")
    if _v in (None, ''):
        parts.append("时不变过程噪声协方差 = 1")
    else:
        parts.append("时不变过程噪声协方差 = " + _one(_v))
    # Time-varying：选择量，按文档取值分支
    _v = _get(values, "Time-varying")
    if _v is None:
        parts.append("时变过程噪声协方差 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("时变过程噪声协方差 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("时变过程噪声协方差 = 'on'")
    else:
        parts.append("时变过程噪声协方差 = " + _one(_v))
    # Initial state：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state")
    if _v in (None, ''):
        parts.append("初始状态估计 = 0")
    else:
        parts.append("初始状态估计 = " + _one(_v))
    # Initial covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial covariance")
    if _v in (None, ''):
        parts.append("状态估计误差协方差 = 1")
    else:
        parts.append("状态估计误差协方差 = " + _one(_v))
    # Alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Alpha")
    if _v in (None, ''):
        parts.append("Sigma 点的散布 = 1e-3")
    else:
        parts.append("Sigma 点的散布 = " + _one(_v))
    # Beta：要填值或数据，取实例值或占位符
    _v = _get(values, "Beta")
    if _v in (None, ''):
        parts.append("状态分布的表征 = 2")
    else:
        parts.append("状态分布的表征 = " + _one(_v))
    # Kappa：要填值或数据，取实例值或占位符
    _v = _get(values, "Kappa")
    if _v in (None, ''):
        parts.append("Sigma 点的散布 = 0")
    else:
        parts.append("Sigma 点的散布 = " + _one(_v))
    # Measurement noise：选择量，按文档取值分支
    _v = _get(values, "Measurement noise")
    if _v is None:
        parts.append("测量噪声特性 = Additive")
    elif _same(_v, "Additive"):
        parts.append("测量噪声特性 = Additive")
    elif _same(_v, "Nonadditive"):
        parts.append("测量噪声特性 = Nonadditive")
    else:
        parts.append("测量噪声特性 = " + _one(_v))
    # Enable measurement wrapping：开关量，if/else 分支
    _v = _get(values, "Enable measurement wrapping")
    if _v is None:
        parts.append("启用测量环绕 = 关")
    elif _on(_v):
        parts.append("启用测量环绕 = 开")
    else:
        parts.append("启用测量环绕 = 关")
    # Add Enable Port：开关量，if/else 分支
    _v = _get(values, "Add Enable Port")
    if _v is None:
        parts.append("仅在测量数据可用时启用估计状态校正 = 关")
    elif _on(_v):
        parts.append("仅在测量数据可用时启用估计状态校正 = 开")
    else:
        parts.append("仅在测量数据可用时启用估计状态校正 = 关")
    # Use the current measurements to improve state estimates：开关量，if/else 分支
    _v = _get(values, "Use the current measurements to improve state estimates")
    if _v is None:
        parts.append("在校正状态估计或预测状态估计之间选择 = 开")
    elif _on(_v):
        parts.append("在校正状态估计或预测状态估计之间选择 = 开")
    else:
        parts.append("在校正状态估计或预测状态估计之间选择 = 关")
    # Output state estimation error covariance：开关量，if/else 分支
    _v = _get(values, "Output state estimation error covariance")
    if _v is None:
        parts.append("输出状态估计误差协方差 = 关")
    elif _on(_v):
        parts.append("输出状态估计误差协方差 = 开")
    else:
        parts.append("输出状态估计误差协方差 = 关")
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("模块参数的数据类型 = double")
    elif _same(_v, "double"):
        parts.append("模块参数的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("模块参数的数据类型 = single")
    else:
        parts.append("模块参数的数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("模块采样时间 = 1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Enable multirate operation：开关量，if/else 分支
    _v = _get(values, "Enable multirate operation")
    if _v is None:
        parts.append("启用为状态转移函数和测量函数指定不同采样时间 = 关")
    elif _on(_v):
        parts.append("启用为状态转移函数和测量函数指定不同采样时间 = 开")
    else:
        parts.append("启用为状态转移函数和测量函数指定不同采样时间 = 关")
    # Sample times：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample times")
    if _v not in (None, ''):
        parts.append("状态转移函数和测量函数的采样时间 positive scalar = " + _one(_v))

