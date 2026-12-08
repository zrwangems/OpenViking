# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Idealized Baseband/Mixer.md
"""块描述：rf.Mixer（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "rf.Mixer"
TITLE = "Mixer"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Idealized Baseband/Mixer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model RF and IQ modulator and RF and IQ demodulator with impairments and noise"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Mixer block models four complex baseband mixers and with impairments and noise. The four mixer types that the block models are Modulator, Demodulator, IQ Modulator, and IQ Demodulator."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Time-dependent input signal real scalar | real column | complex scalar | complex column"),
    ("Port_1", "output", "Time-dependent output signal complex scalar | complex column"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mixer type", "Mixer type", "Type of mixer", "choice", "mod"),
    ("Sideband", "Sideband", "Sidebands of mixer", "choice", "upper"),
    ("RF (Hz)", "RF (Hz)", "RF carrier frequency", "choice", "1e9"),
    ("LO (Hz)", "LO (Hz)", "Local oscillator frequency", "choice", "1e8"),
    ("Gain (dB)", "Gain (dB)", "Conversion gain for mixer", "choice", "0"),
    ("Simulate using", "Simulate using", "Specify type of simulation to run", "choice", "Interpreted execution"),
    ("LO phase offset (deg)", "LO phase offset (deg)", "LO phase offset", "choice", "0"),
    ("I/Q gain imbalance (dB)", "I/Q gain imbalance (dB)", "IQ gain imbalance", "value", "0"),
    ("I/Q phase imbalance (deg)", "I/Q phase imbalance (deg)", "IQ phase imbalance", "choice", "0"),
    ("Non-Linearity", "Non-Linearity", "Third-order nonlinearity type", "choice", "OIP3"),
    ("IIP3 (dBm)", "IIP3 (dBm)", "Input third-order intercept point", "value", "Inf"),
    ("OIP3 (dBm)", "OIP3 (dBm)", "Output third-order intercept point", "value", "Inf"),
    ("IP1dB (dBm)", "IP1dB (dBm)", "Input 1 dB compression point", "value", "Inf"),
    ("OP1dB (dBm)", "OP1dB (dBm)", "Output 1 dB compression point", "value", "Inf"),
    ("IPsat (dBm)", "IPsat (dBm)", "Input saturation point", "value", "Inf"),
    ("OPsat (dBm)", "OPsat (dBm)", "Output saturation point", "value", "Inf"),
    ("Plot power characteristics", "Plot power characteristics", "Plot power characteristics button", "action", None),
    ("Include mixer noise", "Include mixer noise", "Add mixer noise to system", "toggle", "off"),
    ("Mixer noise type", "Mixer noise type", "Noise representation", "choice", "NF"),
    ("Noise temperature (K)", "Noise temperature (K)", "Noise temperature to model mixer noise", "value", "290"),
    ("Noise figure (dB)", "Noise figure (dB)", "Noise figure to model mixer noise 10 * log10( 2", "value", ")"),
    ("Noise factor", "Noise factor", "Noise factor to model mixer noise", "value", "2"),
    ("Seed source, mixer noise", "Seed source, mixer noise", "Source of initial seed", "choice", "auto"),
    ("Seed for mixer noise", "Seed for mixer noise", "Seed for random number generator", "value", "67987"),
    ("Include phase noise", "Include phase noise", "Add LO phase noise to LO signal", "toggle", "off"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Phase noise level relative to carrier", "value", "[-145 -150]"),
    ("Frequency offset (Hz)", "Frequency offset (Hz)", "Phase frequency offset", "value", "[2000 20000]"),
    ("Automatic frequency resolution", "Automatic frequency resolution", "Automatically determine number of frequency bins", "toggle", "on"),
    ("Number of signal samples", "Number of signal samples", "Number of samples in time-domain signal", "value", "0"),
    ("Seed source, phase noise", "Seed source, phase noise", "Source of initial seed", "choice", "auto"),
    ("Seed for phase noise", "Seed for phase noise", "Seed for random number generator", "value", "67987"),
    ("Plot phase characteristics", "Plot phase characteristics", "Plot phase characteristics button", "action", None),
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
    # Mixer type：选择量，按文档取值分支
    _v = _get(values, "Mixer type")
    if _v is None:
        parts.append("Type of mixer = mod")
    elif _same(_v, "mod"):
        parts.append("Type of mixer = mod")
    elif _same(_v, "demod"):
        parts.append("Type of mixer = demod")
    elif _same(_v, "iqmod"):
        parts.append("Type of mixer = iqmod")
    elif _same(_v, "iqdemod"):
        parts.append("Type of mixer = iqdemod")
    else:
        parts.append("Type of mixer = " + _one(_v))
    # Sideband：选择量，按文档取值分支
    _v = _get(values, "Sideband")
    if _v is None:
        parts.append("Sidebands of mixer = upper")
    elif _same(_v, "upper"):
        parts.append("Sidebands of mixer = upper")
    elif _same(_v, "lower"):
        parts.append("Sidebands of mixer = lower")
    else:
        parts.append("Sidebands of mixer = " + _one(_v))
    # RF (Hz)：选择量，按文档取值分支
    _v = _get(values, "RF (Hz)")
    if _v is None:
        parts.append("RF carrier frequency = 1e9")
    elif _same(_v, "1e9"):
        parts.append("RF carrier frequency = 1e9")
    elif _same(_v, "real number"):
        parts.append("RF carrier frequency = real number")
    else:
        parts.append("RF carrier frequency = " + _one(_v))
    # LO (Hz)：选择量，按文档取值分支
    _v = _get(values, "LO (Hz)")
    if _v is None:
        parts.append("Local oscillator frequency = 1e8")
    elif _same(_v, "1e8"):
        parts.append("Local oscillator frequency = 1e8")
    elif _same(_v, "real number"):
        parts.append("Local oscillator frequency = real number")
    else:
        parts.append("Local oscillator frequency = " + _one(_v))
    # Gain (dB)：选择量，按文档取值分支
    _v = _get(values, "Gain (dB)")
    if _v is None:
        parts.append("Conversion gain for mixer = 0")
    elif _same(_v, "0"):
        parts.append("Conversion gain for mixer = 0")
    elif _same(_v, "real number"):
        parts.append("Conversion gain for mixer = real number")
    else:
        parts.append("Conversion gain for mixer = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Specify type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Specify type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Specify type of simulation to run = Code generation")
    else:
        parts.append("Specify type of simulation to run = " + _one(_v))
    # LO phase offset (deg)：选择量，按文档取值分支
    _v = _get(values, "LO phase offset (deg)")
    if _v is None:
        parts.append("LO phase offset = 0")
    elif _same(_v, "0"):
        parts.append("LO phase offset = 0")
    elif _same(_v, "real number"):
        parts.append("LO phase offset = real number")
    else:
        parts.append("LO phase offset = " + _one(_v))
    # I/Q gain imbalance (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "I/Q gain imbalance (dB)")
    if _v in (None, ''):
        parts.append("IQ gain imbalance = 0")
    else:
        parts.append("IQ gain imbalance = " + _one(_v))
    # I/Q phase imbalance (deg)：选择量，按文档取值分支
    _v = _get(values, "I/Q phase imbalance (deg)")
    if _v is None:
        parts.append("IQ phase imbalance = 0")
    elif _same(_v, "0"):
        parts.append("IQ phase imbalance = 0")
    elif _same(_v, "real numbers"):
        parts.append("IQ phase imbalance = real numbers")
    else:
        parts.append("IQ phase imbalance = " + _one(_v))
    # Non-Linearity：选择量，按文档取值分支
    _v = _get(values, "Non-Linearity")
    if _v is None:
        parts.append("Third-order nonlinearity type = OIP3")
    elif _same(_v, "OIP3"):
        parts.append("Third-order nonlinearity type = OIP3")
    elif _same(_v, "IIP3"):
        parts.append("Third-order nonlinearity type = IIP3")
    elif _same(_v, "IP1dB"):
        parts.append("Third-order nonlinearity type = IP1dB")
    elif _same(_v, "OP1dB"):
        parts.append("Third-order nonlinearity type = OP1dB")
    elif _same(_v, "IPsat"):
        parts.append("Third-order nonlinearity type = IPsat")
    elif _same(_v, "OPsat"):
        parts.append("Third-order nonlinearity type = OPsat")
    else:
        parts.append("Third-order nonlinearity type = " + _one(_v))
    # IIP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IIP3 (dBm)")
    if _v in (None, ''):
        parts.append("Input third-order intercept point = Inf")
    else:
        parts.append("Input third-order intercept point = " + _one(_v))
    # OIP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OIP3 (dBm)")
    if _v in (None, ''):
        parts.append("Output third-order intercept point = Inf")
    else:
        parts.append("Output third-order intercept point = " + _one(_v))
    # IP1dB (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IP1dB (dBm)")
    if _v in (None, ''):
        parts.append("Input 1 dB compression point = Inf")
    else:
        parts.append("Input 1 dB compression point = " + _one(_v))
    # OP1dB (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OP1dB (dBm)")
    if _v in (None, ''):
        parts.append("Output 1 dB compression point = Inf")
    else:
        parts.append("Output 1 dB compression point = " + _one(_v))
    # IPsat (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IPsat (dBm)")
    if _v in (None, ''):
        parts.append("Input saturation point = Inf")
    else:
        parts.append("Input saturation point = " + _one(_v))
    # OPsat (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OPsat (dBm)")
    if _v in (None, ''):
        parts.append("Output saturation point = Inf")
    else:
        parts.append("Output saturation point = " + _one(_v))
    # Plot power characteristics：按钮型，只有帮助说明
    parts.append("Plot power characteristics")
    # Include mixer noise：开关量，if/else 分支
    _v = _get(values, "Include mixer noise")
    if _v is None:
        parts.append("Add mixer noise to system = off")
    elif _on(_v):
        parts.append("Add mixer noise to system = on")
    else:
        parts.append("Add mixer noise to system = off")
    # Mixer noise type：选择量，按文档取值分支
    _v = _get(values, "Mixer noise type")
    if _v is None:
        parts.append("Noise representation = NF")
    elif _same(_v, "NF"):
        parts.append("Noise representation = NF")
    elif _same(_v, "noise-temperature"):
        parts.append("Noise representation = noise-temperature")
    elif _same(_v, "noise-factor"):
        parts.append("Noise representation = noise-factor")
    else:
        parts.append("Noise representation = " + _one(_v))
    # Noise temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise temperature (K)")
    if _v in (None, ''):
        parts.append("Noise temperature to model mixer noise = 290")
    else:
        parts.append("Noise temperature to model mixer noise = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("Noise figure to model mixer noise 10 * log10( 2 = )")
    else:
        parts.append("Noise figure to model mixer noise 10 * log10( 2 = " + _one(_v))
    # Noise factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise factor")
    if _v in (None, ''):
        parts.append("Noise factor to model mixer noise = 2")
    else:
        parts.append("Noise factor to model mixer noise = " + _one(_v))
    # Seed source, mixer noise：选择量，按文档取值分支
    _v = _get(values, "Seed source, mixer noise")
    if _v is None:
        parts.append("Source of initial seed = auto")
    elif _same(_v, "auto"):
        parts.append("Source of initial seed = auto")
    elif _same(_v, "user"):
        parts.append("Source of initial seed = user")
    else:
        parts.append("Source of initial seed = " + _one(_v))
    # Seed for mixer noise：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed for mixer noise")
    if _v in (None, ''):
        parts.append("Seed for random number generator = 67987")
    else:
        parts.append("Seed for random number generator = " + _one(_v))
    # Include phase noise：开关量，if/else 分支
    _v = _get(values, "Include phase noise")
    if _v is None:
        parts.append("Add LO phase noise to LO signal = off")
    elif _on(_v):
        parts.append("Add LO phase noise to LO signal = on")
    else:
        parts.append("Add LO phase noise to LO signal = off")
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise level relative to carrier = [-145 -150]")
    else:
        parts.append("Phase noise level relative to carrier = " + _one(_v))
    # Frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Phase frequency offset = [2000 20000]")
    else:
        parts.append("Phase frequency offset = " + _one(_v))
    # Automatic frequency resolution：开关量，if/else 分支
    _v = _get(values, "Automatic frequency resolution")
    if _v is None:
        parts.append("Automatically determine number of frequency bins = on")
    elif _on(_v):
        parts.append("Automatically determine number of frequency bins = on")
    else:
        parts.append("Automatically determine number of frequency bins = off")
    # Number of signal samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of signal samples")
    if _v in (None, ''):
        parts.append("Number of samples in time-domain signal = 0")
    else:
        parts.append("Number of samples in time-domain signal = " + _one(_v))
    # Seed source, phase noise：选择量，按文档取值分支
    _v = _get(values, "Seed source, phase noise")
    if _v is None:
        parts.append("Source of initial seed = auto")
    elif _same(_v, "auto"):
        parts.append("Source of initial seed = auto")
    elif _same(_v, "user"):
        parts.append("Source of initial seed = user")
    else:
        parts.append("Source of initial seed = " + _one(_v))
    # Seed for phase noise：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed for phase noise")
    if _v in (None, ''):
        parts.append("Seed for random number generator = 67987")
    else:
        parts.append("Seed for random number generator = " + _one(_v))
    # Plot phase characteristics：按钮型，只有帮助说明
    parts.append("Plot phase characteristics")

