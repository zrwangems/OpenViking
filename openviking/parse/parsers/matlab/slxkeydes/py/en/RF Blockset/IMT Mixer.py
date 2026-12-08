# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Elements/IMT_Mixer.md
"""块描述：IMT Mixer（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IMT Mixer"
TITLE = "IMT Mixer"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/IMT_Mixer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model mixer using intermodulation table (IMT)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the IMT Mixer to perform frequency translation defined in an intermodulation table (see [[1]](imtmixer.html#mw_b0ab514f-9b2c-4938-a51d-37be286f8835), [[2]](imtmixer.html#mw_e560670f-5f7b-4912-b2ee-d05eef4bbb80), [[3]](imtmixer.html#mw_e…"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Carrier frequency (Hz)", "Carrier frequency (Hz)", "Carrier frequency", "value", "1e9"),
    ("Local oscillator frequency (Hz)", "Local oscillator frequency (Hz)", "Local oscillator", "value", "(LO) frequency 0.9e9"),
    ("Reference input power (dBm)", "Reference input power (dBm)", "Reference input power", "value", "-10"),
    ("Nominal output power (dbm)", "Nominal output power (dbm)", "Nominal", "value", "LO power -20"),
    ("Use data file", "Use data file", "Specify data file to use", "toggle", "off"),
    ("Data file", "Data file", "Data file samplespur1.s2d", "value", None),
    ("Input impedance (Ohm)", "Input impedance (Ohm)", "Input impedance of mixer", "value", "50"),
    ("Output impedance (Ohm)", "Output impedance (Ohm)", "Output impedance of mixer", "value", "50"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "Ground RF negative circuit terminals", "toggle", "on"),
    ("IMT table", "IMT table", "IMT spur visualization", "value", "[99 99 99; 99 0 99; 99 99 99]"),
    ("Output signal power (dBm)", "Output signal power (dBm)", "Signal power of desired output tone", "value", "0"),
    ("Mixer type", "Mixer type", "Mixer type", "choice", "Upconverter"),
    ("Plot", "Plot", "Visualize IMT table values using specified signal power and mixer type button", "action", None),
    ("Simulate noise", "Simulate noise", "Simulate device or phase noise", "toggle", "on"),
    ("Noise type", "Noise type", "Noise type", "choice", "Noise figure"),
    ("Noise distribution", "Noise distribution", "Noise distribution", "choice", "White"),
    ("Noise figure (dB)", "Noise figure (dB)", "Noise figure", "value", "0"),
    ("Frequencies (Hz)", "Frequencies (Hz)", "Frequency data", "value", "0"),
    ("Minimum noise figure (dB)", "Minimum noise figure (dB)", "Minimum noise figure", "value", "0"),
    ("Optimal reflection coefficient", "Optimal reflection coefficient", "Optimal reflection coefficient", "value", "0"),
    ("Equivalent normalized noise resistance", "Equivalent normalized noise resistance", "Equivalent normalized noise resistance", "value", "0"),
    ("Add LO phase noise", "Add LO phase noise", "Add phase noise", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "Phase noise frequency offset", "value", "1"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Phase noise level", "value", "-Inf"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "Impulse response duration 1e-10", "value", "s"),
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
    # Carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("Carrier frequency = 1e9")
    else:
        parts.append("Carrier frequency = " + _one(_v))
    # Local oscillator frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Local oscillator frequency (Hz)")
    if _v in (None, ''):
        parts.append("Local oscillator = (LO) frequency 0.9e9")
    else:
        parts.append("Local oscillator = " + _one(_v))
    # Reference input power (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference input power (dBm)")
    if _v in (None, ''):
        parts.append("Reference input power = -10")
    else:
        parts.append("Reference input power = " + _one(_v))
    # Nominal output power (dbm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal output power (dbm)")
    if _v in (None, ''):
        parts.append("Nominal = LO power -20")
    else:
        parts.append("Nominal = " + _one(_v))
    # Use data file：开关量，if/else 分支
    _v = _get(values, "Use data file")
    if _v is None:
        parts.append("Specify data file to use = off")
    elif _on(_v):
        parts.append("Specify data file to use = on")
    else:
        parts.append("Specify data file to use = off")
    # Data file：要填值或数据，取实例值或占位符
    _v = _get(values, "Data file")
    if _v not in (None, ''):
        parts.append("Data file samplespur1.s2d = " + _one(_v))
    # Input impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Input impedance of mixer = 50")
    else:
        parts.append("Input impedance of mixer = " + _one(_v))
    # Output impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Output impedance of mixer = 50")
    else:
        parts.append("Output impedance of mixer = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("Ground RF negative circuit terminals = on")
    elif _on(_v):
        parts.append("Ground RF negative circuit terminals = on")
    else:
        parts.append("Ground RF negative circuit terminals = off")
    # IMT table：要填值或数据，取实例值或占位符
    _v = _get(values, "IMT table")
    if _v in (None, ''):
        parts.append("IMT spur visualization = [99 99 99; 99 0 99; 99 99 99]")
    else:
        parts.append("IMT spur visualization = " + _one(_v))
    # Output signal power (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output signal power (dBm)")
    if _v in (None, ''):
        parts.append("Signal power of desired output tone = 0")
    else:
        parts.append("Signal power of desired output tone = " + _one(_v))
    # Mixer type：选择量，按文档取值分支
    _v = _get(values, "Mixer type")
    if _v is None:
        parts.append("Mixer type = Upconverter")
    elif _same(_v, "Upconverter"):
        parts.append("Mixer type = Upconverter")
    elif _same(_v, "Downconverter"):
        parts.append("Mixer type = Downconverter")
    else:
        parts.append("Mixer type = " + _one(_v))
    # Plot：按钮型，只有帮助说明
    parts.append("Visualize IMT table values using specified signal power and mixer type")
    # Simulate noise：开关量，if/else 分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("Simulate device or phase noise = on")
    elif _on(_v):
        parts.append("Simulate device or phase noise = on")
    else:
        parts.append("Simulate device or phase noise = off")
    # Noise type：选择量，按文档取值分支
    _v = _get(values, "Noise type")
    if _v is None:
        parts.append("Noise type = Noise figure")
    elif _same(_v, "Noise figure"):
        parts.append("Noise type = Noise figure")
    elif _same(_v, "Spot noise data"):
        parts.append("Noise type = Spot noise data")
    else:
        parts.append("Noise type = " + _one(_v))
    # Noise distribution：选择量，按文档取值分支
    _v = _get(values, "Noise distribution")
    if _v is None:
        parts.append("Noise distribution = White")
    elif _same(_v, "White"):
        parts.append("Noise distribution = White")
    elif _same(_v, "Piece-wise linear"):
        parts.append("Noise distribution = Piece-wise linear")
    elif _same(_v, "Colored"):
        parts.append("Noise distribution = Colored")
    else:
        parts.append("Noise distribution = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("Noise figure = 0")
    else:
        parts.append("Noise figure = " + _one(_v))
    # Frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies (Hz)")
    if _v in (None, ''):
        parts.append("Frequency data = 0")
    else:
        parts.append("Frequency data = " + _one(_v))
    # Minimum noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum noise figure (dB)")
    if _v in (None, ''):
        parts.append("Minimum noise figure = 0")
    else:
        parts.append("Minimum noise figure = " + _one(_v))
    # Optimal reflection coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal reflection coefficient")
    if _v in (None, ''):
        parts.append("Optimal reflection coefficient = 0")
    else:
        parts.append("Optimal reflection coefficient = " + _one(_v))
    # Equivalent normalized noise resistance：要填值或数据，取实例值或占位符
    _v = _get(values, "Equivalent normalized noise resistance")
    if _v in (None, ''):
        parts.append("Equivalent normalized noise resistance = 0")
    else:
        parts.append("Equivalent normalized noise resistance = " + _one(_v))
    # Add LO phase noise：开关量，if/else 分支
    _v = _get(values, "Add LO phase noise")
    if _v is None:
        parts.append("Add phase noise = off")
    elif _on(_v):
        parts.append("Add phase noise = on")
    else:
        parts.append("Add phase noise = off")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Phase noise frequency offset = 1")
    else:
        parts.append("Phase noise frequency offset = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise level = -Inf")
    else:
        parts.append("Phase noise level = " + _one(_v))
    # Automatically estimate impulse response duration：开关量，if/else 分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("Automatically estimate impulse response duration = on")
    elif _on(_v):
        parts.append("Automatically estimate impulse response duration = on")
    else:
        parts.append("Automatically estimate impulse response duration = off")
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("Impulse response duration 1e-10 = s")
    else:
        parts.append("Impulse response duration 1e-10 = " + _one(_v))

