# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Channels/AWGN_Channel.md
"""块描述：AWGN Channel（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "AWGN Channel"
TITLE = "AWGN Channel"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Channels/AWGN_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Add white Gaussian noise to input signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The AWGN Channel block adds white Gaussian noise to the input signal. It inherits the sample time from the input signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input data signal vector | matrix"),
    ("Var", "input", "Variance of additive white Gaussian noise positive scalar | vector"),
    ("Out", "output", "Output data signal vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mode", "Mode", "Variance mode Signal to noise ratio", "choice", "(SNR)"),
    ("SNR (dB)", "SNR (dB)", "Ratio of signal power to noise power", "value", "10"),
    ("Eb/No (dB)", "Eb/No (dB)", "Ratio of information bit energy per symbol to noise power spectral density", "value", "10"),
    ("Es/No (dB)", "Es/No (dB)", "Ratio of information symbol energy per symbol to noise power spectral density", "value", "10"),
    ("Number of bits per symbol", "Number of bits per symbol", "Number of bits in each input symbol", "value", "1"),
    ("Input signal power, referenced to 1 ohm (watts)", "Input signal power, referenced to 1 ohm (watts)", "Mean square power of input", "value", "1"),
    ("Specify symbol duration in seconds", "Specify symbol duration in seconds", "Specify symbol duration in seconds", "toggle", "off"),
    ("Samples per symbol", "Samples per symbol", "Samples per symbol", "value", "1"),
    ("Symbol period (s)", "Symbol period (s)", "Symbol period in seconds", "value", "[1 2 4]"),
    ("Noise variance source", "Noise variance source", "Noise variance source", "choice", "Parameter"),
    ("Noise variance", "Noise variance", "Variance of white", "value", "Gaussian noise 1"),
    ("Random number source", "Random number source", "Random number source", "choice", "Global stream"),
    ("Initial seed", "Initial seed", "Noise generator initial seed", "value", "67"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Code generation"),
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
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("Variance mode Signal to noise ratio = (SNR)")
    elif _same(_v, "(SNR)"):
        parts.append("Variance mode Signal to noise ratio = (SNR)")
    elif _same(_v, "Signal to noise ratio (Eb/No)"):
        parts.append("Variance mode Signal to noise ratio = Signal to noise ratio (Eb/No)")
    elif _same(_v, "Signal to noise ratio (Es/No)"):
        parts.append("Variance mode Signal to noise ratio = Signal to noise ratio (Es/No)")
    elif _same(_v, "Variance"):
        parts.append("Variance mode Signal to noise ratio = Variance")
    else:
        parts.append("Variance mode Signal to noise ratio = " + _one(_v))
    # SNR (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "SNR (dB)")
    if _v in (None, ''):
        parts.append("Ratio of signal power to noise power = 10")
    else:
        parts.append("Ratio of signal power to noise power = " + _one(_v))
    # Eb/No (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Eb/No (dB)")
    if _v in (None, ''):
        parts.append("Ratio of information bit energy per symbol to noise power spectral density = 10")
    else:
        parts.append("Ratio of information bit energy per symbol to noise power spectral density = " + _one(_v))
    # Es/No (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Es/No (dB)")
    if _v in (None, ''):
        parts.append("Ratio of information symbol energy per symbol to noise power spectral density = 10")
    else:
        parts.append("Ratio of information symbol energy per symbol to noise power spectral density = " + _one(_v))
    # Number of bits per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits per symbol")
    if _v in (None, ''):
        parts.append("Number of bits in each input symbol = 1")
    else:
        parts.append("Number of bits in each input symbol = " + _one(_v))
    # Input signal power, referenced to 1 ohm (watts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input signal power, referenced to 1 ohm (watts)")
    if _v in (None, ''):
        parts.append("Mean square power of input = 1")
    else:
        parts.append("Mean square power of input = " + _one(_v))
    # Specify symbol duration in seconds：开关量，if/else 分支
    _v = _get(values, "Specify symbol duration in seconds")
    if _v is None:
        parts.append("Specify symbol duration in seconds = off")
    elif _on(_v):
        parts.append("Specify symbol duration in seconds = on")
    else:
        parts.append("Specify symbol duration in seconds = off")
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("Samples per symbol = 1")
    else:
        parts.append("Samples per symbol = " + _one(_v))
    # Symbol period (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol period (s)")
    if _v in (None, ''):
        parts.append("Symbol period in seconds = [1 2 4]")
    else:
        parts.append("Symbol period in seconds = " + _one(_v))
    # Noise variance source：选择量，按文档取值分支
    _v = _get(values, "Noise variance source")
    if _v is None:
        parts.append("Noise variance source = Parameter")
    elif _same(_v, "Parameter"):
        parts.append("Noise variance source = Parameter")
    elif _same(_v, "Input port"):
        parts.append("Noise variance source = Input port")
    else:
        parts.append("Noise variance source = " + _one(_v))
    # Noise variance：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise variance")
    if _v in (None, ''):
        parts.append("Variance of white = Gaussian noise 1")
    else:
        parts.append("Variance of white = " + _one(_v))
    # Random number source：选择量，按文档取值分支
    _v = _get(values, "Random number source")
    if _v is None:
        parts.append("Random number source = Global stream")
    elif _same(_v, "Global stream"):
        parts.append("Random number source = Global stream")
    elif _same(_v, "mt19937ar with seed"):
        parts.append("Random number source = mt19937ar with seed")
    else:
        parts.append("Random number source = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("Noise generator initial seed = 67")
    else:
        parts.append("Noise generator initial seed = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

