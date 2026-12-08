# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/PLL/Measurements & Testbenches/PLL_Testbench.md
"""块描述：PLLTestbench（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PLLTestbench"
TITLE = "PLL Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Measurements & Testbenches/PLL_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Validate PLL system by measuring operating frequency, lock time, and phase noise"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PLL Testbench block provides input stimulus in the form of a clock signal to a phase-locked loop (PLL) system."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from pll", "input", "Input clock signal scalar"),
    ("to pll", "output", "Output clock signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Set stop time", "Set stop time", "Set recommended minimum simulation stop time as model stop time button", "action", None),
    ("Plot phase noise profile", "Plot phase noise profile", "Plot phase noise profile of the PLL DUT button", "action", None),
    ("Export measurement results", "Export measurement results", "Export measurement results after simulation button", "action", None),
    ("Amplitude (V)", "Amplitude (V)", "Maximum value of stimulus signal at", "value", "PLL input 1"),
    ("Frequency (Hz)", "Frequency (Hz)", "Frequency of stimulus signal at", "value", "PLL input 30e6"),
    ("Add phase noise", "Add phase noise", "Add phase noise as function of frequency", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "Frequency offsets of phase noise from carrier frequency", "value", "[500 1e3 10e3 100e3]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Phase noise power at specified frequency offsets relative to the carrier", "value", "[-115 -122 -142 -161]"),
    ("Estimate phase noise parameters", "Estimate phase noise parameters", "Automatically estimate phase noise parameters", "toggle", "on"),
    ("Period jitter (S)", "Period jitter (S)", "Standard deviation of period jitter", "value", "4.8666e-15"),
    ("Flicker corner frequency (Hz)", "Flicker corner frequency (Hz)", "Corner frequency of flicker noise", "value", "517103.8168"),
    ("Plot fit", "Plot fit", "Plot specified and expected output phase noise density button", "action", None),
    ("Frequency of operation", "Frequency of operation", "Measure operating frequency of PLL DUT", "toggle", "on"),
    ("Lock time", "Lock time", "Measure locking time of PLL DUT", "toggle", "off"),
    ("Target frequency of operation (Hz)", "Target frequency of operation (Hz)", "Target operating frequency of PLL", "value", "DUT to calculate lock time 2.1e9"),
    ("Error tolerance (Hz)", "Error tolerance (Hz)", "Error tolerance for lock time measurement", "value", "1e6"),
    ("Phase noise", "Phase noise", "Measure phase noise level of PLL DUT", "toggle", "off"),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "Smallest positive frequency that can be resolved", "value", "200e3"),
    ("No. of spectral averages", "No. of spectral averages", "Number of spectral averages", "value", "4"),
    ("Hold off time (s)", "Hold off time (s)", "Delays measurement analysis to avoid transients", "value", "0"),
    ("Frequency offset vector (Hz)", "Frequency offset vector (Hz)", "Frequency points relative to fundamental frequency where phase noise is calculated", "value", "[300e3 1e6 3e6 10e6]"),
    ("Lock time (s)", "Lock time (s)", "Maximum time in which PLL", "value", "DUT needs to get locked 3e-6"),
    ("Phase noise (dBc/Hz)", "Phase noise (dBc/Hz)", "Target noise power corresponding to frequency offset vector", "value", "[-85,-125,-150,-180]"),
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
    # Set stop time：按钮型，只有帮助说明
    parts.append("Set recommended minimum simulation stop time as model stop time")
    # Plot phase noise profile：按钮型，只有帮助说明
    parts.append("Plot phase noise profile of the PLL DUT")
    # Export measurement results：按钮型，只有帮助说明
    parts.append("Export measurement results after simulation")
    # Amplitude (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude (V)")
    if _v in (None, ''):
        parts.append("Maximum value of stimulus signal at = PLL input 1")
    else:
        parts.append("Maximum value of stimulus signal at = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of stimulus signal at = PLL input 30e6")
    else:
        parts.append("Frequency of stimulus signal at = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("Add phase noise as function of frequency = off")
    elif _on(_v):
        parts.append("Add phase noise as function of frequency = on")
    else:
        parts.append("Add phase noise as function of frequency = off")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Frequency offsets of phase noise from carrier frequency = [500 1e3 10e3 100e3]")
    else:
        parts.append("Frequency offsets of phase noise from carrier frequency = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise power at specified frequency offsets relative to the carrier = [-115 -122 -142 -161]")
    else:
        parts.append("Phase noise power at specified frequency offsets relative to the carrier = " + _one(_v))
    # Estimate phase noise parameters：开关量，if/else 分支
    _v = _get(values, "Estimate phase noise parameters")
    if _v is None:
        parts.append("Automatically estimate phase noise parameters = on")
    elif _on(_v):
        parts.append("Automatically estimate phase noise parameters = on")
    else:
        parts.append("Automatically estimate phase noise parameters = off")
    # Period jitter (S)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period jitter (S)")
    if _v in (None, ''):
        parts.append("Standard deviation of period jitter = 4.8666e-15")
    else:
        parts.append("Standard deviation of period jitter = " + _one(_v))
    # Flicker corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("Corner frequency of flicker noise = 517103.8168")
    else:
        parts.append("Corner frequency of flicker noise = " + _one(_v))
    # Plot fit：按钮型，只有帮助说明
    parts.append("Plot specified and expected output phase noise density")
    # Frequency of operation：开关量，if/else 分支
    _v = _get(values, "Frequency of operation")
    if _v is None:
        parts.append("Measure operating frequency of PLL DUT = on")
    elif _on(_v):
        parts.append("Measure operating frequency of PLL DUT = on")
    else:
        parts.append("Measure operating frequency of PLL DUT = off")
    # Lock time：开关量，if/else 分支
    _v = _get(values, "Lock time")
    if _v is None:
        parts.append("Measure locking time of PLL DUT = off")
    elif _on(_v):
        parts.append("Measure locking time of PLL DUT = on")
    else:
        parts.append("Measure locking time of PLL DUT = off")
    # Target frequency of operation (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target frequency of operation (Hz)")
    if _v in (None, ''):
        parts.append("Target operating frequency of PLL = DUT to calculate lock time 2.1e9")
    else:
        parts.append("Target operating frequency of PLL = " + _one(_v))
    # Error tolerance (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error tolerance (Hz)")
    if _v in (None, ''):
        parts.append("Error tolerance for lock time measurement = 1e6")
    else:
        parts.append("Error tolerance for lock time measurement = " + _one(_v))
    # Phase noise：开关量，if/else 分支
    _v = _get(values, "Phase noise")
    if _v is None:
        parts.append("Measure phase noise level of PLL DUT = off")
    elif _on(_v):
        parts.append("Measure phase noise level of PLL DUT = on")
    else:
        parts.append("Measure phase noise level of PLL DUT = off")
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Smallest positive frequency that can be resolved = 200e3")
    else:
        parts.append("Smallest positive frequency that can be resolved = " + _one(_v))
    # No. of spectral averages：要填值或数据，取实例值或占位符
    _v = _get(values, "No. of spectral averages")
    if _v in (None, ''):
        parts.append("Number of spectral averages = 4")
    else:
        parts.append("Number of spectral averages = " + _one(_v))
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("Delays measurement analysis to avoid transients = 0")
    else:
        parts.append("Delays measurement analysis to avoid transients = " + _one(_v))
    # Frequency offset vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency offset vector (Hz)")
    if _v in (None, ''):
        parts.append("Frequency points relative to fundamental frequency where phase noise is calculated = [300e3 1e6 3e6 10e6]")
    else:
        parts.append("Frequency points relative to fundamental frequency where phase noise is calculated = " + _one(_v))
    # Lock time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock time (s)")
    if _v in (None, ''):
        parts.append("Maximum time in which PLL = DUT needs to get locked 3e-6")
    else:
        parts.append("Maximum time in which PLL = " + _one(_v))
    # Phase noise (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Target noise power corresponding to frequency offset vector = [-85,-125,-150,-180]")
    else:
        parts.append("Target noise power corresponding to frequency offset vector = " + _one(_v))

