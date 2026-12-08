# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SerDes Toolbox/Utilities/Stimulus.md
"""块描述：Stimulus（SerDes Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Stimulus"
TITLE = "Stimulus"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SerDes Toolbox/Utilities/Stimulus.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Set waveform generation method and number of symbols to simulate in SerDes model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Stimulus defines how to create the waveform and the number of symbols to simulate in a SerDes Toolbox™ model. You can directly specify a PAMn symbol pattern or define a binary to PAMn mapping scheme."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WaveOut", "output", "Output signal with specific PRBS pattern vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of symbols", "Number of symbols", "Length of stimulus pattern used for simulation", "value", "20000"),
    ("Use recommended simulation stop time", "Use recommended simulation stop time", "Set recommended simulation stop time as simulation stop time", "toggle", "on"),
    ("Waveform creation method", "Waveform creation method", "Define how stimulus waveform is created Random", "value", "Symbols"),
    ("Random symbols seed", "Random symbols seed", "Seed for generating random symbol waveform", "value", "1431655765"),
    ("PRBS order", "PRBS order", "Order of pseudorandom binary sequence", "value", "11"),
    ("PRBS seed", "PRBS seed", "Seed of pseudorandom binary sequence", "value", "1"),
    ("Reverse PRBS in time", "Reverse PRBS in time", "Reverse PRBS in time by reversing tap positions of characteristic polynomial", "toggle", "off"),
    ("Invert PRBS in voltage", "Invert PRBS in voltage", "Invert PRBS in voltage by flipping the values of 0 and 1", "toggle", "off"),
    ("Symbol pattern", "Symbol pattern", "Vector of symbol integers spaced at symbol time interval", "value", "[0 0 1 0 0 1 1 0 1 0 1 1 1 1 0]"),
    ("Binary pattern", "Binary pattern", "Vector of 1s and 0s spaced at sample time interval", "value", "[0 0 0 1 0 0 1 0 1 1 0 0 1 1 1 1 1 0 0 0 1 1 0 1 1 1 0 1 0 1 0]"),
    ("Symbol voltage pattern", "Symbol voltage pattern", "Vector of symbol voltages spaced at symbol time interval", "value", "1/2*[1 1 1 1 -1 -1 -1 -1]"),
    ("Sampled voltage pattern", "Sampled voltage pattern", "Vector of voltages spaced at sample interval", "value", "[zeros(1,(SymbolTime/SampleInterval)),ones(1,(SymbolTime/SampleInterval))]-0.5"),
    ("Sub symbol time delay (s)", "Sub symbol time delay (s)", "Delay stimulus waveform by modulo symbol time", "value", "0"),
    ("Change in IBIS-AMI Manager", "Change in IBIS-AMI Manager", "Modify Rx_Use_Clock_Input reserved AMI parameter button", "action", None),
    ("Generate Clock or Strobe Waveform", "Generate Clock or Strobe Waveform", "Generate clock or strobe waveform from waveform parameters", "toggle", "off"),
    ("Use External Waveform or Clock Times Array", "Use External Waveform or Clock Times Array", "Use external waveform to forward", "toggle", "on"),
    ("Include Analog Channel Model in clock waveform", "Include Analog Channel Model in clock waveform", "Include analog channel model in clock waveform", "toggle", "on"),
    ("Clock Pattern", "Clock Pattern", "Forwarding clock pattern", "toggle", "off"),
    ("Strobe Pattern", "Strobe Pattern", "Forwarding strobe pattern", "toggle", "on"),
    ("Delay (s)", "Delay (s)", "Delay forwarding clock", "value", "0"),
    ("Burst Length", "Burst Length", "Number of symbols between strobe burst pattern", "value", "16"),
    ("Idle Length", "Idle Length", "Number of symbol between bursts", "value", "8"),
    ("Preamble", "Preamble", "Number of additional clock cycles added to beginning of each burst", "value", "2"),
    ("Postamble", "Postamble", "Number of additional clock cycles added to end of each burst", "value", "0"),
    ("Include Transmitter Jitter", "Include Transmitter Jitter", "Include transmitter jitter in forwarded clock", "toggle", "on"),
    ("Tx_Dj (UI)", "Tx_Dj (UI)", "Transmitter deterministic jitter", "value", "0"),
    ("Tx_Rj (UI)", "Tx_Rj (UI)", "Transmitter random jitter", "value", "0"),
    ("Tx_DCD (UI)", "Tx_DCD (UI)", "Transmitter duty cycle distortion", "value", "0"),
    ("Tx_Sj (UI)", "Tx_Sj (UI)", "Transmitter sinusoidal jitter", "value", "0"),
    ("Tx_Sj_Frequency (Hz)", "Tx_Sj_Frequency (Hz)", "Transmitter sinusoidal jitter frequency", "value", "0"),
    ("Waveform Name", "Waveform Name", "Name of waveform parameter in workspace", "choice", "defaultClockWave"),
    ("Waveform Delay (s)", "Waveform Delay (s)", "Delay forwarding clock", "value", "0"),
    ("Clock Times Name", "Clock Times Name", "Name of clock times parameter in workspace", "choice", "defaultClockTimes"),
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
    # Number of symbols：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of symbols")
    if _v in (None, ''):
        parts.append("Length of stimulus pattern used for simulation = 20000")
    else:
        parts.append("Length of stimulus pattern used for simulation = " + _one(_v))
    # Use recommended simulation stop time：开关量，if/else 分支
    _v = _get(values, "Use recommended simulation stop time")
    if _v is None:
        parts.append("Set recommended simulation stop time as simulation stop time = on")
    elif _on(_v):
        parts.append("Set recommended simulation stop time as simulation stop time = on")
    else:
        parts.append("Set recommended simulation stop time as simulation stop time = off")
    # Waveform creation method：要填值或数据，取实例值或占位符
    _v = _get(values, "Waveform creation method")
    if _v in (None, ''):
        parts.append("Define how stimulus waveform is created Random = Symbols")
    else:
        parts.append("Define how stimulus waveform is created Random = " + _one(_v))
    # Random symbols seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Random symbols seed")
    if _v in (None, ''):
        parts.append("Seed for generating random symbol waveform = 1431655765")
    else:
        parts.append("Seed for generating random symbol waveform = " + _one(_v))
    # PRBS order：要填值或数据，取实例值或占位符
    _v = _get(values, "PRBS order")
    if _v in (None, ''):
        parts.append("Order of pseudorandom binary sequence = 11")
    else:
        parts.append("Order of pseudorandom binary sequence = " + _one(_v))
    # PRBS seed：要填值或数据，取实例值或占位符
    _v = _get(values, "PRBS seed")
    if _v in (None, ''):
        parts.append("Seed of pseudorandom binary sequence = 1")
    else:
        parts.append("Seed of pseudorandom binary sequence = " + _one(_v))
    # Reverse PRBS in time：开关量，if/else 分支
    _v = _get(values, "Reverse PRBS in time")
    if _v is None:
        parts.append("Reverse PRBS in time by reversing tap positions of characteristic polynomial = off")
    elif _on(_v):
        parts.append("Reverse PRBS in time by reversing tap positions of characteristic polynomial = on")
    else:
        parts.append("Reverse PRBS in time by reversing tap positions of characteristic polynomial = off")
    # Invert PRBS in voltage：开关量，if/else 分支
    _v = _get(values, "Invert PRBS in voltage")
    if _v is None:
        parts.append("Invert PRBS in voltage by flipping the values of 0 and 1 = off")
    elif _on(_v):
        parts.append("Invert PRBS in voltage by flipping the values of 0 and 1 = on")
    else:
        parts.append("Invert PRBS in voltage by flipping the values of 0 and 1 = off")
    # Symbol pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol pattern")
    if _v in (None, ''):
        parts.append("Vector of symbol integers spaced at symbol time interval = [0 0 1 0 0 1 1 0 1 0 1 1 1 1 0]")
    else:
        parts.append("Vector of symbol integers spaced at symbol time interval = " + _one(_v))
    # Binary pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary pattern")
    if _v in (None, ''):
        parts.append("Vector of 1s and 0s spaced at sample time interval = [0 0 0 1 0 0 1 0 1 1 0 0 1 1 1 1 1 0 0 0 1 1 0 1 1 1 0 1 0 1 0]")
    else:
        parts.append("Vector of 1s and 0s spaced at sample time interval = " + _one(_v))
    # Symbol voltage pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol voltage pattern")
    if _v in (None, ''):
        parts.append("Vector of symbol voltages spaced at symbol time interval = 1/2*[1 1 1 1 -1 -1 -1 -1]")
    else:
        parts.append("Vector of symbol voltages spaced at symbol time interval = " + _one(_v))
    # Sampled voltage pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampled voltage pattern")
    if _v in (None, ''):
        parts.append("Vector of voltages spaced at sample interval = [zeros(1,(SymbolTime/SampleInterval)),ones(1,(SymbolTime/SampleInterval))]-0.5")
    else:
        parts.append("Vector of voltages spaced at sample interval = " + _one(_v))
    # Sub symbol time delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sub symbol time delay (s)")
    if _v in (None, ''):
        parts.append("Delay stimulus waveform by modulo symbol time = 0")
    else:
        parts.append("Delay stimulus waveform by modulo symbol time = " + _one(_v))
    # Change in IBIS-AMI Manager：按钮型，只有帮助说明
    parts.append("Modify Rx_Use_Clock_Input reserved AMI parameter")
    # Generate Clock or Strobe Waveform：开关量，if/else 分支
    _v = _get(values, "Generate Clock or Strobe Waveform")
    if _v is None:
        parts.append("Generate clock or strobe waveform from waveform parameters = off")
    elif _on(_v):
        parts.append("Generate clock or strobe waveform from waveform parameters = on")
    else:
        parts.append("Generate clock or strobe waveform from waveform parameters = off")
    # Use External Waveform or Clock Times Array：开关量，if/else 分支
    _v = _get(values, "Use External Waveform or Clock Times Array")
    if _v is None:
        parts.append("Use external waveform to forward = on")
    elif _on(_v):
        parts.append("Use external waveform to forward = on")
    else:
        parts.append("Use external waveform to forward = off")
    # Include Analog Channel Model in clock waveform：开关量，if/else 分支
    _v = _get(values, "Include Analog Channel Model in clock waveform")
    if _v is None:
        parts.append("Include analog channel model in clock waveform = on")
    elif _on(_v):
        parts.append("Include analog channel model in clock waveform = on")
    else:
        parts.append("Include analog channel model in clock waveform = off")
    # Clock Pattern：开关量，if/else 分支
    _v = _get(values, "Clock Pattern")
    if _v is None:
        parts.append("Forwarding clock pattern = off")
    elif _on(_v):
        parts.append("Forwarding clock pattern = on")
    else:
        parts.append("Forwarding clock pattern = off")
    # Strobe Pattern：开关量，if/else 分支
    _v = _get(values, "Strobe Pattern")
    if _v is None:
        parts.append("Forwarding strobe pattern = on")
    elif _on(_v):
        parts.append("Forwarding strobe pattern = on")
    else:
        parts.append("Forwarding strobe pattern = off")
    # Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Delay (s)")
    if _v in (None, ''):
        parts.append("Delay forwarding clock = 0")
    else:
        parts.append("Delay forwarding clock = " + _one(_v))
    # Burst Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Burst Length")
    if _v in (None, ''):
        parts.append("Number of symbols between strobe burst pattern = 16")
    else:
        parts.append("Number of symbols between strobe burst pattern = " + _one(_v))
    # Idle Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle Length")
    if _v in (None, ''):
        parts.append("Number of symbol between bursts = 8")
    else:
        parts.append("Number of symbol between bursts = " + _one(_v))
    # Preamble：要填值或数据，取实例值或占位符
    _v = _get(values, "Preamble")
    if _v in (None, ''):
        parts.append("Number of additional clock cycles added to beginning of each burst = 2")
    else:
        parts.append("Number of additional clock cycles added to beginning of each burst = " + _one(_v))
    # Postamble：要填值或数据，取实例值或占位符
    _v = _get(values, "Postamble")
    if _v in (None, ''):
        parts.append("Number of additional clock cycles added to end of each burst = 0")
    else:
        parts.append("Number of additional clock cycles added to end of each burst = " + _one(_v))
    # Include Transmitter Jitter：开关量，if/else 分支
    _v = _get(values, "Include Transmitter Jitter")
    if _v is None:
        parts.append("Include transmitter jitter in forwarded clock = on")
    elif _on(_v):
        parts.append("Include transmitter jitter in forwarded clock = on")
    else:
        parts.append("Include transmitter jitter in forwarded clock = off")
    # Tx_Dj (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Dj (UI)")
    if _v in (None, ''):
        parts.append("Transmitter deterministic jitter = 0")
    else:
        parts.append("Transmitter deterministic jitter = " + _one(_v))
    # Tx_Rj (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Rj (UI)")
    if _v in (None, ''):
        parts.append("Transmitter random jitter = 0")
    else:
        parts.append("Transmitter random jitter = " + _one(_v))
    # Tx_DCD (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_DCD (UI)")
    if _v in (None, ''):
        parts.append("Transmitter duty cycle distortion = 0")
    else:
        parts.append("Transmitter duty cycle distortion = " + _one(_v))
    # Tx_Sj (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Sj (UI)")
    if _v in (None, ''):
        parts.append("Transmitter sinusoidal jitter = 0")
    else:
        parts.append("Transmitter sinusoidal jitter = " + _one(_v))
    # Tx_Sj_Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Sj_Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Transmitter sinusoidal jitter frequency = 0")
    else:
        parts.append("Transmitter sinusoidal jitter frequency = " + _one(_v))
    # Waveform Name：选择量，按文档取值分支
    _v = _get(values, "Waveform Name")
    if _v is None:
        parts.append("Name of waveform parameter in workspace = defaultClockWave")
    elif _same(_v, "defaultClockWave"):
        parts.append("Name of waveform parameter in workspace = defaultClockWave")
    elif _same(_v, "character string"):
        parts.append("Name of waveform parameter in workspace = character string")
    else:
        parts.append("Name of waveform parameter in workspace = " + _one(_v))
    # Waveform Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Waveform Delay (s)")
    if _v in (None, ''):
        parts.append("Delay forwarding clock = 0")
    else:
        parts.append("Delay forwarding clock = " + _one(_v))
    # Clock Times Name：选择量，按文档取值分支
    _v = _get(values, "Clock Times Name")
    if _v is None:
        parts.append("Name of clock times parameter in workspace = defaultClockTimes")
    elif _same(_v, "defaultClockTimes"):
        parts.append("Name of clock times parameter in workspace = defaultClockTimes")
    elif _same(_v, "character string"):
        parts.append("Name of clock times parameter in workspace = character string")
    else:
        parts.append("Name of clock times parameter in workspace = " + _one(_v))

