# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/General Control/Programmable_Signal_Generator_Three_Phase.md
"""块描述：Programmable Signal Generator (Three-Phase)（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Programmable Signal Generator (Three-Phase)"
TITLE = "Programmable Signal Generator (Three-Phase)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/General Control/Programmable_Signal_Generator_Three_Phase.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time three-phase sinusoidal signal generator with programmable magnitude, phase, frequency, and overlapping harmonics"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Programmable Signal Generator (Three-Phase) generates a three-phase sinusoidal signal with programmable magnitude, phase, and frequency over time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("abc", "output", "Three-phase sinusoidal signal vector"),
    ("m", "output", "Signal measurements vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time", "Sample time", "Block sample time", "value", "1e-5"),
    ("Variation configuration", "Variation configuration", "Type of magnitude variation", "choice", "Constant"),
    ("Magnitude (value)", "Magnitude (value)", "Magnitude of generated three-phase sine wave", "value", "100"),
    ("Rate of change (value/s)", "Rate of change (value/s)", "Magnitude rate of change", "value", "100"),
    ("Step value (value)", "Step value (value)", "Magnitude step value", "value", "100"),
    ("Modulation magnitude", "Modulation magnitude", "Modulation magnitude", "value", "50"),
    ("Modulation frequency", "Modulation frequency", "Modulation frequency", "value", "10"),
    ("Start time", "Start time", "Start time of magnitude variation", "value", "0.1"),
    ("Stop time", "Stop time", "Stop time of magnitude variation", "value", "0.6"),
    ("Table data", "Table data", "Magnitude table values", "value", "[0 30 60 90]"),
    ("Time values", "Time values", "Magnitude time values", "value", "[0 0.3 0.6 0.9]"),
    ("Frequency (Hz)", "Frequency (Hz)", "Frequency of generated three-phase sine wave", "value", "100"),
    ("Rate of change (Hz/s)", "Rate of change (Hz/s)", "Frequency rate of change", "value", "100"),
    ("Step value (Hz)", "Step value (Hz)", "Frequency step value", "value", "100"),
    ("Phase shift (deg)", "Phase shift (deg)", "Phase shift of generated three-phase sine wave", "value", "100"),
    ("Rate of change (deg/s)", "Rate of change (deg/s)", "Phase rate of change", "value", "100"),
    ("Step value (deg)", "Step value (deg)", "Phase step value", "value", "100"),
    ("Enable harmonic A", "Enable harmonic A", "Harmonic A overlap", "toggle", "off"),
    ("Harmonic sequence", "Harmonic sequence", "Type of harmonic A sequence Zero", "value", "Sequence"),
    ("Harmonic order", "Harmonic order", "Order of harmonic", "value", "A 3"),
    ("Harmonic magnitude", "Harmonic magnitude", "Magnitude of harmonic", "value", "A 50"),
    ("Harmonic phase shift", "Harmonic phase shift", "Phase shift of harmonic", "value", "A 180"),
    ("Enable harmonic B", "Enable harmonic B", "Harmonic B overlap", "toggle", "off"),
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
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Block sample time = 1e-5")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Variation configuration：选择量，按文档取值分支
    _v = _get(values, "Variation configuration")
    if _v is None:
        parts.append("Type of magnitude variation = Constant")
    elif _same(_v, "Constant"):
        parts.append("Type of magnitude variation = Constant")
    elif _same(_v, "Ramp"):
        parts.append("Type of magnitude variation = Ramp")
    elif _same(_v, "Step"):
        parts.append("Type of magnitude variation = Step")
    elif _same(_v, "Modulation"):
        parts.append("Type of magnitude variation = Modulation")
    elif _same(_v, "Table"):
        parts.append("Type of magnitude variation = Table")
    else:
        parts.append("Type of magnitude variation = " + _one(_v))
    # Magnitude (value)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude (value)")
    if _v in (None, ''):
        parts.append("Magnitude of generated three-phase sine wave = 100")
    else:
        parts.append("Magnitude of generated three-phase sine wave = " + _one(_v))
    # Rate of change (value/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate of change (value/s)")
    if _v in (None, ''):
        parts.append("Magnitude rate of change = 100")
    else:
        parts.append("Magnitude rate of change = " + _one(_v))
    # Step value (value)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step value (value)")
    if _v in (None, ''):
        parts.append("Magnitude step value = 100")
    else:
        parts.append("Magnitude step value = " + _one(_v))
    # Modulation magnitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation magnitude")
    if _v in (None, ''):
        parts.append("Modulation magnitude = 50")
    else:
        parts.append("Modulation magnitude = " + _one(_v))
    # Modulation frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation frequency")
    if _v in (None, ''):
        parts.append("Modulation frequency = 10")
    else:
        parts.append("Modulation frequency = " + _one(_v))
    # Start time：要填值或数据，取实例值或占位符
    _v = _get(values, "Start time")
    if _v in (None, ''):
        parts.append("Start time of magnitude variation = 0.1")
    else:
        parts.append("Start time of magnitude variation = " + _one(_v))
    # Stop time：要填值或数据，取实例值或占位符
    _v = _get(values, "Stop time")
    if _v in (None, ''):
        parts.append("Stop time of magnitude variation = 0.6")
    else:
        parts.append("Stop time of magnitude variation = " + _one(_v))
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("Magnitude table values = [0 30 60 90]")
    else:
        parts.append("Magnitude table values = " + _one(_v))
    # Time values：要填值或数据，取实例值或占位符
    _v = _get(values, "Time values")
    if _v in (None, ''):
        parts.append("Magnitude time values = [0 0.3 0.6 0.9]")
    else:
        parts.append("Magnitude time values = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of generated three-phase sine wave = 100")
    else:
        parts.append("Frequency of generated three-phase sine wave = " + _one(_v))
    # Rate of change (Hz/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate of change (Hz/s)")
    if _v in (None, ''):
        parts.append("Frequency rate of change = 100")
    else:
        parts.append("Frequency rate of change = " + _one(_v))
    # Step value (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step value (Hz)")
    if _v in (None, ''):
        parts.append("Frequency step value = 100")
    else:
        parts.append("Frequency step value = " + _one(_v))
    # Phase shift (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase shift (deg)")
    if _v in (None, ''):
        parts.append("Phase shift of generated three-phase sine wave = 100")
    else:
        parts.append("Phase shift of generated three-phase sine wave = " + _one(_v))
    # Rate of change (deg/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate of change (deg/s)")
    if _v in (None, ''):
        parts.append("Phase rate of change = 100")
    else:
        parts.append("Phase rate of change = " + _one(_v))
    # Step value (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step value (deg)")
    if _v in (None, ''):
        parts.append("Phase step value = 100")
    else:
        parts.append("Phase step value = " + _one(_v))
    # Enable harmonic A：开关量，if/else 分支
    _v = _get(values, "Enable harmonic A")
    if _v is None:
        parts.append("Harmonic A overlap = off")
    elif _on(_v):
        parts.append("Harmonic A overlap = on")
    else:
        parts.append("Harmonic A overlap = off")
    # Harmonic sequence：要填值或数据，取实例值或占位符
    _v = _get(values, "Harmonic sequence")
    if _v in (None, ''):
        parts.append("Type of harmonic A sequence Zero = Sequence")
    else:
        parts.append("Type of harmonic A sequence Zero = " + _one(_v))
    # Harmonic order：要填值或数据，取实例值或占位符
    _v = _get(values, "Harmonic order")
    if _v in (None, ''):
        parts.append("Order of harmonic = A 3")
    else:
        parts.append("Order of harmonic = " + _one(_v))
    # Harmonic magnitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Harmonic magnitude")
    if _v in (None, ''):
        parts.append("Magnitude of harmonic = A 50")
    else:
        parts.append("Magnitude of harmonic = " + _one(_v))
    # Harmonic phase shift：要填值或数据，取实例值或占位符
    _v = _get(values, "Harmonic phase shift")
    if _v in (None, ''):
        parts.append("Phase shift of harmonic = A 180")
    else:
        parts.append("Phase shift of harmonic = " + _one(_v))
    # Enable harmonic B：开关量，if/else 分支
    _v = _get(values, "Enable harmonic B")
    if _v is None:
        parts.append("Harmonic B overlap = off")
    elif _on(_v):
        parts.append("Harmonic B overlap = on")
    else:
        parts.append("Harmonic B overlap = off")

