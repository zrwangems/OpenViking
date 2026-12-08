# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Desktop Real-Time/Internet of Things/ThingSpeak_Input.md
"""块描述：Simulink Desktop Real-Time ThingSpeak Input（Simulink Desktop Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulink Desktop Real-Time ThingSpeak Input"
TITLE = "ThingSpeak Input"
TOOLBOX = "Simulink Desktop Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Desktop Real-Time/Internet of Things/ThingSpeak_Input.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 ThingSpeak 通道读取输入字段"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "ThingSpeak Input 模块从 ThingSpeak™ 通道读取数值数据。 默认情况下，此模块使用公共 ThingSpeak 服务器 api.thingspeak.com。要配置 ThingSpeak 通道，请点击 Configure channel parameters。 要访问 Channel number 的网页，请点击 View channel web page。 此模块不会将 ThingSpeak 时间戳与仿真时间同步。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "从通道读取的数据 numeric"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Channel number", "Channel number", "正在访问的 ThingSpeak 通道", "choice", "Read-only: 0"),
    ("Configure channel parameters", "Configure channel parameters", "选择并配置要访问的通道 (button)", "value", None),
    ("ThingSpeak server", "ThingSpeak server", "用于数据传输的服务器", "value", "api.thingspeak.com"),
    ("Channel ID", "Channel ID", "唯一通道", "choice", "12397"),
    ("Read API key", "Read API key", "用于从通道读取的访问密钥 character vector", "value", None),
    ("Update period (secs)", "Update period (secs)", "读取更新周期，以秒为单位", "choice", "20"),
    ("View channel web page", "View channel web page", "访问通道网页 (button)", "value", None),
    ("Sample time", "Sample time", "模块的采样时间", "choice", "0.1"),
    ("Maximum missed ticks", "Maximum missed ticks", "模型可以落后内核的定时器节拍数", "value", "10"),
    ("Show “Missed Ticks” port", "Show “Missed Ticks” port", "将错过的节拍数发送到 Missed Ticks 端口", "choice", "'off'"),
    ("Yield CPU when waiting", "Yield CPU when waiting", "内核等待硬件时让出 CPU", "choice", "'off'"),
    ("Channel fields to read", "Channel fields to read", "定义要读取通道的哪些部分", "choice", "1"),
    ("Output data type", "Output data type", "定义输出端口的数据类型", "value", "double"),
    ("Mode", "Mode", "定义类型的方法", "value", "Built in"),
    ("Type", "Type", "数据类型选择器", "value", "double"),
    ("Data type override", "Data type override", "信号类型不匹配时的策略", "choice", "inherit"),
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
    # Channel number：选择量，按文档取值分支
    _v = _get(values, "Channel number")
    if _v is None:
        parts.append("正在访问的 ThingSpeak 通道 = Read-only: 0")
    elif _same(_v, "Read-only: 0"):
        parts.append("正在访问的 ThingSpeak 通道 = Read-only: 0")
    elif _same(_v, "numeric"):
        parts.append("正在访问的 ThingSpeak 通道 = numeric")
    else:
        parts.append("正在访问的 ThingSpeak 通道 = " + _one(_v))
    # Configure channel parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Configure channel parameters")
    if _v not in (None, ''):
        parts.append("选择并配置要访问的通道 (button) = " + _one(_v))
    # ThingSpeak server：要填值或数据，取实例值或占位符
    _v = _get(values, "ThingSpeak server")
    if _v in (None, ''):
        parts.append("用于数据传输的服务器 = api.thingspeak.com")
    else:
        parts.append("用于数据传输的服务器 = " + _one(_v))
    # Channel ID：选择量，按文档取值分支
    _v = _get(values, "Channel ID")
    if _v is None:
        parts.append("唯一通道 = 12397")
    elif _same(_v, "12397"):
        parts.append("唯一通道 = 12397")
    elif _same(_v, "numeric"):
        parts.append("唯一通道 = numeric")
    else:
        parts.append("唯一通道 = " + _one(_v))
    # Read API key：要填值或数据，取实例值或占位符
    _v = _get(values, "Read API key")
    if _v not in (None, ''):
        parts.append("用于从通道读取的访问密钥 character vector = " + _one(_v))
    # Update period (secs)：选择量，按文档取值分支
    _v = _get(values, "Update period (secs)")
    if _v is None:
        parts.append("读取更新周期，以秒为单位 = 20")
    elif _same(_v, "20"):
        parts.append("读取更新周期，以秒为单位 = 20")
    elif _same(_v, "numeric"):
        parts.append("读取更新周期，以秒为单位 = numeric")
    else:
        parts.append("读取更新周期，以秒为单位 = " + _one(_v))
    # View channel web page：要填值或数据，取实例值或占位符
    _v = _get(values, "View channel web page")
    if _v not in (None, ''):
        parts.append("访问通道网页 (button) = " + _one(_v))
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
    # Channel fields to read：选择量，按文档取值分支
    _v = _get(values, "Channel fields to read")
    if _v is None:
        parts.append("定义要读取通道的哪些部分 = 1")
    elif _same(_v, "1"):
        parts.append("定义要读取通道的哪些部分 = 1")
    elif _same(_v, "[1–8]"):
        parts.append("定义要读取通道的哪些部分 = [1–8]")
    else:
        parts.append("定义要读取通道的哪些部分 = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("定义输出端口的数据类型 = double")
    else:
        parts.append("定义输出端口的数据类型 = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("定义类型的方法 = Built in")
    else:
        parts.append("定义类型的方法 = " + _one(_v))
    # Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Type")
    if _v in (None, ''):
        parts.append("数据类型选择器 = double")
    else:
        parts.append("数据类型选择器 = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("信号类型不匹配时的策略 = inherit")
    elif _same(_v, "inherit"):
        parts.append("信号类型不匹配时的策略 = inherit")
    elif _same(_v, "off"):
        parts.append("信号类型不匹配时的策略 = off")
    else:
        parts.append("信号类型不匹配时的策略 = " + _one(_v))

