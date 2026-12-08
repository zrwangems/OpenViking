# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Control System Toolbox/State Estimation/Particle_Filter.md
"""块描述：Particle Filter（Control System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Particle Filter"
TITLE = "Particle Filter"
TOOLBOX = "Control System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Control System Toolbox/State Estimation/Particle_Filter.md",
    "System Identification Toolbox/Estimators/Particle_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用粒子滤波器估计离散时间非线性系统的状态"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Particle Filter 模块使用离散时间粒子滤波算法估计离散时间非线性系统的状态。 考虑一个具有状态 x、输入 u、输出 m、过程噪声 w 和测量 y 的对象。假设可以将该对象表示为非线性系统。 该算法使用您指定的状态转移函数和测量似然函数来计算非线性系统的状态估计 x^。 您为系统创建非线性状态转移函数和测量似然函数，并在模块中指定这些函数。该模块支持对具有多个以不同采样率运行的传感器的系统进行状态估计。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("y1,y2,y3,y4,y5", "input", "测量的系统输出 vector"),
    ("StateTransitionFcnInputs", "input", "状态转移函数的可选输入参数 scalar | vector | matrix"),
    ("MeasurementLikelihoodFcn1Inputs,...,MeasurementLikelihoodFcn5Inputs", "input", "每个测量似然函数的可选输入参数 scalar | vector | matrix"),
    ("Enable1,Enable2,Enable3,Enable4,Enable5", "input", "在测量数据可用时启用估计状态修正 scalar"),
    ("xhat", "output", "估计状态 vector"),
    ("P", "output", "状态估计误差协方差 matrix"),
    ("Particles", "output", "用于状态估计的粒子值 array"),
    ("Weights", "output", "用于状态估计的粒子权重 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "Function", "状态转移函数名称", "choice", "'vdpParticleFilterStateFcn'"),
    ("Number of Particles", "Number of Particles", "滤波器中使用的粒子数", "value", "1000"),
    ("Distribution", "Distribution", "粒子的初始分布", "choice", "'Gaussian'"),
    ("Mean", "Mean", "粒子的初始均值", "value", "[0;0]"),
    ("Covariance", "Covariance", "粒子的初始协方差", "value", "1"),
    ("Circular Variables", "Circular Variables", "用于状态估计的圆周变量", "value", "0"),
    ("State Orientation", "State Orientation", "输入系统状态的排列方向", "choice", "'column'"),
    ("State bounds", "State bounds", "系统状态的初始边界", "value", "[-3 3;-3 3]"),
    ("Particles", "Particles", "用于状态估计的自定义粒子分布", "value", "[]"),
    ("Weights", "Weights", "用于状态估计的自定义粒子权重值", "value", "[]"),
    ("Add Enable Port", "Add Enable Port", "仅在测量数据可用时启用估计状态校正", "toggle", "off"),
    ("Resampling method", "Resampling method", "用于粒子重采样的方法", "choice", "'Multinomial'"),
    ("Trigger method", "Trigger method", "确定何时进行重采样的方法", "choice", "'Ratio'"),
    ("Minimum effective particle ratio", "Minimum effective particle ratio", "有效粒子数占总粒子数的最小期望比例", "value", "0.5"),
    ("Sampling Interval", "Sampling Interval", "重采样之间的固定间隔", "value", "1"),
    ("Randomness", "Randomness", "随机数是否可重复", "choice", "'Repeatable'"),
    ("Seed", "Seed", "可重复随机数的种子值", "value", "0"),
    ("Data type", "Data type", "模块参数的数据类型", "choice", "double"),
    ("Sample time", "Sample time", "模块采样时间", "value", "1"),
    ("State Estimation Method", "State Estimation Method", "用于从粒子中提取状态估计的方法", "choice", "'Mean'"),
    ("Output all particles", "Output all particles", "输出所有粒子", "choice", "'off'"),
    ("Output weights", "Output weights", "输出粒子权重", "choice", "'off'"),
    ("Output state estimation error covariance", "Output state estimation error covariance", "输出状态估计误差协方差", "choice", "'off'"),
    ("Use the current measurements to improve state estimates", "Use the current measurements to improve state estimates", "使用当前测量值进行状态估计的选项", "choice", "'on'"),
    ("Enable multirate operation", "Enable multirate operation", "启用为状态转移函数和测量似然函数指定不同采样时间", "choice", "'off'"),
    ("Sample times", "Sample times", "状态转移函数和测量似然函数的采样时间 positive scalar", "value", None),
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
        parts.append("状态转移函数名称 = 'vdpParticleFilterStateFcn'")
    elif _same(_v, "'vdpParticleFilterStateFcn'"):
        parts.append("状态转移函数名称 = 'vdpParticleFilterStateFcn'")
    elif _same(_v, "function name"):
        parts.append("状态转移函数名称 = function name")
    else:
        parts.append("状态转移函数名称 = " + _one(_v))
    # Number of Particles：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Particles")
    if _v in (None, ''):
        parts.append("滤波器中使用的粒子数 = 1000")
    else:
        parts.append("滤波器中使用的粒子数 = " + _one(_v))
    # Distribution：选择量，按文档取值分支
    _v = _get(values, "Distribution")
    if _v is None:
        parts.append("粒子的初始分布 = 'Gaussian'")
    elif _same(_v, "'Gaussian'"):
        parts.append("粒子的初始分布 = 'Gaussian'")
    elif _same(_v, "'Uniform'"):
        parts.append("粒子的初始分布 = 'Uniform'")
    elif _same(_v, "'Custom'"):
        parts.append("粒子的初始分布 = 'Custom'")
    else:
        parts.append("粒子的初始分布 = " + _one(_v))
    # Mean：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean")
    if _v in (None, ''):
        parts.append("粒子的初始均值 = [0;0]")
    else:
        parts.append("粒子的初始均值 = " + _one(_v))
    # Covariance：要填值或数据，取实例值或占位符
    _v = _get(values, "Covariance")
    if _v in (None, ''):
        parts.append("粒子的初始协方差 = 1")
    else:
        parts.append("粒子的初始协方差 = " + _one(_v))
    # Circular Variables：要填值或数据，取实例值或占位符
    _v = _get(values, "Circular Variables")
    if _v in (None, ''):
        parts.append("用于状态估计的圆周变量 = 0")
    else:
        parts.append("用于状态估计的圆周变量 = " + _one(_v))
    # State Orientation：选择量，按文档取值分支
    _v = _get(values, "State Orientation")
    if _v is None:
        parts.append("输入系统状态的排列方向 = 'column'")
    elif _same(_v, "'column'"):
        parts.append("输入系统状态的排列方向 = 'column'")
    elif _same(_v, "'row'"):
        parts.append("输入系统状态的排列方向 = 'row'")
    else:
        parts.append("输入系统状态的排列方向 = " + _one(_v))
    # State bounds：要填值或数据，取实例值或占位符
    _v = _get(values, "State bounds")
    if _v in (None, ''):
        parts.append("系统状态的初始边界 = [-3 3;-3 3]")
    else:
        parts.append("系统状态的初始边界 = " + _one(_v))
    # Particles：要填值或数据，取实例值或占位符
    _v = _get(values, "Particles")
    if _v in (None, ''):
        parts.append("用于状态估计的自定义粒子分布 = []")
    else:
        parts.append("用于状态估计的自定义粒子分布 = " + _one(_v))
    # Weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Weights")
    if _v in (None, ''):
        parts.append("用于状态估计的自定义粒子权重值 = []")
    else:
        parts.append("用于状态估计的自定义粒子权重值 = " + _one(_v))
    # Add Enable Port：开关量，if/else 分支
    _v = _get(values, "Add Enable Port")
    if _v is None:
        parts.append("仅在测量数据可用时启用估计状态校正 = 关")
    elif _on(_v):
        parts.append("仅在测量数据可用时启用估计状态校正 = 开")
    else:
        parts.append("仅在测量数据可用时启用估计状态校正 = 关")
    # Resampling method：选择量，按文档取值分支
    _v = _get(values, "Resampling method")
    if _v is None:
        parts.append("用于粒子重采样的方法 = 'Multinomial'")
    elif _same(_v, "'Multinomial'"):
        parts.append("用于粒子重采样的方法 = 'Multinomial'")
    elif _same(_v, "'Systemic'"):
        parts.append("用于粒子重采样的方法 = 'Systemic'")
    elif _same(_v, "'Stratified'"):
        parts.append("用于粒子重采样的方法 = 'Stratified'")
    else:
        parts.append("用于粒子重采样的方法 = " + _one(_v))
    # Trigger method：选择量，按文档取值分支
    _v = _get(values, "Trigger method")
    if _v is None:
        parts.append("确定何时进行重采样的方法 = 'Ratio'")
    elif _same(_v, "'Ratio'"):
        parts.append("确定何时进行重采样的方法 = 'Ratio'")
    elif _same(_v, "'Interval'"):
        parts.append("确定何时进行重采样的方法 = 'Interval'")
    else:
        parts.append("确定何时进行重采样的方法 = " + _one(_v))
    # Minimum effective particle ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum effective particle ratio")
    if _v in (None, ''):
        parts.append("有效粒子数占总粒子数的最小期望比例 = 0.5")
    else:
        parts.append("有效粒子数占总粒子数的最小期望比例 = " + _one(_v))
    # Sampling Interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampling Interval")
    if _v in (None, ''):
        parts.append("重采样之间的固定间隔 = 1")
    else:
        parts.append("重采样之间的固定间隔 = " + _one(_v))
    # Randomness：选择量，按文档取值分支
    _v = _get(values, "Randomness")
    if _v is None:
        parts.append("随机数是否可重复 = 'Repeatable'")
    elif _same(_v, "'Repeatable'"):
        parts.append("随机数是否可重复 = 'Repeatable'")
    elif _same(_v, "'Not repeatable'"):
        parts.append("随机数是否可重复 = 'Not repeatable'")
    else:
        parts.append("随机数是否可重复 = " + _one(_v))
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("可重复随机数的种子值 = 0")
    else:
        parts.append("可重复随机数的种子值 = " + _one(_v))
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
    # State Estimation Method：选择量，按文档取值分支
    _v = _get(values, "State Estimation Method")
    if _v is None:
        parts.append("用于从粒子中提取状态估计的方法 = 'Mean'")
    elif _same(_v, "'Mean'"):
        parts.append("用于从粒子中提取状态估计的方法 = 'Mean'")
    elif _same(_v, "'MaxWeight'"):
        parts.append("用于从粒子中提取状态估计的方法 = 'MaxWeight'")
    elif _same(_v, "'None'"):
        parts.append("用于从粒子中提取状态估计的方法 = 'None'")
    else:
        parts.append("用于从粒子中提取状态估计的方法 = " + _one(_v))
    # Output all particles：选择量，按文档取值分支
    _v = _get(values, "Output all particles")
    if _v is None:
        parts.append("输出所有粒子 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("输出所有粒子 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("输出所有粒子 = 'on'")
    else:
        parts.append("输出所有粒子 = " + _one(_v))
    # Output weights：选择量，按文档取值分支
    _v = _get(values, "Output weights")
    if _v is None:
        parts.append("输出粒子权重 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("输出粒子权重 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("输出粒子权重 = 'on'")
    else:
        parts.append("输出粒子权重 = " + _one(_v))
    # Output state estimation error covariance：选择量，按文档取值分支
    _v = _get(values, "Output state estimation error covariance")
    if _v is None:
        parts.append("输出状态估计误差协方差 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("输出状态估计误差协方差 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("输出状态估计误差协方差 = 'on'")
    else:
        parts.append("输出状态估计误差协方差 = " + _one(_v))
    # Use the current measurements to improve state estimates：选择量，按文档取值分支
    _v = _get(values, "Use the current measurements to improve state estimates")
    if _v is None:
        parts.append("使用当前测量值进行状态估计的选项 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("使用当前测量值进行状态估计的选项 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("使用当前测量值进行状态估计的选项 = 'off'")
    else:
        parts.append("使用当前测量值进行状态估计的选项 = " + _one(_v))
    # Enable multirate operation：选择量，按文档取值分支
    _v = _get(values, "Enable multirate operation")
    if _v is None:
        parts.append("启用为状态转移函数和测量似然函数指定不同采样时间 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("启用为状态转移函数和测量似然函数指定不同采样时间 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("启用为状态转移函数和测量似然函数指定不同采样时间 = 'on'")
    else:
        parts.append("启用为状态转移函数和测量似然函数指定不同采样时间 = " + _one(_v))
    # Sample times：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample times")
    if _v not in (None, ''):
        parts.append("状态转移函数和测量似然函数的采样时间 positive scalar = " + _one(_v))

