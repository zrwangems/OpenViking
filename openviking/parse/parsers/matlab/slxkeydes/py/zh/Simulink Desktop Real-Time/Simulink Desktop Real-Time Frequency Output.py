# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Desktop Real-Time/Frequency_Output.md
"""块描述：Simulink Desktop Real-Time Frequency Output（Simulink Desktop Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulink Desktop Real-Time Frequency Output"
TITLE = "Frequency Output"
TOOLBOX = "Simulink Desktop Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Desktop Real-Time/Frequency_Output.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "写入一个或多个频率或 PWM 输出通道"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Frequency Output 模块生成脉冲宽度调制方波，并将其输出到模拟输出。 该方波在低电平 (0) 和高电平 (1) 之间以指定频率和占空比交替变化。 以赫兹 (Hz) 为单位指定频率。 将占空比指定为从 0 到 1（含端点）的十进制小数。占空比决定输出信号值为高电平 (1) 的时间量。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Frequency", "input", "输出波形的频率（可选） vector"),
    ("Duty Cycle", "input", "输出波形的占空比（可选） vector"),
    ("Missed Ticks", "output", "错过的节拍计数（可选） double"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Install new board", "Install new board", "注册板卡 < no board selected >", "value", None),
    ("Delete current board", "Delete current board", "删除当前板卡 (button)", "value", None),
    ("Board setup", "Board setup", "设置板卡 (button)", "value", None),
    ("Sample time", "Sample time", "模块的采样时间", "choice", "0.1"),
    ("Maximum missed ticks", "Maximum missed ticks", "模型可以落后内核的定时器节拍数", "value", "10"),
    ("Show “Missed Ticks” port", "Show “Missed Ticks” port", "将错过的节拍数发送到 Missed Ticks 端口", "choice", "'off'"),
    ("Yield CPU when waiting", "Yield CPU when waiting", "内核等待硬件时让出 CPU", "choice", "'off'"),
    ("Output channels", "Output channels", "选择频率输出通道 vector", "value", None),
    ("Output signal frequency source", "Output signal frequency source", "指定输出频率", "choice", "(Hz) external"),
    ("Frequency", "Frequency", "指定输出频率 (Hz) scalar", "value", None),
    ("Frequency initial value", "Frequency initial value", "指定板卡在执行开始前生成的频率 scalar", "value", None),
    ("Frequency final value", "Frequency final value", "指定板卡在执行结束后生成的频率 scalar", "value", None),
    ("Output signal duty source", "Output signal duty source", "指定输出信号占空比的来源", "choice", "internal"),
    ("Duty", "Duty", "指定输出信号为高电平的时间", "choice", "0.5"),
    ("Duty initial value", "Duty initial value", "指定执行开始前板卡的占空比 0–1", "value", None),
    ("Duty final value", "Duty final value", "指定执行结束后板卡的占空比 0–1", "value", None),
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
    # Install new board：要填值或数据，取实例值或占位符
    _v = _get(values, "Install new board")
    if _v not in (None, ''):
        parts.append("注册板卡 < no board selected > = " + _one(_v))
    # Delete current board：要填值或数据，取实例值或占位符
    _v = _get(values, "Delete current board")
    if _v not in (None, ''):
        parts.append("删除当前板卡 (button) = " + _one(_v))
    # Board setup：要填值或数据，取实例值或占位符
    _v = _get(values, "Board setup")
    if _v not in (None, ''):
        parts.append("设置板卡 (button) = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("模块的采样时间 = 0.1")
    elif _same(_v, "0.1"):
        parts.append("模块的采样时间 = 0.1")
    elif _same(_v, "double"):
        parts.append("模块的采样时间 = double")
    else:
        parts.append("模块的采样时间 = " + _one(_v))
    # Maximum missed ticks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum missed ticks")
    if _v in (None, ''):
        parts.append("模型可以落后内核的定时器节拍数 = 10")
    else:
        parts.append("模型可以落后内核的定时器节拍数 = " + _one(_v))
    # Show “Missed Ticks” port：选择量，按文档取值分支
    _v = _get(values, "Show “Missed Ticks” port")
    if _v is None:
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'on'")
    else:
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = " + _one(_v))
    # Yield CPU when waiting：选择量，按文档取值分支
    _v = _get(values, "Yield CPU when waiting")
    if _v is None:
        parts.append("内核等待硬件时让出 CPU = 'off'")
    elif _same(_v, "'off'"):
        parts.append("内核等待硬件时让出 CPU = 'off'")
    elif _same(_v, "'on'"):
        parts.append("内核等待硬件时让出 CPU = 'on'")
    else:
        parts.append("内核等待硬件时让出 CPU = " + _one(_v))
    # Output channels：要填值或数据，取实例值或占位符
    _v = _get(values, "Output channels")
    if _v not in (None, ''):
        parts.append("选择频率输出通道 vector = " + _one(_v))
    # Output signal frequency source：选择量，按文档取值分支
    _v = _get(values, "Output signal frequency source")
    if _v is None:
        parts.append("指定输出频率 = (Hz) 的来源 external")
    elif _same(_v, "(Hz) external"):
        parts.append("指定输出频率 = (Hz) 的来源 external")
    elif _same(_v, "internal"):
        parts.append("指定输出频率 = internal")
    else:
        parts.append("指定输出频率 = " + _one(_v))
    # Frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency")
    if _v not in (None, ''):
        parts.append("指定输出频率 (Hz) scalar = " + _one(_v))
    # Frequency initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency initial value")
    if _v not in (None, ''):
        parts.append("指定板卡在执行开始前生成的频率 scalar = " + _one(_v))
    # Frequency final value：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency final value")
    if _v not in (None, ''):
        parts.append("指定板卡在执行结束后生成的频率 scalar = " + _one(_v))
    # Output signal duty source：选择量，按文档取值分支
    _v = _get(values, "Output signal duty source")
    if _v is None:
        parts.append("指定输出信号占空比的来源 = internal")
    elif _same(_v, "internal"):
        parts.append("指定输出信号占空比的来源 = internal")
    elif _same(_v, "external"):
        parts.append("指定输出信号占空比的来源 = external")
    else:
        parts.append("指定输出信号占空比的来源 = " + _one(_v))
    # Duty：选择量，按文档取值分支
    _v = _get(values, "Duty")
    if _v is None:
        parts.append("指定输出信号为高电平的时间 = 0.5")
    elif _same(_v, "0.5"):
        parts.append("指定输出信号为高电平的时间 = 0.5")
    elif _same(_v, "0–1"):
        parts.append("指定输出信号为高电平的时间 = 0–1")
    else:
        parts.append("指定输出信号为高电平的时间 = " + _one(_v))
    # Duty initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty initial value")
    if _v not in (None, ''):
        parts.append("指定执行开始前板卡的占空比 0–1 = " + _one(_v))
    # Duty final value：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty final value")
    if _v not in (None, ''):
        parts.append("指定执行结束后板卡的占空比 0–1 = " + _one(_v))

