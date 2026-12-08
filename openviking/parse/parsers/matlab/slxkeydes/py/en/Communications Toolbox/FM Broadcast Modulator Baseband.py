# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Modulation/Analog Baseband Modulation/FM_Broadcast_Modulator_Baseband.md
"""块描述：FM Broadcast Modulator Baseband（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FM Broadcast Modulator Baseband"
TITLE = "FM Broadcast Modulator Baseband"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Modulation/Analog Baseband Modulation/FM_Broadcast_Modulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Modulate using broadcast FM method"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The FM Broadcast Modulator Baseband block creates the FM channel structure for broadcast of an FM signal. For more details, see Algorithms. This icon shows the block with all ports enabled."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In1", "input", "Audio signal N -element column vector | 2-by- N matrix"),
    ("In2", "input", "RDS (or RBDS) signal N -element column vector | 2-by- N matrix"),
    ("Out", "output", "FM-modulated baseband signal column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample rate (Hz)", "Sample rate (Hz)", "Output signal sample rate", "value", "240e3"),
    ("Frequency deviation (Hz)", "Frequency deviation (Hz)", "Peak deviation of modulator output signal frequency", "value", "75e3"),
    ("Pre-emphasis filter time constant (s)", "Pre-emphasis filter time constant (s)", "Pre-emphasis highpass filter time constant", "value", "7.5e-05"),
    ("Sample rate of audio input signal (Hz)", "Sample rate of audio input signal (Hz)", "Sample rate of input audio signal", "value", "48000"),
    ("Stereo audio", "Stereo audio", "Option to enable stereo modulation", "toggle", "off"),
    ("RDS/RBDS modulation", "RDS/RBDS modulation", "Option to enable RDS", "choice", "(or RBDS) waveform modulation off"),
    ("Oversampling factor of RDS/RBDS input", "Oversampling factor of RDS/RBDS input", "Oversampling factor of RDS", "value", "(or RBDS) input signal 10"),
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
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Output signal sample rate = 240e3")
    else:
        parts.append("Output signal sample rate = " + _one(_v))
    # Frequency deviation (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency deviation (Hz)")
    if _v in (None, ''):
        parts.append("Peak deviation of modulator output signal frequency = 75e3")
    else:
        parts.append("Peak deviation of modulator output signal frequency = " + _one(_v))
    # Pre-emphasis filter time constant (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pre-emphasis filter time constant (s)")
    if _v in (None, ''):
        parts.append("Pre-emphasis highpass filter time constant = 7.5e-05")
    else:
        parts.append("Pre-emphasis highpass filter time constant = " + _one(_v))
    # Sample rate of audio input signal (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate of audio input signal (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of input audio signal = 48000")
    else:
        parts.append("Sample rate of input audio signal = " + _one(_v))
    # Stereo audio：开关量，if/else 分支
    _v = _get(values, "Stereo audio")
    if _v is None:
        parts.append("Option to enable stereo modulation = off")
    elif _on(_v):
        parts.append("Option to enable stereo modulation = on")
    else:
        parts.append("Option to enable stereo modulation = off")
    # RDS/RBDS modulation：选择量，按文档取值分支
    _v = _get(values, "RDS/RBDS modulation")
    if _v is None:
        parts.append("Option to enable RDS = (or RBDS) waveform modulation off")
    elif _same(_v, "(or RBDS) waveform modulation off"):
        parts.append("Option to enable RDS = (or RBDS) waveform modulation off")
    elif _same(_v, "on"):
        parts.append("Option to enable RDS = on")
    else:
        parts.append("Option to enable RDS = " + _one(_v))
    # Oversampling factor of RDS/RBDS input：要填值或数据，取实例值或占位符
    _v = _get(values, "Oversampling factor of RDS/RBDS input")
    if _v in (None, ''):
        parts.append("Oversampling factor of RDS = (or RBDS) input signal 10")
    else:
        parts.append("Oversampling factor of RDS = " + _one(_v))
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

