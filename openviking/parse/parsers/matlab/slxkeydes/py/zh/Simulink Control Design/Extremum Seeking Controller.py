# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Adaptive Control/Extremum_Seeking_Control.md
"""块描述：Extremum Seeking Controller（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Extremum Seeking Controller"
TITLE = "Extremum Seeking Control"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Adaptive Control/Extremum_Seeking_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过最大化目标函数实时计算控制器参数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Extremum Seeking Control 模块通过调节控制器参数来最大化目标函数。极值搜索控制器是无模型自适应控制器，适用于适应未知系统动态以及从控制参数到目标函数的未知映射。当搜索多个参数时，Extremum Seeking Control 模块为每个参数使用单独的调节回路。 Extremum Seeking Control 模块通过用正弦信号调制（扰动）参数并对所得的扰动目标函数进行解调来搜索最优控制参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("J", "input", "目标函数 scalar"),
    ("theta", "output", "扰动参数 scalar | vector"),
    ("theta_hat", "output", "估计参数 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time Domain", "Time Domain", "滤波器和积分器时间域", "choice", "Continuous time"),
    ("Sample time", "Sample time", "离散时间滤波器和积分器采样时间", "value", "0.1"),
    ("Integrator method", "Integrator method", "离散时间积分方法 Forward", "choice", "Euler"),
    ("Number of parameters", "Number of parameters", "参数数量", "value", "1"),
    ("Initial condition x0", "Initial condition x0", "初始参数值", "value", "0"),
    ("Forcing frequency omega (rad/s)", "Forcing frequency omega (rad/s)", "强制频率", "value", "1"),
    ("Learning rate k", "Learning rate k", "参数更新速率", "value", "1"),
    ("Demodulation amplitude a", "Demodulation amplitude a", "解调信号幅值", "value", "1"),
    ("Demodulation phase phi_1 (rad)", "Demodulation phase phi_1 (rad)", "解调信号相位", "value", "0"),
    ("Modulation amplitude b", "Modulation amplitude b", "调制信号幅值", "value", "0.1"),
    ("Modulation phase phi_2 (rad)", "Modulation phase phi_2 (rad)", "调制信号相位", "value", "0"),
    ("Enable HPF", "Enable HPF", "启用目标函数信号的高通滤波", "toggle", "off"),
    ("HPF frequency omega_h (rad/s)", "HPF frequency omega_h (rad/s)", "高通滤波器截止频率", "value", "1"),
    ("Enable LPF", "Enable LPF", "启用解调信号的低通滤波", "toggle", "off"),
    ("LPF frequency omega_l (rad/s)", "LPF frequency omega_l (rad/s)", "低通滤波器截止频率 ω l", "value", "1"),
    ("Output estimated parameters", "Output estimated parameters", "添加估计参数输出端口", "toggle", "off"),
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
    # Time Domain：选择量，按文档取值分支
    _v = _get(values, "Time Domain")
    if _v is None:
        parts.append("滤波器和积分器时间域 = Continuous time")
    elif _same(_v, "Continuous time"):
        parts.append("滤波器和积分器时间域 = Continuous time")
    elif _same(_v, "Discrete time"):
        parts.append("滤波器和积分器时间域 = Discrete time")
    else:
        parts.append("滤波器和积分器时间域 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("离散时间滤波器和积分器采样时间 = 0.1")
    else:
        parts.append("离散时间滤波器和积分器采样时间 = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("离散时间积分方法 Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("离散时间积分方法 Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("离散时间积分方法 Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("离散时间积分方法 Forward = Trapezoidal")
    else:
        parts.append("离散时间积分方法 Forward = " + _one(_v))
    # Number of parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of parameters")
    if _v in (None, ''):
        parts.append("参数数量 = 1")
    else:
        parts.append("参数数量 = " + _one(_v))
    # Initial condition x0：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition x0")
    if _v in (None, ''):
        parts.append("初始参数值 = 0")
    else:
        parts.append("初始参数值 = " + _one(_v))
    # Forcing frequency omega (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Forcing frequency omega (rad/s)")
    if _v in (None, ''):
        parts.append("强制频率 = 1")
    else:
        parts.append("强制频率 = " + _one(_v))
    # Learning rate k：要填值或数据，取实例值或占位符
    _v = _get(values, "Learning rate k")
    if _v in (None, ''):
        parts.append("参数更新速率 = 1")
    else:
        parts.append("参数更新速率 = " + _one(_v))
    # Demodulation amplitude a：要填值或数据，取实例值或占位符
    _v = _get(values, "Demodulation amplitude a")
    if _v in (None, ''):
        parts.append("解调信号幅值 = 1")
    else:
        parts.append("解调信号幅值 = " + _one(_v))
    # Demodulation phase phi_1 (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demodulation phase phi_1 (rad)")
    if _v in (None, ''):
        parts.append("解调信号相位 = 0")
    else:
        parts.append("解调信号相位 = " + _one(_v))
    # Modulation amplitude b：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation amplitude b")
    if _v in (None, ''):
        parts.append("调制信号幅值 = 0.1")
    else:
        parts.append("调制信号幅值 = " + _one(_v))
    # Modulation phase phi_2 (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation phase phi_2 (rad)")
    if _v in (None, ''):
        parts.append("调制信号相位 = 0")
    else:
        parts.append("调制信号相位 = " + _one(_v))
    # Enable HPF：开关量，if/else 分支
    _v = _get(values, "Enable HPF")
    if _v is None:
        parts.append("启用目标函数信号的高通滤波 = 关")
    elif _on(_v):
        parts.append("启用目标函数信号的高通滤波 = 开")
    else:
        parts.append("启用目标函数信号的高通滤波 = 关")
    # HPF frequency omega_h (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "HPF frequency omega_h (rad/s)")
    if _v in (None, ''):
        parts.append("高通滤波器截止频率 = 1")
    else:
        parts.append("高通滤波器截止频率 = " + _one(_v))
    # Enable LPF：开关量，if/else 分支
    _v = _get(values, "Enable LPF")
    if _v is None:
        parts.append("启用解调信号的低通滤波 = 关")
    elif _on(_v):
        parts.append("启用解调信号的低通滤波 = 开")
    else:
        parts.append("启用解调信号的低通滤波 = 关")
    # LPF frequency omega_l (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "LPF frequency omega_l (rad/s)")
    if _v in (None, ''):
        parts.append("低通滤波器截止频率 ω l = 1")
    else:
        parts.append("低通滤波器截止频率 ω l = " + _one(_v))
    # Output estimated parameters：开关量，if/else 分支
    _v = _get(values, "Output estimated parameters")
    if _v is None:
        parts.append("添加估计参数输出端口 = 关")
    elif _on(_v):
        parts.append("添加估计参数输出端口 = 开")
    else:
        parts.append("添加估计参数输出端口 = 关")

