# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/General Control/Model_Reference_Adaptive_Controller.md
"""块描述：Model Reference Adaptive Controller（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Model Reference Adaptive Controller"
TITLE = "Model Reference Adaptive Controller"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/General Control/Model_Reference_Adaptive_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于离散时间 PID 的模型参考自适应控制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Model Reference Adaptive Controller 模块实现离散时间比例-积分-微分 (PID) 模型参考自适应控制 (MRAC)。MRAC 系统的三个主要组成部分是参考模型、调节机制和控制器。 控制方程为 upid(k)=[Kp+KiTszz−1+Kdz−1Tsz]e(k), 其中： upid 是控制器输出、Kp 是比例增益、Ki 是积分增益、Kd 是微分增益、Ts 是采样时间、e 是误差。 参考模型是闭环系统的传递函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("r", "input", "被控对象参考，r scalar"),
    ("y", "input", "被控对象输出，y scalar"),
    ("Reset", "input", "积分器复位 scalar"),
    ("u", "output", "控制器调整后输出，u scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Proportional gain", "Proportional gain", "控制器比例增益", "value", "K p 1"),
    ("Integral gain", "Integral gain", "控制器积分增益，K i", "value", "K i 1"),
    ("Derivative gain", "Derivative gain", "控制器微分增益，K d 0", "value", None),
    ("Anti-windup gain", "Anti-windup gain", "控制器抗积分饱和增益", "value", "1"),
    ("Use filtered derivative", "Use filtered derivative", "滤波器选项", "toggle", "on"),
    ("Filter coefficient", "Filter coefficient", "参考信号滤波器系数 100", "value", None),
    ("Control action upper limit", "Control action upper limit", "控制信号上限，u pid_max 5", "value", None),
    ("Control action lower limit", "Control action lower limit", "控制信号下限，u pid_min -5", "value", None),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Model parameterization", "Model parameterization", "离散或连续模型选项", "choice", "Discrete-time"),
    ("Discrete-time numerator", "Discrete-time numerator", "离散时间传递函数分子 [0.01 -0.0099]", "value", None),
    ("Discrete-time denominator", "Discrete-time denominator", "离散时间传递函数分母", "value", "[1 -1.9801 0.9802]"),
    ("Discretization sample time", "Discretization sample time", "离散化采样时间", "value", "0.01"),
    ("Continuous-time numerator", "Continuous-time numerator", "连续时间传递函数分子", "value", "[1 1]"),
    ("Continuous-time denominator", "Continuous-time denominator", "连续时间传递函数分母", "value", "[1 2 1]"),
    ("Learning rate", "Learning rate", "γ 0.5", "value", None),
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
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("控制器比例增益 = K p 1")
    else:
        parts.append("控制器比例增益 = " + _one(_v))
    # Integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("控制器积分增益，K i = 1")
    else:
        parts.append("控制器积分增益，K i = " + _one(_v))
    # Derivative gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative gain")
    if _v not in (None, ''):
        parts.append("控制器微分增益，K d 0 = " + _one(_v))
    # Anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Anti-windup gain")
    if _v in (None, ''):
        parts.append("控制器抗积分饱和增益 = 1")
    else:
        parts.append("控制器抗积分饱和增益 = " + _one(_v))
    # Use filtered derivative：开关量，if/else 分支
    _v = _get(values, "Use filtered derivative")
    if _v is None:
        parts.append("滤波器选项 = 开")
    elif _on(_v):
        parts.append("滤波器选项 = 开")
    else:
        parts.append("滤波器选项 = 关")
    # Filter coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficient")
    if _v not in (None, ''):
        parts.append("参考信号滤波器系数 100 = " + _one(_v))
    # Control action upper limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Control action upper limit")
    if _v not in (None, ''):
        parts.append("控制信号上限，u pid_max 5 = " + _one(_v))
    # Control action lower limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Control action lower limit")
    if _v not in (None, ''):
        parts.append("控制信号下限，u pid_min -5 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Model parameterization：选择量，按文档取值分支
    _v = _get(values, "Model parameterization")
    if _v is None:
        parts.append("离散或连续模型选项 = Discrete-time")
    elif _same(_v, "Discrete-time"):
        parts.append("离散或连续模型选项 = Discrete-time")
    elif _same(_v, "Continuous-time"):
        parts.append("离散或连续模型选项 = Continuous-time")
    else:
        parts.append("离散或连续模型选项 = " + _one(_v))
    # Discrete-time numerator：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete-time numerator")
    if _v not in (None, ''):
        parts.append("离散时间传递函数分子 [0.01 -0.0099] = " + _one(_v))
    # Discrete-time denominator：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete-time denominator")
    if _v in (None, ''):
        parts.append("离散时间传递函数分母 = [1 -1.9801 0.9802]")
    else:
        parts.append("离散时间传递函数分母 = " + _one(_v))
    # Discretization sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Discretization sample time")
    if _v in (None, ''):
        parts.append("离散化采样时间 = 0.01")
    else:
        parts.append("离散化采样时间 = " + _one(_v))
    # Continuous-time numerator：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous-time numerator")
    if _v in (None, ''):
        parts.append("连续时间传递函数分子 = [1 1]")
    else:
        parts.append("连续时间传递函数分子 = " + _one(_v))
    # Continuous-time denominator：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous-time denominator")
    if _v in (None, ''):
        parts.append("连续时间传递函数分母 = [1 2 1]")
    else:
        parts.append("连续时间传递函数分母 = " + _one(_v))
    # Learning rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate")
    if _v not in (None, ''):
        parts.append("γ 0.5 = " + _one(_v))

