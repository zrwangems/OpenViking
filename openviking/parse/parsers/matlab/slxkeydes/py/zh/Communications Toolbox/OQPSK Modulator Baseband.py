# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Modulation/Digital Baseband Modulation/PSK/OQPSK_Modulator_Baseband.md
"""块描述：OQPSK Modulator Baseband（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OQPSK Modulator Baseband"
TITLE = "OQPSK Modulator Baseband"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Modulation/Digital Baseband Modulation/PSK/OQPSK_Modulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 OQPSK 方法进行调制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "OQPSK Modulator Baseband 模块使用偏移正交相移键控（OQPSK）方法对输入信号进行调制，并对波形应用脉冲成形滤波。有关详细信息，请参阅 Pulse Shaping Filter。输出是调制信号的基带表示。 有关调制器-解调器对处理所产生延迟的信息，请参阅 Modulation Delays。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入数据 integer column vector | bit column vector"),
    ("Out", "output", "输出基带波形 column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input type", "Input type", "输入类型", "value", None),
    ("Symbol mapping", "Symbol mapping", "信号星座位映射", "value", "Gray"),
    ("Phase offset (rad)", "Phase offset (rad)", "信号星座第零点的相位", "value", "0"),
    ("View Constellation", "View Constellation", "绘制参考星座的选项 button", "action", None),
    ("Pulse shape", "Pulse shape", "滤波脉冲形状", "choice", "Half sine"),
    ("Rolloff factor", "Rolloff factor", "升余弦滤波器滚降因子", "value", "0.2"),
    ("Filter span (in symbols)", "Filter span (in symbols)", "滤波器长度", "value", "10"),
    ("Filter numerator", "Filter numerator", "滤波器分子", "value", "[0.7071 0.7071]"),
    ("Filter Denominator", "Filter Denominator", "滤波器分母", "value", "1"),
    ("Samples per symbol", "Samples per symbol", "每个符号的采样数", "value", "4"),
    ("Rate options", "Rate options", "处理速率选项", "choice", "Enforce single-rate processing"),
    ("Output data type", "Output data type", "输出数据类型", "choice", "double"),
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
    # Input type：要填值或数据，取实例值或占位符
    _v = _get(values, "Input type")
    if _v not in (None, ''):
        parts.append("输入类型 = " + _one(_v))
    # Symbol mapping：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol mapping")
    if _v in (None, ''):
        parts.append("信号星座位映射 = Gray")
    else:
        parts.append("信号星座位映射 = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("信号星座第零点的相位 = 0")
    else:
        parts.append("信号星座第零点的相位 = " + _one(_v))
    # View Constellation：按钮型，只有帮助说明
    parts.append("绘制参考星座的选项")
    # Pulse shape：选择量，按文档取值分支
    _v = _get(values, "Pulse shape")
    if _v is None:
        parts.append("滤波脉冲形状 = Half sine")
    elif _same(_v, "Half sine"):
        parts.append("滤波脉冲形状 = Half sine")
    elif _same(_v, "Normal raised cosine"):
        parts.append("滤波脉冲形状 = Normal raised cosine")
    elif _same(_v, "Root raised cosine"):
        parts.append("滤波脉冲形状 = Root raised cosine")
    elif _same(_v, "Custom"):
        parts.append("滤波脉冲形状 = Custom")
    else:
        parts.append("滤波脉冲形状 = " + _one(_v))
    # Rolloff factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolloff factor")
    if _v in (None, ''):
        parts.append("升余弦滤波器滚降因子 = 0.2")
    else:
        parts.append("升余弦滤波器滚降因子 = " + _one(_v))
    # Filter span (in symbols)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter span (in symbols)")
    if _v in (None, ''):
        parts.append("滤波器长度 = 10")
    else:
        parts.append("滤波器长度 = " + _one(_v))
    # Filter numerator：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter numerator")
    if _v in (None, ''):
        parts.append("滤波器分子 = [0.7071 0.7071]")
    else:
        parts.append("滤波器分子 = " + _one(_v))
    # Filter Denominator：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter Denominator")
    if _v in (None, ''):
        parts.append("滤波器分母 = 1")
    else:
        parts.append("滤波器分母 = " + _one(_v))
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("每个符号的采样数 = 4")
    else:
        parts.append("每个符号的采样数 = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("处理速率选项 = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("处理速率选项 = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("处理速率选项 = Allow multirate processing")
    else:
        parts.append("处理速率选项 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("输出数据类型 = double")
    elif _same(_v, "double"):
        parts.append("输出数据类型 = double")
    elif _same(_v, "single"):
        parts.append("输出数据类型 = single")
    else:
        parts.append("输出数据类型 = " + _one(_v))

