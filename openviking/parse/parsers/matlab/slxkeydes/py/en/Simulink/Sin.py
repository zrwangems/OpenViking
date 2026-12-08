# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Math Operations/Sine_Wave_Function.md
"""块描述：Sin（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sin"
TITLE = "Sine Wave Function"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Math Operations/Sine_Wave_Function.md",
    "Simulink/Sources/Sine_Wave.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate sine wave, using external signal as time source"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sine Wave Function block outputs a sinusoidal waveform. The block can operate in time-based or sample-based mode. Note This block is the same as the Sine Wave block that appears in the Math Operations library."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Time source signal scalar"),
    ("Output 1", "output", "Output sine wave signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sine type", "Sine type", "Type of sine wave", "choice", "Time based"),
    ("Time (t)", "Time (t)", "Source of time variable", "choice", "Use external signal"),
    ("Amplitude", "Amplitude", "Amplitude of the sine wave", "value", "1"),
    ("Bias", "Bias", "Constant added to sine wave", "value", "0"),
    ("Frequency (rad/sec)", "Frequency (rad/sec)", "Frequency of sine wave", "value", "1"),
    ("Phase (rad)", "Phase (rad)", "Phase shift of sine wave", "value", "0"),
    ("Samples per period", "Samples per period", "Samples per period", "value", "0"),
    ("Number of offset samples", "Number of offset samples", "Offset in number of time samples", "value", "0"),
    ("Sample time", "Sample time", "Sample period", "value", "0"),
    ("Interpret vector parameters as 1-D", "Interpret vector parameters as 1-D", "Output dimensions for one-row or one-column matrices", "toggle", "off"),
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
    # Sine type：选择量，按文档取值分支
    _v = _get(values, "Sine type")
    if _v is None:
        parts.append("Type of sine wave = Time based")
    elif _same(_v, "Time based"):
        parts.append("Type of sine wave = Time based")
    elif _same(_v, "Sample based"):
        parts.append("Type of sine wave = Sample based")
    else:
        parts.append("Type of sine wave = " + _one(_v))
    # Time (t)：选择量，按文档取值分支
    _v = _get(values, "Time (t)")
    if _v is None:
        parts.append("Source of time variable = Use external signal")
    elif _same(_v, "Use external signal"):
        parts.append("Source of time variable = Use external signal")
    elif _same(_v, "Use simulation time"):
        parts.append("Source of time variable = Use simulation time")
    else:
        parts.append("Source of time variable = " + _one(_v))
    # Amplitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude")
    if _v in (None, ''):
        parts.append("Amplitude of the sine wave = 1")
    else:
        parts.append("Amplitude of the sine wave = " + _one(_v))
    # Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("Constant added to sine wave = 0")
    else:
        parts.append("Constant added to sine wave = " + _one(_v))
    # Frequency (rad/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (rad/sec)")
    if _v in (None, ''):
        parts.append("Frequency of sine wave = 1")
    else:
        parts.append("Frequency of sine wave = " + _one(_v))
    # Phase (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase (rad)")
    if _v in (None, ''):
        parts.append("Phase shift of sine wave = 0")
    else:
        parts.append("Phase shift of sine wave = " + _one(_v))
    # Samples per period：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per period")
    if _v in (None, ''):
        parts.append("Samples per period = 0")
    else:
        parts.append("Samples per period = " + _one(_v))
    # Number of offset samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of offset samples")
    if _v in (None, ''):
        parts.append("Offset in number of time samples = 0")
    else:
        parts.append("Offset in number of time samples = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample period = 0")
    else:
        parts.append("Sample period = " + _one(_v))
    # Interpret vector parameters as 1-D：开关量，if/else 分支
    _v = _get(values, "Interpret vector parameters as 1-D")
    if _v is None:
        parts.append("Output dimensions for one-row or one-column matrices = off")
    elif _on(_v):
        parts.append("Output dimensions for one-row or one-column matrices = on")
    else:
        parts.append("Output dimensions for one-row or one-column matrices = off")

