# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Modulation/GMSK_Modulator.md
"""块描述：GMSK Modulator（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "GMSK Modulator"
TITLE = "GMSK Modulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/GMSK_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用高斯最小频移键控 (GMSK) 方法调制数据位"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "GMSK Modulator 模块使用高斯最小频移键控 (GMSK) 方法调制数据位。该模块支持标量输入，并输出调制后的复值标量或列向量数据符号，同时提供 valid 和 ready 控制信号。该模块使您能够更有效地使用带宽，并有助于减少多径衰落和信号失真引起的问题。 您可以将此模块用于全球移动通信系统 (GSM)、卫星通信、蓝牙、军事通信、战术无线电、无人机控制/指挥和导弹通信等应用。该模块提供适合 HDL 代码生成和硬件部署的接口和架构。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "数据比特 scalar"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "调制后的复值输出数据符号 complex scalar | complex column vector"),
    ("valid", "output", "指示有效的输出数据 scalar"),
    ("ready", "output", "指示模块已就绪 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Bandwidth time product", "Bandwidth time product", "高斯脉冲形状的带宽与符号时间的乘积", "value", "Gaussian pulse shape 0.3"),
    ("Pulse length", "Pulse length", "脉冲长度", "value", "8"),
    ("Symbol prehistory", "Symbol prehistory", "符号前史", "value", "1"),
    ("Phase offset (rad)", "Phase offset (rad)", "调制波形的相位偏移", "value", "0"),
    ("Number of samples per symbol", "Number of samples per symbol", "每个符号的采样数", "choice", "4"),
    ("Number of data points", "Number of data points", "数据点数", "value", "1024"),
    ("Output type", "Output type", "输出类型", "value", None),
    ("Output word length", "Output word length", "输出字长", "value", "16"),
    ("Enable reset input port", "Enable reset input port", "重置信号", "toggle", "off"),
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
    # Bandwidth time product：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth time product")
    if _v in (None, ''):
        parts.append("高斯脉冲形状的带宽与符号时间的乘积 = 0.3")
    else:
        parts.append("高斯脉冲形状的带宽与符号时间的乘积 = " + _one(_v))
    # Pulse length：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse length")
    if _v in (None, ''):
        parts.append("脉冲长度 = 8")
    else:
        parts.append("脉冲长度 = " + _one(_v))
    # Symbol prehistory：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol prehistory")
    if _v in (None, ''):
        parts.append("符号前史 = 1")
    else:
        parts.append("符号前史 = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("调制波形的相位偏移 = 0")
    else:
        parts.append("调制波形的相位偏移 = " + _one(_v))
    # Number of samples per symbol：选择量，按文档取值分支
    _v = _get(values, "Number of samples per symbol")
    if _v is None:
        parts.append("每个符号的采样数 = 4")
    elif _same(_v, "4"):
        parts.append("每个符号的采样数 = 4")
    elif _same(_v, "in the range 1 to 64"):
        parts.append("每个符号的采样数 = in the range 1 to 64")
    else:
        parts.append("每个符号的采样数 = " + _one(_v))
    # Number of data points：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points")
    if _v in (None, ''):
        parts.append("数据点数 = 1024")
    else:
        parts.append("数据点数 = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("输出类型 = " + _one(_v))
    # Output word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output word length")
    if _v in (None, ''):
        parts.append("输出字长 = 16")
    else:
        parts.append("输出字长 = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("重置信号 = 关")
    elif _on(_v):
        parts.append("重置信号 = 开")
    else:
        parts.append("重置信号 = 关")

