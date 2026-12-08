# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Audio Toolbox/Measurements/Voice_Activity_Detector.md
"""块描述：audio.simulink.VoiceActivityDetector（Audio Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.VoiceActivityDetector"
TITLE = "Voice Activity Detector"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Audio Toolbox/Measurements/Voice_Activity_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Detect presence of speech in audio signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Voice Activity Detector block detects the presence of speech in an audio signal. You can also use the Voice Activity Detector block to output an estimate of the noise variance per frequency bin."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "Input signal matrix | 1-D vector"),
    ("SilenceToSpeech", "input", "Threshold (dB) scalar in the range [0, 1]"),
    ("SpeechToSilence", "input", "Threshold (dB) scalar in the range [0, 1]"),
    ("P", "output", "Probability that speech is present scalar | row vector"),
    ("N", "output", "Estimate of noise variance per frequency bin column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Domain of the input", "Domain of the input", "Domain of the input", "choice", "Time"),
    ("Window", "Window", "Windowing function applied before FFT", "choice", "Hann"),
    ("Sidelobe attenuation of the window (dB)", "Sidelobe attenuation of the window (dB)", "Sidelobe attenuation of the window", "value", "(dB) 60"),
    ("Inherit FFT length from input dimensions", "Inherit FFT length from input dimensions", "Set FFT length to number of input samples", "toggle", "on"),
    ("FFT length", "FFT length", "Number of bins in frequency domain", "value", "1024"),
    ("Probability of transition from a silence frame to a speech frame", "Probability of transition from a silence frame to a speech frame", "Probability that a speech frame follows a silence frame", "value", "0.2"),
    ("Probability of transition from a speech frame to a silence frame", "Probability of transition from a speech frame to a silence frame", "Probability that a silence frame follows a speech frame", "value", "0.1"),
    ("Output noise variance", "Output noise variance", "Output estimate of noise variance per frequency bin", "toggle", "off"),
    ("Simulate using", "Simulate using", "Specify type of simulation to run", "choice", "Code generation"),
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
    # Domain of the input：选择量，按文档取值分支
    _v = _get(values, "Domain of the input")
    if _v is None:
        parts.append("Domain of the input = Time")
    elif _same(_v, "Time"):
        parts.append("Domain of the input = Time")
    elif _same(_v, "Frequency"):
        parts.append("Domain of the input = Frequency")
    else:
        parts.append("Domain of the input = " + _one(_v))
    # Window：选择量，按文档取值分支
    _v = _get(values, "Window")
    if _v is None:
        parts.append("Windowing function applied before FFT = Hann")
    elif _same(_v, "Hann"):
        parts.append("Windowing function applied before FFT = Hann")
    elif _same(_v, "Chebyshev"):
        parts.append("Windowing function applied before FFT = Chebyshev")
    elif _same(_v, "Flat Top"):
        parts.append("Windowing function applied before FFT = Flat Top")
    elif _same(_v, "Hamming"):
        parts.append("Windowing function applied before FFT = Hamming")
    elif _same(_v, "Kaiser"):
        parts.append("Windowing function applied before FFT = Kaiser")
    elif _same(_v, "Rectangular"):
        parts.append("Windowing function applied before FFT = Rectangular")
    else:
        parts.append("Windowing function applied before FFT = " + _one(_v))
    # Sidelobe attenuation of the window (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sidelobe attenuation of the window (dB)")
    if _v in (None, ''):
        parts.append("Sidelobe attenuation of the window = (dB) 60")
    else:
        parts.append("Sidelobe attenuation of the window = " + _one(_v))
    # Inherit FFT length from input dimensions：开关量，if/else 分支
    _v = _get(values, "Inherit FFT length from input dimensions")
    if _v is None:
        parts.append("Set FFT length to number of input samples = on")
    elif _on(_v):
        parts.append("Set FFT length to number of input samples = on")
    else:
        parts.append("Set FFT length to number of input samples = off")
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("Number of bins in frequency domain = 1024")
    else:
        parts.append("Number of bins in frequency domain = " + _one(_v))
    # Probability of transition from a silence frame to a speech frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of transition from a silence frame to a speech frame")
    if _v in (None, ''):
        parts.append("Probability that a speech frame follows a silence frame = 0.2")
    else:
        parts.append("Probability that a speech frame follows a silence frame = " + _one(_v))
    # Probability of transition from a speech frame to a silence frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of transition from a speech frame to a silence frame")
    if _v in (None, ''):
        parts.append("Probability that a silence frame follows a speech frame = 0.1")
    else:
        parts.append("Probability that a silence frame follows a speech frame = " + _one(_v))
    # Output noise variance：开关量，if/else 分支
    _v = _get(values, "Output noise variance")
    if _v is None:
        parts.append("Output estimate of noise variance per frequency bin = off")
    elif _on(_v):
        parts.append("Output estimate of noise variance per frequency bin = on")
    else:
        parts.append("Output estimate of noise variance per frequency bin = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Specify type of simulation to run = Interpreted execution")
    else:
        parts.append("Specify type of simulation to run = " + _one(_v))

