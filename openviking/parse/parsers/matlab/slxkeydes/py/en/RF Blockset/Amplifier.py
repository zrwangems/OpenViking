# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Elements/Amplifier.md
"""块描述：Amplifier（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Amplifier"
TITLE = "Amplifier"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/Amplifier.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model amplifier in RF systems"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Amplifier block to model a linear or nonlinear amplifier, with or without noise. Defining the amplifier gain using a data source also defines input data visualization and modeling."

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
    ("Source of amplifier gain", "Source of amplifier gain", "Amplifier gain source", "choice", "Available power gain"),
    ("Available power gain", "Available power gain", "Available power gain 0", "value", "dB"),
    ("Open circuit voltage gain", "Open circuit voltage gain", "Open circuit voltage gain 0", "value", "dB"),
    ("Data source", "Data source", "Data source Data", "choice", "File"),
    ("Polynomial coefficients", "Polynomial coefficients", "Polynomial coefficients", "value", "[0 1]"),
    ("AM/AM-AM/PM table", "AM/AM-AM/PM table", "Lookup table", "value", "[ -25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12 ]"),
    ("Network-parameter object", "Network-parameter object", "Network parameter objects as data source", "toggle", "off"),
    ("Network parameter type", "Network parameter type", "Network parameter type", "choice", "S-parameters"),
    ("Input impedance (Ohm)", "Input impedance (Ohm)", "Input impedance", "value", "50"),
    ("Output impedance (Ohm)", "Output impedance (Ohm)", "Output impedance", "value", "50"),
    ("Data file", "Data file", "Name of network parameter data file", "value", "unitygain.s2p"),
    ("Frequency (dB)", "Frequency (dB)", "Frequency of network parameters 1e9", "value", "Hz"),
    ("Reference Impedance(Ohm)", "Reference Impedance(Ohm)", "Reference impedance of network parameters", "value", "50"),
    ("Use rational object", "Use rational object", "Rational object as data source", "toggle", "off"),
    ("Residues", "Residues", "Residues in order of rational model", "value", "0"),
    ("Poles", "Poles", "Residues in order of rational model", "value", "0"),
    ("Direct feedthrough", "Direct feedthrough", "Direct feedthrough （0 0:1", "value", "0）"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "Ground RF circuit terminals", "toggle", "on"),
    ("Nonlinear polynomial type", "Nonlinear polynomial type", "Type of nonlinearity", "choice", "Even and odd order"),
    ("Intercept points convention", "Intercept points convention", "Intercept points convention", "choice", "Output"),
    ("IP2", "IP2", "Second-order intercept point inf", "value", "dBm"),
    ("IP3", "IP3", "Third-order intercept point inf", "value", "dBm"),
    ("1-dB gain compression power", "1-dB gain compression power", "1-dB gain compression power inf", "value", "dBm"),
    ("Output saturation power", "Output saturation power", "Output saturation power inf", "value", "dBm"),
    ("Gain compression at saturation", "Gain compression at saturation", "Gain compression at saturation inf", "value", "dBm"),
    ("Use operation frequency at maximum S21 magnitude", "Use operation frequency at maximum S21 magnitude", "Specify operation frequency", "toggle", "off"),
    ("Operation frequency", "Operation frequency", "Operation frequency 1", "value", "GHz"),
    ("Use constant S21 and nonlinearity", "Use constant S21 and nonlinearity", "Operation frequency", "toggle", "off"),
    ("Plot Power Characteristics", "Plot Power Characteristics", "Amplifier nonlinear power curve visualization button", "action", None),
    ("Simulate noise", "Simulate noise", "Simulate thermal noise", "toggle", "on"),
    ("Noise type", "Noise type", "Noise type", "choice", "Noise figure"),
    ("Noise distribution", "Noise distribution", "Noise distribution", "choice", "White"),
    ("Noise figure (dB)", "Noise figure (dB)", "Noise figure", "value", "0"),
    ("Frequencies", "Frequencies", "Frequency data 0", "value", "Hz"),
    ("Minimum noise figure (dB)", "Minimum noise figure (dB)", "Minimum noise figure", "value", "0"),
    ("Optimal reflection coefficient", "Optimal reflection coefficient", "Optimal reflection coefficient", "value", "0"),
    ("Equivalent normalized noise resistance", "Equivalent normalized noise resistance", "Equivalent normalized noise resistance", "value", "0"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "toggle", "on"),
    ("Impulse response duration", "Impulse response duration", "Impulse response duration 1e-10", "value", "s"),
    ("Modeling options", "Modeling options", "Model S-parameters", "choice", "Time domain"),
    ("Fitting options", "Fitting options", "Rationalfit fitting options", "choice", "Fit individually"),
    ("Relative error desired (dB)", "Relative error desired (dB)", "Relative error acceptable for the rational fit", "value", "-40"),
    ("Use only S-parameter magnitude with appropriate delay", "Use only S-parameter magnitude with appropriate delay", "Use only S-parameter magnitude with appropriate delay", "toggle", "off"),
    ("Source of frequency data", "Source of frequency data", "Frequency data source", "choice", "Extracted from data source"),
    ("Frequency data", "Frequency data", "Frequency data range", "value", "[1e9:1e6:3e9]"),
    ("Plot type", "Plot type", "Type of data plot", "choice", "X-Y plane"),
    ("Parameter 1", "Parameter 1", "Type of S-Parameters to plot", "choice", "S11"),
    ("Parameter 2", "Parameter 2", "Type of S-Parameters to plot", "choice", "None"),
    ("Format1", "Format1", "Plot format Magnitude", "choice", "(decibels)"),
    ("Format2", "Format2", "Plot format Magnitude", "choice", "(decibels)"),
    ("Y-axis scale", "Y-axis scale", "Y-axis scale", "choice", "Linear"),
    ("X-axis scale", "X-axis scale", "X-axis scale", "choice", "Linear"),
    ("Plot", "Plot", "Plot specified data button", "action", None),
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
    # Source of amplifier gain：选择量，按文档取值分支
    _v = _get(values, "Source of amplifier gain")
    if _v is None:
        parts.append("Amplifier gain source = Available power gain")
    elif _same(_v, "Available power gain"):
        parts.append("Amplifier gain source = Available power gain")
    elif _same(_v, "Open circuit voltage gain"):
        parts.append("Amplifier gain source = Open circuit voltage gain")
    elif _same(_v, "Data source"):
        parts.append("Amplifier gain source = Data source")
    elif _same(_v, "Polynomial coefficients"):
        parts.append("Amplifier gain source = Polynomial coefficients")
    elif _same(_v, "AM/AM-AM/PM table"):
        parts.append("Amplifier gain source = AM/AM-AM/PM table")
    else:
        parts.append("Amplifier gain source = " + _one(_v))
    # Available power gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Available power gain")
    if _v in (None, ''):
        parts.append("Available power gain 0 = dB")
    else:
        parts.append("Available power gain 0 = " + _one(_v))
    # Open circuit voltage gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage gain")
    if _v in (None, ''):
        parts.append("Open circuit voltage gain 0 = dB")
    else:
        parts.append("Open circuit voltage gain 0 = " + _one(_v))
    # Data source：选择量，按文档取值分支
    _v = _get(values, "Data source")
    if _v is None:
        parts.append("Data source Data = File")
    elif _same(_v, "File"):
        parts.append("Data source Data = File")
    elif _same(_v, "Network-parameters"):
        parts.append("Data source Data = Network-parameters")
    elif _same(_v, "Rational Model"):
        parts.append("Data source Data = Rational Model")
    else:
        parts.append("Data source Data = " + _one(_v))
    # Polynomial coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Polynomial coefficients")
    if _v in (None, ''):
        parts.append("Polynomial coefficients = [0 1]")
    else:
        parts.append("Polynomial coefficients = " + _one(_v))
    # AM/AM-AM/PM table：要填值或数据，取实例值或占位符
    _v = _get(values, "AM/AM-AM/PM table")
    if _v in (None, ''):
        parts.append("Lookup table = [ -25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12 ]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Network-parameter object：开关量，if/else 分支
    _v = _get(values, "Network-parameter object")
    if _v is None:
        parts.append("Network parameter objects as data source = off")
    elif _on(_v):
        parts.append("Network parameter objects as data source = on")
    else:
        parts.append("Network parameter objects as data source = off")
    # Network parameter type：选择量，按文档取值分支
    _v = _get(values, "Network parameter type")
    if _v is None:
        parts.append("Network parameter type = S-parameters")
    elif _same(_v, "S-parameters"):
        parts.append("Network parameter type = S-parameters")
    elif _same(_v, "Y-parameters"):
        parts.append("Network parameter type = Y-parameters")
    elif _same(_v, "Z-parameters"):
        parts.append("Network parameter type = Z-parameters")
    else:
        parts.append("Network parameter type = " + _one(_v))
    # Input impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Input impedance = 50")
    else:
        parts.append("Input impedance = " + _one(_v))
    # Output impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Output impedance = 50")
    else:
        parts.append("Output impedance = " + _one(_v))
    # Data file：要填值或数据，取实例值或占位符
    _v = _get(values, "Data file")
    if _v in (None, ''):
        parts.append("Name of network parameter data file = unitygain.s2p")
    else:
        parts.append("Name of network parameter data file = " + _one(_v))
    # Frequency (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (dB)")
    if _v in (None, ''):
        parts.append("Frequency of network parameters 1e9 = Hz")
    else:
        parts.append("Frequency of network parameters 1e9 = " + _one(_v))
    # Reference Impedance(Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference Impedance(Ohm)")
    if _v in (None, ''):
        parts.append("Reference impedance of network parameters = 50")
    else:
        parts.append("Reference impedance of network parameters = " + _one(_v))
    # Use rational object：开关量，if/else 分支
    _v = _get(values, "Use rational object")
    if _v is None:
        parts.append("Rational object as data source = off")
    elif _on(_v):
        parts.append("Rational object as data source = on")
    else:
        parts.append("Rational object as data source = off")
    # Residues：要填值或数据，取实例值或占位符
    _v = _get(values, "Residues")
    if _v in (None, ''):
        parts.append("Residues in order of rational model = 0")
    else:
        parts.append("Residues in order of rational model = " + _one(_v))
    # Poles：要填值或数据，取实例值或占位符
    _v = _get(values, "Poles")
    if _v in (None, ''):
        parts.append("Residues in order of rational model = 0")
    else:
        parts.append("Residues in order of rational model = " + _one(_v))
    # Direct feedthrough：要填值或数据，取实例值或占位符
    _v = _get(values, "Direct feedthrough")
    if _v in (None, ''):
        parts.append("Direct feedthrough （0 0:1 = 0）")
    else:
        parts.append("Direct feedthrough （0 0:1 = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("Ground RF circuit terminals = on")
    elif _on(_v):
        parts.append("Ground RF circuit terminals = on")
    else:
        parts.append("Ground RF circuit terminals = off")
    # Nonlinear polynomial type：选择量，按文档取值分支
    _v = _get(values, "Nonlinear polynomial type")
    if _v is None:
        parts.append("Type of nonlinearity = Even and odd order")
    elif _same(_v, "Even and odd order"):
        parts.append("Type of nonlinearity = Even and odd order")
    elif _same(_v, "Odd order"):
        parts.append("Type of nonlinearity = Odd order")
    else:
        parts.append("Type of nonlinearity = " + _one(_v))
    # Intercept points convention：选择量，按文档取值分支
    _v = _get(values, "Intercept points convention")
    if _v is None:
        parts.append("Intercept points convention = Output")
    elif _same(_v, "Output"):
        parts.append("Intercept points convention = Output")
    elif _same(_v, "Input"):
        parts.append("Intercept points convention = Input")
    else:
        parts.append("Intercept points convention = " + _one(_v))
    # IP2：要填值或数据，取实例值或占位符
    _v = _get(values, "IP2")
    if _v in (None, ''):
        parts.append("Second-order intercept point inf = dBm")
    else:
        parts.append("Second-order intercept point inf = " + _one(_v))
    # IP3：要填值或数据，取实例值或占位符
    _v = _get(values, "IP3")
    if _v in (None, ''):
        parts.append("Third-order intercept point inf = dBm")
    else:
        parts.append("Third-order intercept point inf = " + _one(_v))
    # 1-dB gain compression power：要填值或数据，取实例值或占位符
    _v = _get(values, "1-dB gain compression power")
    if _v in (None, ''):
        parts.append("1-dB gain compression power inf = dBm")
    else:
        parts.append("1-dB gain compression power inf = " + _one(_v))
    # Output saturation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation power")
    if _v in (None, ''):
        parts.append("Output saturation power inf = dBm")
    else:
        parts.append("Output saturation power inf = " + _one(_v))
    # Gain compression at saturation：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain compression at saturation")
    if _v in (None, ''):
        parts.append("Gain compression at saturation inf = dBm")
    else:
        parts.append("Gain compression at saturation inf = " + _one(_v))
    # Use operation frequency at maximum S21 magnitude：开关量，if/else 分支
    _v = _get(values, "Use operation frequency at maximum S21 magnitude")
    if _v is None:
        parts.append("Specify operation frequency = off")
    elif _on(_v):
        parts.append("Specify operation frequency = on")
    else:
        parts.append("Specify operation frequency = off")
    # Operation frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Operation frequency")
    if _v in (None, ''):
        parts.append("Operation frequency 1 = GHz")
    else:
        parts.append("Operation frequency 1 = " + _one(_v))
    # Use constant S21 and nonlinearity：开关量，if/else 分支
    _v = _get(values, "Use constant S21 and nonlinearity")
    if _v is None:
        parts.append("Operation frequency = off")
    elif _on(_v):
        parts.append("Operation frequency = on")
    else:
        parts.append("Operation frequency = off")
    # Plot Power Characteristics：按钮型，只有帮助说明
    parts.append("Amplifier nonlinear power curve visualization")
    # Simulate noise：开关量，if/else 分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("Simulate thermal noise = on")
    elif _on(_v):
        parts.append("Simulate thermal noise = on")
    else:
        parts.append("Simulate thermal noise = off")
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
    # Frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies")
    if _v in (None, ''):
        parts.append("Frequency data 0 = Hz")
    else:
        parts.append("Frequency data 0 = " + _one(_v))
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
    # Modeling options：选择量，按文档取值分支
    _v = _get(values, "Modeling options")
    if _v is None:
        parts.append("Model S-parameters = Time domain")
    elif _same(_v, "Time domain"):
        parts.append("Model S-parameters = Time domain")
    elif _same(_v, "Frequency domain"):
        parts.append("Model S-parameters = Frequency domain")
    else:
        parts.append("Model S-parameters = " + _one(_v))
    # Fitting options：选择量，按文档取值分支
    _v = _get(values, "Fitting options")
    if _v is None:
        parts.append("Rationalfit fitting options = Fit individually")
    elif _same(_v, "Fit individually"):
        parts.append("Rationalfit fitting options = Fit individually")
    elif _same(_v, "Share poles by column"):
        parts.append("Rationalfit fitting options = Share poles by column")
    elif _same(_v, "Share all poles"):
        parts.append("Rationalfit fitting options = Share all poles")
    else:
        parts.append("Rationalfit fitting options = " + _one(_v))
    # Relative error desired (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative error desired (dB)")
    if _v in (None, ''):
        parts.append("Relative error acceptable for the rational fit = -40")
    else:
        parts.append("Relative error acceptable for the rational fit = " + _one(_v))
    # Use only S-parameter magnitude with appropriate delay：开关量，if/else 分支
    _v = _get(values, "Use only S-parameter magnitude with appropriate delay")
    if _v is None:
        parts.append("Use only S-parameter magnitude with appropriate delay = off")
    elif _on(_v):
        parts.append("Use only S-parameter magnitude with appropriate delay = on")
    else:
        parts.append("Use only S-parameter magnitude with appropriate delay = off")
    # Source of frequency data：选择量，按文档取值分支
    _v = _get(values, "Source of frequency data")
    if _v is None:
        parts.append("Frequency data source = Extracted from data source")
    elif _same(_v, "Extracted from data source"):
        parts.append("Frequency data source = Extracted from data source")
    elif _same(_v, "User-defined"):
        parts.append("Frequency data source = User-defined")
    else:
        parts.append("Frequency data source = " + _one(_v))
    # Frequency data：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency data")
    if _v in (None, ''):
        parts.append("Frequency data range = [1e9:1e6:3e9]")
    else:
        parts.append("Frequency data range = " + _one(_v))
    # Plot type：选择量，按文档取值分支
    _v = _get(values, "Plot type")
    if _v is None:
        parts.append("Type of data plot = X-Y plane")
    elif _same(_v, "X-Y plane"):
        parts.append("Type of data plot = X-Y plane")
    elif _same(_v, "Polar plane"):
        parts.append("Type of data plot = Polar plane")
    elif _same(_v, "Z Smith chart"):
        parts.append("Type of data plot = Z Smith chart")
    elif _same(_v, "Y Smith chart"):
        parts.append("Type of data plot = Y Smith chart")
    elif _same(_v, "ZY Smith chart"):
        parts.append("Type of data plot = ZY Smith chart")
    else:
        parts.append("Type of data plot = " + _one(_v))
    # Parameter 1：选择量，按文档取值分支
    _v = _get(values, "Parameter 1")
    if _v is None:
        parts.append("Type of S-Parameters to plot = S11")
    elif _same(_v, "S11"):
        parts.append("Type of S-Parameters to plot = S11")
    elif _same(_v, "S12"):
        parts.append("Type of S-Parameters to plot = S12")
    elif _same(_v, "S21"):
        parts.append("Type of S-Parameters to plot = S21")
    elif _same(_v, "S22"):
        parts.append("Type of S-Parameters to plot = S22")
    elif _same(_v, "NF"):
        parts.append("Type of S-Parameters to plot = NF")
    else:
        parts.append("Type of S-Parameters to plot = " + _one(_v))
    # Parameter 2：选择量，按文档取值分支
    _v = _get(values, "Parameter 2")
    if _v is None:
        parts.append("Type of S-Parameters to plot = None")
    elif _same(_v, "None"):
        parts.append("Type of S-Parameters to plot = None")
    elif _same(_v, "S11"):
        parts.append("Type of S-Parameters to plot = S11")
    elif _same(_v, "S12"):
        parts.append("Type of S-Parameters to plot = S12")
    elif _same(_v, "S21"):
        parts.append("Type of S-Parameters to plot = S21")
    elif _same(_v, "S22"):
        parts.append("Type of S-Parameters to plot = S22")
    elif _same(_v, "NF"):
        parts.append("Type of S-Parameters to plot = NF")
    else:
        parts.append("Type of S-Parameters to plot = " + _one(_v))
    # Format1：选择量，按文档取值分支
    _v = _get(values, "Format1")
    if _v is None:
        parts.append("Plot format Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("Plot format Magnitude = (decibels)")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("Plot format Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle(degrees)"):
        parts.append("Plot format Magnitude = Angle(degrees)")
    elif _same(_v, "Real"):
        parts.append("Plot format Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("Plot format Magnitude = Imaginary")
    else:
        parts.append("Plot format Magnitude = " + _one(_v))
    # Format2：选择量，按文档取值分支
    _v = _get(values, "Format2")
    if _v is None:
        parts.append("Plot format Magnitude = (decibels)")
    elif _same(_v, "(decibels)"):
        parts.append("Plot format Magnitude = (decibels)")
    elif _same(_v, "Magnitude (linear)"):
        parts.append("Plot format Magnitude = Magnitude (linear)")
    elif _same(_v, "Angle(degrees)"):
        parts.append("Plot format Magnitude = Angle(degrees)")
    elif _same(_v, "Real"):
        parts.append("Plot format Magnitude = Real")
    elif _same(_v, "Imaginary"):
        parts.append("Plot format Magnitude = Imaginary")
    else:
        parts.append("Plot format Magnitude = " + _one(_v))
    # Y-axis scale：选择量，按文档取值分支
    _v = _get(values, "Y-axis scale")
    if _v is None:
        parts.append("Y-axis scale = Linear")
    elif _same(_v, "Linear"):
        parts.append("Y-axis scale = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("Y-axis scale = Logarithmic")
    else:
        parts.append("Y-axis scale = " + _one(_v))
    # X-axis scale：选择量，按文档取值分支
    _v = _get(values, "X-axis scale")
    if _v is None:
        parts.append("X-axis scale = Linear")
    elif _same(_v, "Linear"):
        parts.append("X-axis scale = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("X-axis scale = Logarithmic")
    else:
        parts.append("X-axis scale = " + _one(_v))
    # Plot：按钮型，只有帮助说明
    parts.append("Plot specified data")

