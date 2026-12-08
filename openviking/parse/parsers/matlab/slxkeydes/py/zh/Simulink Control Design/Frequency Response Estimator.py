# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Frequency Response Estimation/Frequency_Response_Estimator.md
"""块描述：Frequency Response Estimator（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Frequency Response Estimator"
TITLE = "Frequency Response Estimator"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Frequency Response Estimation/Frequency_Response_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在仿真期间或实时地估计被控对象频率响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Frequency Response Estimator 模块，可以在仿真期间对实际被控对象实时执行基于实验的估计，也可以在 Simulink® 模型中执行该估计。为获得估计的频率响应，该模块会同时： 在标称工作点向被控对象注入扰动信号、从被控对象输出采集响应数据、计算估计的频率响应。 您需指定用于扰动被控对象和测量系统响应的频率。通过启动/停止信号触发估计过程。借助该信号，您可以在任何时间启动估计，通常是在被控对象处于标称工作点时。在频率响应收敛后停止估计。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "扰动前的被控对象输入 scalar"),
    ("y", "input", "被控对象输出 scalar"),
    ("start/stop", "input", "启动和停止估计实验 scalar"),
    ("w", "input", "用于估计实验的频率 vector"),
    ("amp", "input", "扰动幅值 scalar | vector"),
    ("u + Δu", "output", "受扰动的被控对象输入 scalar"),
    ("Δu", "output", "被控对象输入扰动 scalar"),
    ("data", "output", "实验数据 bus"),
    ("frd", "output", "估计的频率响应 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time (Ts)", "Sample time (Ts)", "实验采样时间", "value", "0.1"),
    ("Output Signal Configuration", "Output Signal Configuration", "提供控制信号加扰动或仅提供扰动 control action +", "choice", "perturbation"),
    ("Data Type", "Data Type", "浮点精度", "choice", "double"),
    ("Excitation signal source", "Excitation signal source", "激励信号源", "choice", "Block parameters"),
    ("Frequencies", "Frequencies", "用于估计的频率", "value", "[0.5 1 2]"),
    ("Frequency units", "Frequency units", "频率单位", "choice", "rad/s"),
    ("Amplitudes", "Amplitudes", "注入扰动的幅值", "value", "1"),
    ("Number of frequencies in the excitation signal", "Number of frequencies in the excitation signal", "外部提供的频率数", "value", "3"),
    ("Experiment mode", "Experiment mode", "实验模式", "choice", "Sinestream"),
    ("Number of settling periods", "Number of settling periods", "等待瞬态稳定的周期数", "value", "2"),
    ("Number of estimation periods", "Number of estimation periods", "稳定后用于估计的周期数", "value", "4"),
    ("Number of periods of the lowest frequency used for estimation", "Number of periods of the lowest frequency used for estimation", "数据收集窗口的持续时间", "value", "3"),
    ("Number of periods", "Number of periods", "PRBS 信号中的周期数", "value", "PRBS signal 1"),
    ("Signal order", "Signal order", "PRBS 信号阶数", "value", "12"),
    ("Use Auto-Generated Value", "Use Auto-Generated Value", "自动设置 PRBS 信号参数", "toggle", "off"),
    ("Estimation mode", "Estimation mode", "模块是执行估计还是仅收集响应数据", "choice", "Online"),
    ("Display Bode plot", "Display Bode plot", "绘制估计频率响应", "toggle", "off"),
    ("Baseline plant model", "Baseline plant model", "Bode 图基线模型", "value", "[]"),
    ("Refresh plot every N*Ts seconds where N is", "Refresh plot every N*Ts seconds where N is", "Bode 图的更新频率", "value", "Bode plot 100"),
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
    # Sample time (Ts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (Ts)")
    if _v in (None, ''):
        parts.append("实验采样时间 = 0.1")
    else:
        parts.append("实验采样时间 = " + _one(_v))
    # Output Signal Configuration：选择量，按文档取值分支
    _v = _get(values, "Output Signal Configuration")
    if _v is None:
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = perturbation")
    elif _same(_v, "perturbation"):
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = perturbation")
    elif _same(_v, "perturbation only"):
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = perturbation only")
    else:
        parts.append("提供控制信号加扰动或仅提供扰动 control action + = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("浮点精度 = double")
    elif _same(_v, "double"):
        parts.append("浮点精度 = double")
    elif _same(_v, "single"):
        parts.append("浮点精度 = single")
    else:
        parts.append("浮点精度 = " + _one(_v))
    # Excitation signal source：选择量，按文档取值分支
    _v = _get(values, "Excitation signal source")
    if _v is None:
        parts.append("激励信号源 = Block parameters")
    elif _same(_v, "Block parameters"):
        parts.append("激励信号源 = Block parameters")
    elif _same(_v, "External ports"):
        parts.append("激励信号源 = External ports")
    else:
        parts.append("激励信号源 = " + _one(_v))
    # Frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies")
    if _v in (None, ''):
        parts.append("用于估计的频率 = [0.5 1 2]")
    else:
        parts.append("用于估计的频率 = " + _one(_v))
    # Frequency units：选择量，按文档取值分支
    _v = _get(values, "Frequency units")
    if _v is None:
        parts.append("频率单位 = rad/s")
    elif _same(_v, "rad/s"):
        parts.append("频率单位 = rad/s")
    elif _same(_v, "Hz"):
        parts.append("频率单位 = Hz")
    else:
        parts.append("频率单位 = " + _one(_v))
    # Amplitudes：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitudes")
    if _v in (None, ''):
        parts.append("注入扰动的幅值 = 1")
    else:
        parts.append("注入扰动的幅值 = " + _one(_v))
    # Number of frequencies in the excitation signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of frequencies in the excitation signal")
    if _v in (None, ''):
        parts.append("外部提供的频率数 = 3")
    else:
        parts.append("外部提供的频率数 = " + _one(_v))
    # Experiment mode：选择量，按文档取值分支
    _v = _get(values, "Experiment mode")
    if _v is None:
        parts.append("实验模式 = Sinestream")
    elif _same(_v, "Sinestream"):
        parts.append("实验模式 = Sinestream")
    elif _same(_v, "Superposition"):
        parts.append("实验模式 = Superposition")
    elif _same(_v, "PRBS (since R2023a)"):
        parts.append("实验模式 = PRBS (since R2023a)")
    else:
        parts.append("实验模式 = " + _one(_v))
    # Number of settling periods：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of settling periods")
    if _v in (None, ''):
        parts.append("等待瞬态稳定的周期数 = 2")
    else:
        parts.append("等待瞬态稳定的周期数 = " + _one(_v))
    # Number of estimation periods：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of estimation periods")
    if _v in (None, ''):
        parts.append("稳定后用于估计的周期数 = 4")
    else:
        parts.append("稳定后用于估计的周期数 = " + _one(_v))
    # Number of periods of the lowest frequency used for estimation：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of periods of the lowest frequency used for estimation")
    if _v in (None, ''):
        parts.append("数据收集窗口的持续时间 = 3")
    else:
        parts.append("数据收集窗口的持续时间 = " + _one(_v))
    # Number of periods：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of periods")
    if _v in (None, ''):
        parts.append("PRBS 信号中的周期数 = 1")
    else:
        parts.append("PRBS 信号中的周期数 = " + _one(_v))
    # Signal order：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal order")
    if _v in (None, ''):
        parts.append("PRBS 信号阶数 = 12")
    else:
        parts.append("PRBS 信号阶数 = " + _one(_v))
    # Use Auto-Generated Value：开关量，if/else 分支
    _v = _get(values, "Use Auto-Generated Value")
    if _v is None:
        parts.append("自动设置 PRBS 信号参数 = 关")
    elif _on(_v):
        parts.append("自动设置 PRBS 信号参数 = 开")
    else:
        parts.append("自动设置 PRBS 信号参数 = 关")
    # Estimation mode：选择量，按文档取值分支
    _v = _get(values, "Estimation mode")
    if _v is None:
        parts.append("模块是执行估计还是仅收集响应数据 = Online")
    elif _same(_v, "Online"):
        parts.append("模块是执行估计还是仅收集响应数据 = Online")
    elif _same(_v, "Offline"):
        parts.append("模块是执行估计还是仅收集响应数据 = Offline")
    else:
        parts.append("模块是执行估计还是仅收集响应数据 = " + _one(_v))
    # Display Bode plot：开关量，if/else 分支
    _v = _get(values, "Display Bode plot")
    if _v is None:
        parts.append("绘制估计频率响应 = 关")
    elif _on(_v):
        parts.append("绘制估计频率响应 = 开")
    else:
        parts.append("绘制估计频率响应 = 关")
    # Baseline plant model：要填值或数据，取实例值或占位符
    _v = _get(values, "Baseline plant model")
    if _v in (None, ''):
        parts.append("Bode 图基线模型 = []")
    else:
        parts.append("Bode 图基线模型 = " + _one(_v))
    # Refresh plot every N*Ts seconds where N is：要填值或数据，取实例值或占位符
    _v = _get(values, "Refresh plot every N*Ts seconds where N is")
    if _v in (None, ''):
        parts.append("Bode 图的更新频率 = 100")
    else:
        parts.append("Bode 图的更新频率 = " + _one(_v))

