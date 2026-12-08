# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Slew_Rate.md
"""块描述：SlewRate（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SlewRate"
TITLE = "Slew Rate"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Slew_Rate.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对逻辑门的幅度、上升和下降时间以及传播延迟进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Slew Rate 模块将逻辑信号转换为具有用户定义的有限压摆率和传播延迟的信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("events", "input", "输入信号 scalar"),
    ("wave", "output", "输出信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output step size calculation", "Output step size calculation", "定义如何计算输出步长", "choice", "Default"),
    ("Maximum frequency of interest (Hz)", "Maximum frequency of interest (Hz)", "输出端感兴趣的最大频率", "value", "11e9"),
    ("Output sample interval", "Output sample interval", "输出采样间隔", "value", "23ps"),
    ("Minimum 20%-80% rise/fall time", "Minimum 20%-80% rise/fall time", "输出端为进行有意义的仿真所需的最小上升/下降时间", "value", "23ps"),
    ("Rise/fall time (s)", "Rise/fall time (s)", "输出端的 20%-80% 上升时间", "value", "30e-12"),
    ("Slew rate for 20%-80% edge of unit amplitude signal", "Slew rate for 20%-80% edge of unit amplitude signal", "输出端 20%-80% 边沿的压摆率", "value", "56GHz"),
    ("Minimum propagation delay", "Minimum propagation delay", "为进行有意义的仿真所需的最小传播延迟", "value", "48ps"),
    ("Propagation delay (s)", "Propagation delay (s)", "上升沿的传播延迟", "value", "48e-12"),
    ("Enable increased buffer size", "Enable increased buffer size", "启用增加的缓冲区大小 button", "action", None),
    ("Buffer size", "Buffer size", "模块的缓冲区大小", "value", "10"),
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
    # Output step size calculation：选择量，按文档取值分支
    _v = _get(values, "Output step size calculation")
    if _v is None:
        parts.append("定义如何计算输出步长 = Default")
    elif _same(_v, "Default"):
        parts.append("定义如何计算输出步长 = Default")
    elif _same(_v, "Advanced"):
        parts.append("定义如何计算输出步长 = Advanced")
    else:
        parts.append("定义如何计算输出步长 = " + _one(_v))
    # Maximum frequency of interest (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum frequency of interest (Hz)")
    if _v in (None, ''):
        parts.append("输出端感兴趣的最大频率 = 11e9")
    else:
        parts.append("输出端感兴趣的最大频率 = " + _one(_v))
    # Output sample interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Output sample interval")
    if _v in (None, ''):
        parts.append("输出采样间隔 = 23ps")
    else:
        parts.append("输出采样间隔 = " + _one(_v))
    # Minimum 20%-80% rise/fall time：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum 20%-80% rise/fall time")
    if _v in (None, ''):
        parts.append("输出端为进行有意义的仿真所需的最小上升/下降时间 = 23ps")
    else:
        parts.append("输出端为进行有意义的仿真所需的最小上升/下降时间 = " + _one(_v))
    # Rise/fall time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time (s)")
    if _v in (None, ''):
        parts.append("输出端的 20%-80% 上升时间 = 30e-12")
    else:
        parts.append("输出端的 20%-80% 上升时间 = " + _one(_v))
    # Slew rate for 20%-80% edge of unit amplitude signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Slew rate for 20%-80% edge of unit amplitude signal")
    if _v in (None, ''):
        parts.append("输出端 20%-80% 边沿的压摆率 = 56GHz")
    else:
        parts.append("输出端 20%-80% 边沿的压摆率 = " + _one(_v))
    # Minimum propagation delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum propagation delay")
    if _v in (None, ''):
        parts.append("为进行有意义的仿真所需的最小传播延迟 = 48ps")
    else:
        parts.append("为进行有意义的仿真所需的最小传播延迟 = " + _one(_v))
    # Propagation delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation delay (s)")
    if _v in (None, ''):
        parts.append("上升沿的传播延迟 = 48e-12")
    else:
        parts.append("上升沿的传播延迟 = " + _one(_v))
    # Enable increased buffer size：按钮型，只有帮助说明
    parts.append("启用增加的缓冲区大小")
    # Buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size")
    if _v in (None, ''):
        parts.append("模块的缓冲区大小 = 10")
    else:
        parts.append("模块的缓冲区大小 = " + _one(_v))

