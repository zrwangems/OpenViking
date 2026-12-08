# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox HDL Support/Sinks/Spectrum_Analyzer.md
"""块描述：SpectrumAnalyzer（DSP System Toolbox HDL Support，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SpectrumAnalyzer"
TITLE = "Spectrum Analyzer"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Sinks/Spectrum_Analyzer.md",
    "Audio Toolbox/Sinks/Spectrum_Analyzer.md",
    "DSP System Toolbox/Sinks/Spectrum_Analyzer.md",
    "RF Blockset/Circuit Envelope/Utilities/Spectrum_Analyzer.md",
    "Simscape/Utilities/Spectrum_Analyzer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display frequency spectrum"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Spectrum Analyzer block, referred to here as the scope, displays frequency-domain signals and the frequency spectrum of time-domain signals. The scope shows the spectrum view and the spectrogram view."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Signals to visualize scalar | vector | matrix | array"),
    ("F", "input", "Frequencies in Hz column vector"),
    ("RBW", "input", "RBW Value positive scalar"),
    ("VBW", "input", "VBW Value positive scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Spectrum", "Spectrum", "Type of spectrum to display", "choice", "Power"),
    ("Spectrogram", "Spectrogram", "Type of spectrogram to display", "choice", "Power"),
    ("Sample Rate (Hz)", "Sample Rate (Hz)", "Sample rate the scope uses in Hz", "value", "Inherited"),
    ("Offset (Hz)", "Offset (Hz)", "Offset to apply to frequency axis", "value", "0"),
    ("Num Inputs", "Num Inputs", "Number of input ports", "value", "1"),
    ("Open at Simulation Start", "Open at Simulation Start", "Automatically open scope when simulation starts", "toggle", "on"),
    ("Display Precision", "Display Precision", "Precision of data in scope display", "value", "4"),
    ("Y-Label", "Y-Label", "y -axis label character", "value", None),
    ("Y-Limits", "Y-Limits", "y -axis limits", "choice", "[ −80 20 ]"),
    ("Title", "Title", "Display title character", "value", None),
    ("Show Grid", "Show Grid", "Show internal grid lines", "toggle", "on"),
    ("Color Map", "Color Map", "Spectrogram colormap", "value", "jet"),
    ("Color Limits", "Color Limits", "Color limits of spectrogram", "choice", "[ -80 20 ]"),
    ("Plot Type", "Plot Type", "Plot type", "choice", "Line"),
    ("Font Size", "Font Size", "Font size of labels", "value", "8.5"),
    ("Background", "Background", "Window background", "choice", "black"),
    ("Axes", "Axes", "Axes background color", "choice", "black"),
    ("Labels", "Labels", "Color of labels", "choice", "gray"),
    ("Line", "Line", "Channel for line property settings channel names", "value", None),
    ("Visible", "Visible", "Channel visibility", "toggle", "on"),
    ("Style", "Style", "Line style", "choice", "-"),
    ("Width", "Width", "Line width", "choice", "1.5"),
    ("Marker", "Marker", "Data point markers", "choice", "None"),
    ("Color", "Color", "Line color", "choice", "yellow"),
    ("Legend", "Legend", "Show or hide signal legend button", "action", None),
    ("Colorbar", "Colorbar", "Show or hide color bar button", "action", None),
    ("Layout", "Layout", "Stack axes vertically or horizontally vertical", "choice", "layout"),
    ("Copy to Clipboard", "Copy to Clipboard", "Send display to clipboard button", "action", None),
    ("Preserve Colors", "Preserve Colors", "Preserve colors when copying to clipboard", "toggle", "off"),
    ("Print", "Print", "Print display button", "action", None),
    ("Input Domain", "Input Domain", "Domain of the input signal", "choice", "Time"),
    ("Frequency (Hz)", "Frequency (Hz)", "Frequency vector", "value", "Auto"),
    ("Input Unit", "Input Unit", "Units of frequency input", "value", "dBm"),
    ("Estimation Method", "Estimation Method", "Spectrum estimation method Filter", "choice", "Bank"),
    ("Resolution Method", "Resolution Method", "Frequency resolution method", "choice", "RBW"),
    ("Filter Sharpness", "Filter Sharpness", "Sharpness of lowpass filter", "value", "0.5"),
    ("RBW (Hz)", "RBW (Hz)", "Resolution bandwidth in Hz", "value", "Auto"),
    ("Window Length", "Window Length", "Window length", "value", "1024"),
    ("FFT Length", "FFT Length", "Length of FFT", "value", "Auto"),
    ("Averaging Method", "Averaging Method", "Smoothing method", "choice", "VBW"),
    ("VBW (Hz)", "VBW (Hz)", "Video bandwidth", "value", "Auto"),
    ("Forgetting Factor", "Forgetting Factor", "Forgetting factor of weighted average method", "value", "0.9"),
    ("Spectral Averages", "Spectral Averages", "Number of spectral averages", "value", "1"),
    ("Frequency Span", "Frequency Span", "Frequency span mode", "choice", "Full"),
    ("Span (Hz)", "Span (Hz)", "Frequency span to compute spectrum in", "value", "Hz 10e3"),
    ("Center Frequency (Hz)", "Center Frequency (Hz)", "Center of frequency span in", "value", "Hz 0"),
    ("Start Frequency (Hz)", "Start Frequency (Hz)", "Start frequency in", "value", "Hz -5e3"),
    ("Stop Frequency (Hz)", "Stop Frequency (Hz)", "Stop frequency in", "value", "Hz 5e3"),
    ("Window", "Window", "Windowing method", "value", "Hann"),
    ("Attenuation (dB)", "Attenuation (dB)", "Sidelobe attenuation in dB", "value", "60"),
    ("Overlap (%)", "Overlap (%)", "Percentage of overlap", "value", "0"),
    ("Channel", "Channel", "Channel for which to obtain measurements", "value", "1"),
    ("Data Cursors", "Data Cursors", "Enable cursor measurements button", "action", None),
    ("Snap to data", "Snap to data", "Snap cursors to data", "toggle", "off"),
    ("Lock cursor spacing", "Lock cursor spacing", "Lock cursor spacing", "toggle", "off"),
    ("Peak Finder", "Peak Finder", "Enable peak finder measurements button", "action", None),
    ("Num Peaks", "Num Peaks", "Maximum number of peaks to show", "value", "3"),
    ("Min Height", "Min Height", "Level above which scope detects peaks", "value", "-Inf"),
    ("Min Distance", "Min Distance", "Minimum number of samples between adjacent peaks", "value", "1"),
    ("Threshold", "Threshold", "Minimum difference between height of peak and its neighboring samples", "value", "0"),
    ("Label Peaks", "Label Peaks", "Label peaks button", "action", None),
    ("Distortion", "Distortion", "Enable distortion measurements button", "action", None),
    ("Distortion Type", "Distortion Type", "Type of measurement to display", "choice", "Harmonic"),
    ("Num Harmonics", "Num Harmonics", "Number of harmonics to measure", "value", "6"),
    ("Label Harmonics", "Label Harmonics", "Label harmonics", "toggle", "off"),
    ("Label Frequencies", "Label Frequencies", "Label frequencies", "toggle", "off"),
    ("Phase Noise", "Phase Noise", "Enable phase noise measurements button", "action", None),
    ("Frequency Offsets (Hz)", "Frequency Offsets (Hz)", "Frequency offsets in Hz", "value", "[ 10 100 1000 ]"),
    ("Plot Target Phase Noise", "Plot Target Phase Noise", "Option to plot target phase noise profile", "toggle", "off"),
    ("Target Phase Noise (dBc/Hz)", "Target Phase Noise (dBc/Hz)", "Target phase noise profile in dBc/Hz", "value", "[ -300 -300 -300 ]"),
    ("Label Phase Noise", "Label Phase Noise", "Option to label measured phase noise on plot", "toggle", "off"),
    ("Two-Sided Spectrum", "Two-Sided Spectrum", "Enable two-sided spectrum view", "toggle", "on"),
    ("Normal Trace", "Normal Trace", "Normal trace view", "toggle", "on"),
    ("Max-Hold Trace", "Max-Hold Trace", "Maximum hold trace view", "toggle", "off"),
    ("Min-Hold Trace", "Min-Hold Trace", "Minimum hold trace view", "toggle", "off"),
    ("Frequency Scale", "Frequency Scale", "Scale of frequency axis", "choice", "Linear"),
    ("Reference load (Ω)", "Reference load (Ω)", "Reference load in", "value", "Ω 1"),
    ("Spectrum Unit", "Spectrum Unit", "Units of the spectrum", "value", "dBm"),
    ("Full Scale", "Full Scale", "Full scale for dBFS units", "value", "Auto"),
    ("Time Resolution (s)", "Time Resolution (s)", "Time resolution in seconds", "value", "Auto"),
    ("Time Span (s)", "Time Span (s)", "Time span in seconds", "value", "Auto"),
    ("Upper Mask", "Upper Mask", "Enable upper spectral mask button", "action", None),
    ("Lower Mask", "Lower Mask", "Enable lower spectral mask button", "action", None),
    ("Upper Limits", "Upper Limits", "Limit for upper spectral mask", "value", "Inf"),
    ("Lower Limits", "Lower Limits", "Limit for lower spectral mask", "value", "-Inf"),
    ("Reference Level (dBr)", "Reference Level (dBr)", "Reference level for mask power values", "value", "0"),
    ("Frequency Offset (Hz)", "Frequency Offset (Hz)", "Frequency offset in", "value", "Hz 0"),
    ("Channel Measurements", "Channel Measurements", "Enable channel measurements button", "action", None),
    ("Type", "Type", "Type of measurement data to display Occupied", "choice", "BW"),
    ("Occupied BW (%)", "Occupied BW (%)", "Percentage of power to compute occupied bandwidth", "value", "99"),
    ("Num Pairs", "Num Pairs", "Number of adjacent channel pairs", "value", "2"),
    ("Offsets (Hz)", "Offsets (Hz)", "ACPR offsets in Hz", "value", "[2000 3500]"),
    ("Adjacent BW (Hz)", "Adjacent BW (Hz)", "Adjacent channel bandwidth in", "value", "Hz 1000"),
    ("Filter Shape", "Filter Shape", "Filter shape", "choice", "None"),
    ("Roll-off Factor", "Roll-off Factor", "Roll-off factor", "value", "0.5"),
    ("BT Product", "BT Product", "BT product", "value", "0.5"),
    ("Channel Names", "Channel Names", "Input channel names", "value", "[]"),
    ("Maximize Axes", "Maximize Axes", "Maximize size of plots", "choice", "Auto"),
    ("Axes Scaling", "Axes Scaling", "Y-axis scaling mode", "choice", "OnceAtStop"),
    ("Number of Updates", "Number of Updates", "Number of updates before scaling", "value", "100"),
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
    # Spectrum：选择量，按文档取值分支
    _v = _get(values, "Spectrum")
    if _v is None:
        parts.append("Type of spectrum to display = Power")
    elif _same(_v, "Power"):
        parts.append("Type of spectrum to display = Power")
    elif _same(_v, "Power Density"):
        parts.append("Type of spectrum to display = Power Density")
    elif _same(_v, "RMS"):
        parts.append("Type of spectrum to display = RMS")
    else:
        parts.append("Type of spectrum to display = " + _one(_v))
    # Spectrogram：选择量，按文档取值分支
    _v = _get(values, "Spectrogram")
    if _v is None:
        parts.append("Type of spectrogram to display = Power")
    elif _same(_v, "Power"):
        parts.append("Type of spectrogram to display = Power")
    elif _same(_v, "Power Density"):
        parts.append("Type of spectrogram to display = Power Density")
    elif _same(_v, "RMS"):
        parts.append("Type of spectrogram to display = RMS")
    else:
        parts.append("Type of spectrogram to display = " + _one(_v))
    # Sample Rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate the scope uses in Hz = Inherited")
    else:
        parts.append("Sample rate the scope uses in Hz = " + _one(_v))
    # Offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset (Hz)")
    if _v in (None, ''):
        parts.append("Offset to apply to frequency axis = 0")
    else:
        parts.append("Offset to apply to frequency axis = " + _one(_v))
    # Num Inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Inputs")
    if _v in (None, ''):
        parts.append("Number of input ports = 1")
    else:
        parts.append("Number of input ports = " + _one(_v))
    # Open at Simulation Start：开关量，if/else 分支
    _v = _get(values, "Open at Simulation Start")
    if _v is None:
        parts.append("Automatically open scope when simulation starts = on")
    elif _on(_v):
        parts.append("Automatically open scope when simulation starts = on")
    else:
        parts.append("Automatically open scope when simulation starts = off")
    # Display Precision：要填值或数据，取实例值或占位符
    _v = _get(values, "Display Precision")
    if _v in (None, ''):
        parts.append("Precision of data in scope display = 4")
    else:
        parts.append("Precision of data in scope display = " + _one(_v))
    # Y-Label：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-Label")
    if _v not in (None, ''):
        parts.append("y -axis label character = " + _one(_v))
    # Y-Limits：选择量，按文档取值分支
    _v = _get(values, "Y-Limits")
    if _v is None:
        parts.append("y -axis limits = [ −80 20 ]")
    elif _same(_v, "[ −80 20 ]"):
        parts.append("y -axis limits = [ −80 20 ]")
    elif _same(_v, "[ ymin ymax ]"):
        parts.append("y -axis limits = [ ymin ymax ]")
    else:
        parts.append("y -axis limits = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v not in (None, ''):
        parts.append("Display title character = " + _one(_v))
    # Show Grid：开关量，if/else 分支
    _v = _get(values, "Show Grid")
    if _v is None:
        parts.append("Show internal grid lines = on")
    elif _on(_v):
        parts.append("Show internal grid lines = on")
    else:
        parts.append("Show internal grid lines = off")
    # Color Map：要填值或数据，取实例值或占位符
    _v = _get(values, "Color Map")
    if _v in (None, ''):
        parts.append("Spectrogram colormap = jet")
    else:
        parts.append("Spectrogram colormap = " + _one(_v))
    # Color Limits：选择量，按文档取值分支
    _v = _get(values, "Color Limits")
    if _v is None:
        parts.append("Color limits of spectrogram = [ -80 20 ]")
    elif _same(_v, "[ -80 20 ]"):
        parts.append("Color limits of spectrogram = [ -80 20 ]")
    elif _same(_v, "[ colorMin colorMax ]"):
        parts.append("Color limits of spectrogram = [ colorMin colorMax ]")
    else:
        parts.append("Color limits of spectrogram = " + _one(_v))
    # Plot Type：选择量，按文档取值分支
    _v = _get(values, "Plot Type")
    if _v is None:
        parts.append("Plot type = Line")
    elif _same(_v, "Line"):
        parts.append("Plot type = Line")
    elif _same(_v, "Stem"):
        parts.append("Plot type = Stem")
    else:
        parts.append("Plot type = " + _one(_v))
    # Font Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Font Size")
    if _v in (None, ''):
        parts.append("Font size of labels = 8.5")
    else:
        parts.append("Font size of labels = " + _one(_v))
    # Background：选择量，按文档取值分支
    _v = _get(values, "Background")
    if _v is None:
        parts.append("Window background = black")
    elif _same(_v, "black"):
        parts.append("Window background = black")
    elif _same(_v, "color picker"):
        parts.append("Window background = color picker")
    else:
        parts.append("Window background = " + _one(_v))
    # Axes：选择量，按文档取值分支
    _v = _get(values, "Axes")
    if _v is None:
        parts.append("Axes background color = black")
    elif _same(_v, "black"):
        parts.append("Axes background color = black")
    elif _same(_v, "color picker"):
        parts.append("Axes background color = color picker")
    else:
        parts.append("Axes background color = " + _one(_v))
    # Labels：选择量，按文档取值分支
    _v = _get(values, "Labels")
    if _v is None:
        parts.append("Color of labels = gray")
    elif _same(_v, "gray"):
        parts.append("Color of labels = gray")
    elif _same(_v, "color picker"):
        parts.append("Color of labels = color picker")
    else:
        parts.append("Color of labels = " + _one(_v))
    # Line：要填值或数据，取实例值或占位符
    _v = _get(values, "Line")
    if _v not in (None, ''):
        parts.append("Channel for line property settings channel names = " + _one(_v))
    # Visible：开关量，if/else 分支
    _v = _get(values, "Visible")
    if _v is None:
        parts.append("Channel visibility = on")
    elif _on(_v):
        parts.append("Channel visibility = on")
    else:
        parts.append("Channel visibility = off")
    # Style：选择量，按文档取值分支
    _v = _get(values, "Style")
    if _v is None:
        parts.append("Line style = -")
    elif _same(_v, "-"):
        parts.append("Line style = -")
    elif _same(_v, ":"):
        parts.append("Line style = :")
    elif _same(_v, "-."):
        parts.append("Line style = -.")
    elif _same(_v, "--"):
        parts.append("Line style = --")
    elif _same(_v, "None"):
        parts.append("Line style = None")
    else:
        parts.append("Line style = " + _one(_v))
    # Width：选择量，按文档取值分支
    _v = _get(values, "Width")
    if _v is None:
        parts.append("Line width = 1.5")
    elif _same(_v, "1.5"):
        parts.append("Line width = 1.5")
    elif _same(_v, "0.5"):
        parts.append("Line width = 0.5")
    elif _same(_v, "1"):
        parts.append("Line width = 1")
    elif _same(_v, "2"):
        parts.append("Line width = 2")
    else:
        parts.append("Line width = " + _one(_v))
    # Marker：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("Data point markers = None")
    elif _same(_v, "None"):
        parts.append("Data point markers = None")
    elif _same(_v, "+"):
        parts.append("Data point markers = +")
    elif _same(_v, "x"):
        parts.append("Data point markers = x")
    else:
        parts.append("Data point markers = " + _one(_v))
    # Color：选择量，按文档取值分支
    _v = _get(values, "Color")
    if _v is None:
        parts.append("Line color = yellow")
    elif _same(_v, "yellow"):
        parts.append("Line color = yellow")
    elif _same(_v, "color picker"):
        parts.append("Line color = color picker")
    else:
        parts.append("Line color = " + _one(_v))
    # Legend：按钮型，只有帮助说明
    parts.append("Show or hide signal legend")
    # Colorbar：按钮型，只有帮助说明
    parts.append("Show or hide color bar")
    # Layout：选择量，按文档取值分支
    _v = _get(values, "Layout")
    if _v is None:
        parts.append("Stack axes vertically or horizontally vertical = layout")
    elif _same(_v, "layout"):
        parts.append("Stack axes vertically or horizontally vertical = layout")
    elif _same(_v, "horizontal layout"):
        parts.append("Stack axes vertically or horizontally vertical = horizontal layout")
    else:
        parts.append("Stack axes vertically or horizontally vertical = " + _one(_v))
    # Copy to Clipboard：按钮型，只有帮助说明
    parts.append("Send display to clipboard")
    # Preserve Colors：开关量，if/else 分支
    _v = _get(values, "Preserve Colors")
    if _v is None:
        parts.append("Preserve colors when copying to clipboard = off")
    elif _on(_v):
        parts.append("Preserve colors when copying to clipboard = on")
    else:
        parts.append("Preserve colors when copying to clipboard = off")
    # Print：按钮型，只有帮助说明
    parts.append("Print display")
    # Input Domain：选择量，按文档取值分支
    _v = _get(values, "Input Domain")
    if _v is None:
        parts.append("Domain of the input signal = Time")
    elif _same(_v, "Time"):
        parts.append("Domain of the input signal = Time")
    elif _same(_v, "Frequency"):
        parts.append("Domain of the input signal = Frequency")
    else:
        parts.append("Domain of the input signal = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency vector = Auto")
    else:
        parts.append("Frequency vector = " + _one(_v))
    # Input Unit：要填值或数据，取实例值或占位符
    _v = _get(values, "Input Unit")
    if _v in (None, ''):
        parts.append("Units of frequency input = dBm")
    else:
        parts.append("Units of frequency input = " + _one(_v))
    # Estimation Method：选择量，按文档取值分支
    _v = _get(values, "Estimation Method")
    if _v is None:
        parts.append("Spectrum estimation method Filter = Bank")
    elif _same(_v, "Bank"):
        parts.append("Spectrum estimation method Filter = Bank")
    elif _same(_v, "Welch"):
        parts.append("Spectrum estimation method Filter = Welch")
    else:
        parts.append("Spectrum estimation method Filter = " + _one(_v))
    # Resolution Method：选择量，按文档取值分支
    _v = _get(values, "Resolution Method")
    if _v is None:
        parts.append("Frequency resolution method = RBW")
    elif _same(_v, "RBW"):
        parts.append("Frequency resolution method = RBW")
    elif _same(_v, "Number of frequency bands"):
        parts.append("Frequency resolution method = Number of frequency bands")
    elif _same(_v, "Window length"):
        parts.append("Frequency resolution method = Window length")
    else:
        parts.append("Frequency resolution method = " + _one(_v))
    # Filter Sharpness：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter Sharpness")
    if _v in (None, ''):
        parts.append("Sharpness of lowpass filter = 0.5")
    else:
        parts.append("Sharpness of lowpass filter = " + _one(_v))
    # RBW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "RBW (Hz)")
    if _v in (None, ''):
        parts.append("Resolution bandwidth in Hz = Auto")
    else:
        parts.append("Resolution bandwidth in Hz = " + _one(_v))
    # Window Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window Length")
    if _v in (None, ''):
        parts.append("Window length = 1024")
    else:
        parts.append("Window length = " + _one(_v))
    # FFT Length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT Length")
    if _v in (None, ''):
        parts.append("Length of FFT = Auto")
    else:
        parts.append("Length of FFT = " + _one(_v))
    # Averaging Method：选择量，按文档取值分支
    _v = _get(values, "Averaging Method")
    if _v is None:
        parts.append("Smoothing method = VBW")
    elif _same(_v, "VBW"):
        parts.append("Smoothing method = VBW")
    elif _same(_v, "Exponential"):
        parts.append("Smoothing method = Exponential")
    elif _same(_v, "Running"):
        parts.append("Smoothing method = Running")
    else:
        parts.append("Smoothing method = " + _one(_v))
    # VBW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "VBW (Hz)")
    if _v in (None, ''):
        parts.append("Video bandwidth = Auto")
    else:
        parts.append("Video bandwidth = " + _one(_v))
    # Forgetting Factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting Factor")
    if _v in (None, ''):
        parts.append("Forgetting factor of weighted average method = 0.9")
    else:
        parts.append("Forgetting factor of weighted average method = " + _one(_v))
    # Spectral Averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Spectral Averages")
    if _v in (None, ''):
        parts.append("Number of spectral averages = 1")
    else:
        parts.append("Number of spectral averages = " + _one(_v))
    # Frequency Span：选择量，按文档取值分支
    _v = _get(values, "Frequency Span")
    if _v is None:
        parts.append("Frequency span mode = Full")
    elif _same(_v, "Full"):
        parts.append("Frequency span mode = Full")
    elif _same(_v, "Span and Center Frequency"):
        parts.append("Frequency span mode = Span and Center Frequency")
    elif _same(_v, "Start and Stop Frequencies"):
        parts.append("Frequency span mode = Start and Stop Frequencies")
    else:
        parts.append("Frequency span mode = " + _one(_v))
    # Span (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Span (Hz)")
    if _v in (None, ''):
        parts.append("Frequency span to compute spectrum in = Hz 10e3")
    else:
        parts.append("Frequency span to compute spectrum in = " + _one(_v))
    # Center Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Center Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Center of frequency span in = Hz 0")
    else:
        parts.append("Center of frequency span in = " + _one(_v))
    # Start Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Start frequency in = Hz -5e3")
    else:
        parts.append("Start frequency in = " + _one(_v))
    # Stop Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stop Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Stop frequency in = Hz 5e3")
    else:
        parts.append("Stop frequency in = " + _one(_v))
    # Window：要填值或数据，取实例值或占位符
    _v = _get(values, "Window")
    if _v in (None, ''):
        parts.append("Windowing method = Hann")
    else:
        parts.append("Windowing method = " + _one(_v))
    # Attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Attenuation (dB)")
    if _v in (None, ''):
        parts.append("Sidelobe attenuation in dB = 60")
    else:
        parts.append("Sidelobe attenuation in dB = " + _one(_v))
    # Overlap (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap (%)")
    if _v in (None, ''):
        parts.append("Percentage of overlap = 0")
    else:
        parts.append("Percentage of overlap = " + _one(_v))
    # Channel：要填值或数据，取实例值或占位符
    _v = _get(values, "Channel")
    if _v in (None, ''):
        parts.append("Channel for which to obtain measurements = 1")
    else:
        parts.append("Channel for which to obtain measurements = " + _one(_v))
    # Data Cursors：按钮型，只有帮助说明
    parts.append("Enable cursor measurements")
    # Snap to data：开关量，if/else 分支
    _v = _get(values, "Snap to data")
    if _v is None:
        parts.append("Snap cursors to data = off")
    elif _on(_v):
        parts.append("Snap cursors to data = on")
    else:
        parts.append("Snap cursors to data = off")
    # Lock cursor spacing：开关量，if/else 分支
    _v = _get(values, "Lock cursor spacing")
    if _v is None:
        parts.append("Lock cursor spacing = off")
    elif _on(_v):
        parts.append("Lock cursor spacing = on")
    else:
        parts.append("Lock cursor spacing = off")
    # Peak Finder：按钮型，只有帮助说明
    parts.append("Enable peak finder measurements")
    # Num Peaks：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Peaks")
    if _v in (None, ''):
        parts.append("Maximum number of peaks to show = 3")
    else:
        parts.append("Maximum number of peaks to show = " + _one(_v))
    # Min Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Min Height")
    if _v in (None, ''):
        parts.append("Level above which scope detects peaks = -Inf")
    else:
        parts.append("Level above which scope detects peaks = " + _one(_v))
    # Min Distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Min Distance")
    if _v in (None, ''):
        parts.append("Minimum number of samples between adjacent peaks = 1")
    else:
        parts.append("Minimum number of samples between adjacent peaks = " + _one(_v))
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("Minimum difference between height of peak and its neighboring samples = 0")
    else:
        parts.append("Minimum difference between height of peak and its neighboring samples = " + _one(_v))
    # Label Peaks：按钮型，只有帮助说明
    parts.append("Label peaks")
    # Distortion：按钮型，只有帮助说明
    parts.append("Enable distortion measurements")
    # Distortion Type：选择量，按文档取值分支
    _v = _get(values, "Distortion Type")
    if _v is None:
        parts.append("Type of measurement to display = Harmonic")
    elif _same(_v, "Harmonic"):
        parts.append("Type of measurement to display = Harmonic")
    elif _same(_v, "Intermodulation"):
        parts.append("Type of measurement to display = Intermodulation")
    else:
        parts.append("Type of measurement to display = " + _one(_v))
    # Num Harmonics：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Harmonics")
    if _v in (None, ''):
        parts.append("Number of harmonics to measure = 6")
    else:
        parts.append("Number of harmonics to measure = " + _one(_v))
    # Label Harmonics：开关量，if/else 分支
    _v = _get(values, "Label Harmonics")
    if _v is None:
        parts.append("Label harmonics = off")
    elif _on(_v):
        parts.append("Label harmonics = on")
    else:
        parts.append("Label harmonics = off")
    # Label Frequencies：开关量，if/else 分支
    _v = _get(values, "Label Frequencies")
    if _v is None:
        parts.append("Label frequencies = off")
    elif _on(_v):
        parts.append("Label frequencies = on")
    else:
        parts.append("Label frequencies = off")
    # Phase Noise：按钮型，只有帮助说明
    parts.append("Enable phase noise measurements")
    # Frequency Offsets (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency Offsets (Hz)")
    if _v in (None, ''):
        parts.append("Frequency offsets in Hz = [ 10 100 1000 ]")
    else:
        parts.append("Frequency offsets in Hz = " + _one(_v))
    # Plot Target Phase Noise：开关量，if/else 分支
    _v = _get(values, "Plot Target Phase Noise")
    if _v is None:
        parts.append("Option to plot target phase noise profile = off")
    elif _on(_v):
        parts.append("Option to plot target phase noise profile = on")
    else:
        parts.append("Option to plot target phase noise profile = off")
    # Target Phase Noise (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target Phase Noise (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Target phase noise profile in dBc/Hz = [ -300 -300 -300 ]")
    else:
        parts.append("Target phase noise profile in dBc/Hz = " + _one(_v))
    # Label Phase Noise：开关量，if/else 分支
    _v = _get(values, "Label Phase Noise")
    if _v is None:
        parts.append("Option to label measured phase noise on plot = off")
    elif _on(_v):
        parts.append("Option to label measured phase noise on plot = on")
    else:
        parts.append("Option to label measured phase noise on plot = off")
    # Two-Sided Spectrum：开关量，if/else 分支
    _v = _get(values, "Two-Sided Spectrum")
    if _v is None:
        parts.append("Enable two-sided spectrum view = on")
    elif _on(_v):
        parts.append("Enable two-sided spectrum view = on")
    else:
        parts.append("Enable two-sided spectrum view = off")
    # Normal Trace：开关量，if/else 分支
    _v = _get(values, "Normal Trace")
    if _v is None:
        parts.append("Normal trace view = on")
    elif _on(_v):
        parts.append("Normal trace view = on")
    else:
        parts.append("Normal trace view = off")
    # Max-Hold Trace：开关量，if/else 分支
    _v = _get(values, "Max-Hold Trace")
    if _v is None:
        parts.append("Maximum hold trace view = off")
    elif _on(_v):
        parts.append("Maximum hold trace view = on")
    else:
        parts.append("Maximum hold trace view = off")
    # Min-Hold Trace：开关量，if/else 分支
    _v = _get(values, "Min-Hold Trace")
    if _v is None:
        parts.append("Minimum hold trace view = off")
    elif _on(_v):
        parts.append("Minimum hold trace view = on")
    else:
        parts.append("Minimum hold trace view = off")
    # Frequency Scale：选择量，按文档取值分支
    _v = _get(values, "Frequency Scale")
    if _v is None:
        parts.append("Scale of frequency axis = Linear")
    elif _same(_v, "Linear"):
        parts.append("Scale of frequency axis = Linear")
    elif _same(_v, "Log"):
        parts.append("Scale of frequency axis = Log")
    else:
        parts.append("Scale of frequency axis = " + _one(_v))
    # Reference load (Ω)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference load (Ω)")
    if _v in (None, ''):
        parts.append("Reference load in = Ω 1")
    else:
        parts.append("Reference load in = " + _one(_v))
    # Spectrum Unit：要填值或数据，取实例值或占位符
    _v = _get(values, "Spectrum Unit")
    if _v in (None, ''):
        parts.append("Units of the spectrum = dBm")
    else:
        parts.append("Units of the spectrum = " + _one(_v))
    # Full Scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Full Scale")
    if _v in (None, ''):
        parts.append("Full scale for dBFS units = Auto")
    else:
        parts.append("Full scale for dBFS units = " + _one(_v))
    # Time Resolution (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Resolution (s)")
    if _v in (None, ''):
        parts.append("Time resolution in seconds = Auto")
    else:
        parts.append("Time resolution in seconds = " + _one(_v))
    # Time Span (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Span (s)")
    if _v in (None, ''):
        parts.append("Time span in seconds = Auto")
    else:
        parts.append("Time span in seconds = " + _one(_v))
    # Upper Mask：按钮型，只有帮助说明
    parts.append("Enable upper spectral mask")
    # Lower Mask：按钮型，只有帮助说明
    parts.append("Enable lower spectral mask")
    # Upper Limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper Limits")
    if _v in (None, ''):
        parts.append("Limit for upper spectral mask = Inf")
    else:
        parts.append("Limit for upper spectral mask = " + _one(_v))
    # Lower Limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower Limits")
    if _v in (None, ''):
        parts.append("Limit for lower spectral mask = -Inf")
    else:
        parts.append("Limit for lower spectral mask = " + _one(_v))
    # Reference Level (dBr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference Level (dBr)")
    if _v in (None, ''):
        parts.append("Reference level for mask power values = 0")
    else:
        parts.append("Reference level for mask power values = " + _one(_v))
    # Frequency Offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency Offset (Hz)")
    if _v in (None, ''):
        parts.append("Frequency offset in = Hz 0")
    else:
        parts.append("Frequency offset in = " + _one(_v))
    # Channel Measurements：按钮型，只有帮助说明
    parts.append("Enable channel measurements")
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Type of measurement data to display Occupied = BW")
    elif _same(_v, "BW"):
        parts.append("Type of measurement data to display Occupied = BW")
    elif _same(_v, "ACPR"):
        parts.append("Type of measurement data to display Occupied = ACPR")
    else:
        parts.append("Type of measurement data to display Occupied = " + _one(_v))
    # Occupied BW (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Occupied BW (%)")
    if _v in (None, ''):
        parts.append("Percentage of power to compute occupied bandwidth = 99")
    else:
        parts.append("Percentage of power to compute occupied bandwidth = " + _one(_v))
    # Num Pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Pairs")
    if _v in (None, ''):
        parts.append("Number of adjacent channel pairs = 2")
    else:
        parts.append("Number of adjacent channel pairs = " + _one(_v))
    # Offsets (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Offsets (Hz)")
    if _v in (None, ''):
        parts.append("ACPR offsets in Hz = [2000 3500]")
    else:
        parts.append("ACPR offsets in Hz = " + _one(_v))
    # Adjacent BW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Adjacent BW (Hz)")
    if _v in (None, ''):
        parts.append("Adjacent channel bandwidth in = Hz 1000")
    else:
        parts.append("Adjacent channel bandwidth in = " + _one(_v))
    # Filter Shape：选择量，按文档取值分支
    _v = _get(values, "Filter Shape")
    if _v is None:
        parts.append("Filter shape = None")
    elif _same(_v, "None"):
        parts.append("Filter shape = None")
    elif _same(_v, "RRC"):
        parts.append("Filter shape = RRC")
    elif _same(_v, "Gaussian"):
        parts.append("Filter shape = Gaussian")
    else:
        parts.append("Filter shape = " + _one(_v))
    # Roll-off Factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll-off Factor")
    if _v in (None, ''):
        parts.append("Roll-off factor = 0.5")
    else:
        parts.append("Roll-off factor = " + _one(_v))
    # BT Product：要填值或数据，取实例值或占位符
    _v = _get(values, "BT Product")
    if _v in (None, ''):
        parts.append("BT product = 0.5")
    else:
        parts.append("BT product = " + _one(_v))
    # Channel Names：要填值或数据，取实例值或占位符
    _v = _get(values, "Channel Names")
    if _v in (None, ''):
        parts.append("Input channel names = []")
    else:
        parts.append("Input channel names = " + _one(_v))
    # Maximize Axes：选择量，按文档取值分支
    _v = _get(values, "Maximize Axes")
    if _v is None:
        parts.append("Maximize size of plots = Auto")
    elif _same(_v, "Auto"):
        parts.append("Maximize size of plots = Auto")
    elif _same(_v, "Off"):
        parts.append("Maximize size of plots = Off")
    elif _same(_v, "On"):
        parts.append("Maximize size of plots = On")
    else:
        parts.append("Maximize size of plots = " + _one(_v))
    # Axes Scaling：选择量，按文档取值分支
    _v = _get(values, "Axes Scaling")
    if _v is None:
        parts.append("Y-axis scaling mode = OnceAtStop")
    elif _same(_v, "OnceAtStop"):
        parts.append("Y-axis scaling mode = OnceAtStop")
    elif _same(_v, "Manual"):
        parts.append("Y-axis scaling mode = Manual")
    elif _same(_v, "Auto"):
        parts.append("Y-axis scaling mode = Auto")
    elif _same(_v, "Updates"):
        parts.append("Y-axis scaling mode = Updates")
    else:
        parts.append("Y-axis scaling mode = " + _one(_v))
    # Number of Updates：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Updates")
    if _v in (None, ''):
        parts.append("Number of updates before scaling = 100")
    else:
        parts.append("Number of updates before scaling = " + _one(_v))

