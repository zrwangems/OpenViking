# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox HDL Support/Sinks/Spectrum_Analyzer.md
"""块描述：SpectrumAnalyzer（DSP System Toolbox HDL Support，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SpectrumAnalyzer"
TITLE = "Spectrum Analyzer"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Sinks/Spectrum_Analyzer.md",
    "Audio Toolbox/Sinks/Spectrum_Analyzer.md",
    "DSP System Toolbox/Sinks/Spectrum_Analyzer.md",
    "RF Blockset/Circuit Envelope/Utilities/Spectrum_Analyzer.md",
    "Simscape/Utilities/Spectrum_Analyzer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "显示频谱"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Spectrum Analyzer 模块（此处称为示波器）显示频域信号以及时域信号的频谱。该示波器显示频谱视图和频谱图视图。该模块算法使用滤波器组方法和 Welch 平均修正周期图法执行频谱估计。您可以自定义频谱分析仪显示，以显示您需要的数据和测量信息。有关更多详细信息，请参阅“算法”。 您可以在以 Normal 或 Accelerator 仿真模式运行的模型中使用 Spectrum Analyzer 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "要可视化的信号 scalar | vector | matrix | array"),
    ("F", "input", "频率 (Hz) column vector"),
    ("RBW", "input", "RBW 值 positive scalar"),
    ("VBW", "input", "VBW 值 positive scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Spectrum", "Spectrum", "要显示的频谱类型", "choice", "Power"),
    ("Spectrogram", "Spectrogram", "要显示的频谱图类型", "choice", "Power"),
    ("Sample Rate (Hz)", "Sample Rate (Hz)", "示波器使用的采样率", "value", "Inherited"),
    ("Offset (Hz)", "Offset (Hz)", "要应用于频率轴的偏移", "value", "0"),
    ("Num Inputs", "Num Inputs", "输入端口数", "value", "1"),
    ("Open at Simulation Start", "Open at Simulation Start", "仿真开始时自动打开示波器", "toggle", "on"),
    ("Display Precision", "Display Precision", "示波器显示中数据的精度", "value", "4"),
    ("Y-Label", "Y-Label", "y 轴标签 character", "value", None),
    ("Y-Limits", "Y-Limits", "y 轴范围", "choice", "[ −80 20 ]"),
    ("Title", "Title", "显示标题 character", "value", None),
    ("Show Grid", "Show Grid", "显示内部网格线", "toggle", "on"),
    ("Color Map", "Color Map", "频谱图颜色图", "value", "jet"),
    ("Color Limits", "Color Limits", "频谱图的颜色范围", "choice", "[ -80 20 ]"),
    ("Plot Type", "Plot Type", "绘图类型", "choice", "Line"),
    ("Font Size", "Font Size", "标签字体大小", "value", "8.5"),
    ("Background", "Background", "窗口背景", "choice", "black"),
    ("Axes", "Axes", "坐标区背景颜色", "choice", "black"),
    ("Labels", "Labels", "标签颜色", "choice", "gray"),
    ("Line", "Line", "用于线条属性设置的通道 channel names", "value", None),
    ("Visible", "Visible", "通道可见性", "toggle", "on"),
    ("Style", "Style", "线型", "choice", "-"),
    ("Width", "Width", "线宽", "choice", "1.5"),
    ("Marker", "Marker", "数据点标记", "choice", "None"),
    ("Color", "Color", "线颜色", "choice", "yellow"),
    ("Legend", "Legend", "显示或隐藏信号图例 button", "action", None),
    ("Colorbar", "Colorbar", "显示或隐藏颜色栏 button", "action", None),
    ("Layout", "Layout", "垂直或水平堆叠坐标区 vertical", "choice", "layout"),
    ("Copy to Clipboard", "Copy to Clipboard", "将显示发送到剪贴板 button", "action", None),
    ("Preserve Colors", "Preserve Colors", "复制到剪贴板时保留颜色", "toggle", "off"),
    ("Print", "Print", "打印显示 button", "action", None),
    ("Input Domain", "Input Domain", "输入信号的域", "choice", "Time"),
    ("Frequency (Hz)", "Frequency (Hz)", "频率向量", "value", "Auto"),
    ("Input Unit", "Input Unit", "频率输入的单位", "value", "dBm"),
    ("Estimation Method", "Estimation Method", "频谱估计方法 Filter", "choice", "Bank"),
    ("Resolution Method", "Resolution Method", "频率分辨率方法", "choice", "RBW"),
    ("Filter Sharpness", "Filter Sharpness", "低通滤波器的锐度", "value", "0.5"),
    ("RBW (Hz)", "RBW (Hz)", "以 Hz 为单位的分辨率带宽", "value", "Auto"),
    ("Window Length", "Window Length", "窗口长度", "value", "1024"),
    ("FFT Length", "FFT Length", "FFT 长度", "value", "Auto"),
    ("Averaging Method", "Averaging Method", "平滑方法", "choice", "VBW"),
    ("VBW (Hz)", "VBW (Hz)", "视频带宽", "value", "Auto"),
    ("Forgetting Factor", "Forgetting Factor", "加权平均法的遗忘因子", "value", "0.9"),
    ("Spectral Averages", "Spectral Averages", "频谱平均次数", "value", "1"),
    ("Frequency Span", "Frequency Span", "频率跨度模式", "choice", "Full"),
    ("Span (Hz)", "Span (Hz)", "用于计算频谱的频率跨度（Hz）", "value", "Hz 10e3"),
    ("Center Frequency (Hz)", "Center Frequency (Hz)", "频率跨度中心（Hz）", "value", "Hz 0"),
    ("Start Frequency (Hz)", "Start Frequency (Hz)", "起始频率（Hz）", "value", "Hz -5e3"),
    ("Stop Frequency (Hz)", "Stop Frequency (Hz)", "停止频率（Hz）", "value", "Hz 5e3"),
    ("Window", "Window", "加窗方法", "value", "Hann"),
    ("Attenuation (dB)", "Attenuation (dB)", "旁瓣衰减（dB）", "value", "60"),
    ("Overlap (%)", "Overlap (%)", "重叠百分比", "value", "0"),
    ("Channel", "Channel", "要获取测量的通道", "value", "1"),
    ("Data Cursors", "Data Cursors", "启用游标测量 button", "action", None),
    ("Snap to data", "Snap to data", "将游标吸附到数据", "toggle", "off"),
    ("Lock cursor spacing", "Lock cursor spacing", "锁定游标间距", "toggle", "off"),
    ("Peak Finder", "Peak Finder", "启用峰值查找器测量 button", "action", None),
    ("Num Peaks", "Num Peaks", "要显示的最大峰值数", "value", "3"),
    ("Min Height", "Min Height", "示波器检测峰值所高于的电平", "value", "-Inf"),
    ("Min Distance", "Min Distance", "相邻峰值之间的最小采样数", "value", "1"),
    ("Threshold", "Threshold", "峰值高度与其相邻样本之间的最小差", "value", "0"),
    ("Label Peaks", "Label Peaks", "标记峰值 button", "action", None),
    ("Distortion", "Distortion", "启用失真测量 button", "action", None),
    ("Distortion Type", "Distortion Type", "要显示的测量类型", "choice", "Harmonic"),
    ("Num Harmonics", "Num Harmonics", "要测量的谐波数", "value", "6"),
    ("Label Harmonics", "Label Harmonics", "标记谐波", "toggle", "off"),
    ("Label Frequencies", "Label Frequencies", "标记频率", "toggle", "off"),
    ("Phase Noise", "Phase Noise", "启用相位噪声测量 button", "action", None),
    ("Frequency Offsets (Hz)", "Frequency Offsets (Hz)", "频率偏移（Hz）", "value", "[ 10 100 1000 ]"),
    ("Plot Target Phase Noise", "Plot Target Phase Noise", "绘制目标相位噪声分布的选项", "toggle", "off"),
    ("Target Phase Noise (dBc/Hz)", "Target Phase Noise (dBc/Hz)", "目标相位噪声分布，单位为 dBc/Hz", "value", "[ -300 -300 -300 ]"),
    ("Label Phase Noise", "Label Phase Noise", "在图上标注测得相位噪声的选项", "toggle", "off"),
    ("Two-Sided Spectrum", "Two-Sided Spectrum", "启用双边频谱视图", "toggle", "on"),
    ("Normal Trace", "Normal Trace", "普通轨迹视图", "toggle", "on"),
    ("Max-Hold Trace", "Max-Hold Trace", "最大保持轨迹视图", "toggle", "off"),
    ("Min-Hold Trace", "Min-Hold Trace", "最小保持轨迹视图", "toggle", "off"),
    ("Frequency Scale", "Frequency Scale", "频率轴刻度", "choice", "Linear"),
    ("Reference load (Ω)", "Reference load (Ω)", "参考负载，单位为", "value", "Ω 1"),
    ("Spectrum Unit", "Spectrum Unit", "频谱的单位", "value", "dBm"),
    ("Full Scale", "Full Scale", "dBFS 单位的满量程", "value", "Auto"),
    ("Time Resolution (s)", "Time Resolution (s)", "时间分辨率，单位为秒", "value", "Auto"),
    ("Time Span (s)", "Time Span (s)", "时间跨度，单位为秒", "value", "Auto"),
    ("Upper Mask", "Upper Mask", "启用上限频谱模板 button", "action", None),
    ("Lower Mask", "Lower Mask", "启用下限频谱模板 button", "action", None),
    ("Upper Limits", "Upper Limits", "上限频谱模板的限值", "value", "Inf"),
    ("Lower Limits", "Lower Limits", "下限频谱模板的限值", "value", "-Inf"),
    ("Reference Level (dBr)", "Reference Level (dBr)", "掩模功率值的参考电平", "value", "0"),
    ("Frequency Offset (Hz)", "Frequency Offset (Hz)", "频率偏移，单位为", "value", "Hz 0"),
    ("Channel Measurements", "Channel Measurements", "启用通道测量 button", "action", None),
    ("Type", "Type", "要显示的测量数据类型 Occupied", "choice", "BW"),
    ("Occupied BW (%)", "Occupied BW (%)", "用于计算占用带宽的功率百分比", "value", "99"),
    ("Num Pairs", "Num Pairs", "相邻通道对的数量", "value", "2"),
    ("Offsets (Hz)", "Offsets (Hz)", "ACPR 偏移，单位为 Hz", "value", "[2000 3500]"),
    ("Adjacent BW (Hz)", "Adjacent BW (Hz)", "相邻通道带宽，单位为", "value", "Hz 1000"),
    ("Filter Shape", "Filter Shape", "滤波器形状", "choice", "None"),
    ("Roll-off Factor", "Roll-off Factor", "滚降因子", "value", "0.5"),
    ("BT Product", "BT Product", "BT 乘积", "value", "0.5"),
    ("Channel Names", "Channel Names", "输入通道名称", "value", "[]"),
    ("Maximize Axes", "Maximize Axes", "最大化绘图大小", "choice", "Auto"),
    ("Axes Scaling", "Axes Scaling", "Y 轴缩放模式", "choice", "OnceAtStop"),
    ("Number of Updates", "Number of Updates", "缩放前的更新次数", "value", "100"),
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
        parts.append("要显示的频谱类型 = Power")
    elif _same(_v, "Power"):
        parts.append("要显示的频谱类型 = Power")
    elif _same(_v, "Power Density"):
        parts.append("要显示的频谱类型 = Power Density")
    elif _same(_v, "RMS"):
        parts.append("要显示的频谱类型 = RMS")
    else:
        parts.append("要显示的频谱类型 = " + _one(_v))
    # Spectrogram：选择量，按文档取值分支
    _v = _get(values, "Spectrogram")
    if _v is None:
        parts.append("要显示的频谱图类型 = Power")
    elif _same(_v, "Power"):
        parts.append("要显示的频谱图类型 = Power")
    elif _same(_v, "Power Density"):
        parts.append("要显示的频谱图类型 = Power Density")
    elif _same(_v, "RMS"):
        parts.append("要显示的频谱图类型 = RMS")
    else:
        parts.append("要显示的频谱图类型 = " + _one(_v))
    # Sample Rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Rate (Hz)")
    if _v in (None, ''):
        parts.append("示波器使用的采样率 = (Hz) Inherited")
    else:
        parts.append("示波器使用的采样率 = " + _one(_v))
    # Offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset (Hz)")
    if _v in (None, ''):
        parts.append("要应用于频率轴的偏移 = 0")
    else:
        parts.append("要应用于频率轴的偏移 = " + _one(_v))
    # Num Inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Inputs")
    if _v in (None, ''):
        parts.append("输入端口数 = 1")
    else:
        parts.append("输入端口数 = " + _one(_v))
    # Open at Simulation Start：开关量，if/else 分支
    _v = _get(values, "Open at Simulation Start")
    if _v is None:
        parts.append("仿真开始时自动打开示波器 = 开")
    elif _on(_v):
        parts.append("仿真开始时自动打开示波器 = 开")
    else:
        parts.append("仿真开始时自动打开示波器 = 关")
    # Display Precision：要填值或数据，取实例值或占位符
    _v = _get(values, "Display Precision")
    if _v in (None, ''):
        parts.append("示波器显示中数据的精度 = 4")
    else:
        parts.append("示波器显示中数据的精度 = " + _one(_v))
    # Y-Label：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-Label")
    if _v not in (None, ''):
        parts.append("y 轴标签 character = " + _one(_v))
    # Y-Limits：选择量，按文档取值分支
    _v = _get(values, "Y-Limits")
    if _v is None:
        parts.append("y 轴范围 = [ −80 20 ]")
    elif _same(_v, "[ −80 20 ]"):
        parts.append("y 轴范围 = [ −80 20 ]")
    elif _same(_v, "[ ymin ymax ]"):
        parts.append("y 轴范围 = [ ymin ymax ]")
    else:
        parts.append("y 轴范围 = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v not in (None, ''):
        parts.append("显示标题 character = " + _one(_v))
    # Show Grid：开关量，if/else 分支
    _v = _get(values, "Show Grid")
    if _v is None:
        parts.append("显示内部网格线 = 开")
    elif _on(_v):
        parts.append("显示内部网格线 = 开")
    else:
        parts.append("显示内部网格线 = 关")
    # Color Map：要填值或数据，取实例值或占位符
    _v = _get(values, "Color Map")
    if _v in (None, ''):
        parts.append("频谱图颜色图 = jet")
    else:
        parts.append("频谱图颜色图 = " + _one(_v))
    # Color Limits：选择量，按文档取值分支
    _v = _get(values, "Color Limits")
    if _v is None:
        parts.append("频谱图的颜色范围 = [ -80 20 ]")
    elif _same(_v, "[ -80 20 ]"):
        parts.append("频谱图的颜色范围 = [ -80 20 ]")
    elif _same(_v, "[ colorMin colorMax ]"):
        parts.append("频谱图的颜色范围 = [ colorMin colorMax ]")
    else:
        parts.append("频谱图的颜色范围 = " + _one(_v))
    # Plot Type：选择量，按文档取值分支
    _v = _get(values, "Plot Type")
    if _v is None:
        parts.append("绘图类型 = Line")
    elif _same(_v, "Line"):
        parts.append("绘图类型 = Line")
    elif _same(_v, "Stem"):
        parts.append("绘图类型 = Stem")
    else:
        parts.append("绘图类型 = " + _one(_v))
    # Font Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Font Size")
    if _v in (None, ''):
        parts.append("标签字体大小 = 8.5")
    else:
        parts.append("标签字体大小 = " + _one(_v))
    # Background：选择量，按文档取值分支
    _v = _get(values, "Background")
    if _v is None:
        parts.append("窗口背景 = black")
    elif _same(_v, "black"):
        parts.append("窗口背景 = black")
    elif _same(_v, "color picker"):
        parts.append("窗口背景 = color picker")
    else:
        parts.append("窗口背景 = " + _one(_v))
    # Axes：选择量，按文档取值分支
    _v = _get(values, "Axes")
    if _v is None:
        parts.append("坐标区背景颜色 = black")
    elif _same(_v, "black"):
        parts.append("坐标区背景颜色 = black")
    elif _same(_v, "color picker"):
        parts.append("坐标区背景颜色 = color picker")
    else:
        parts.append("坐标区背景颜色 = " + _one(_v))
    # Labels：选择量，按文档取值分支
    _v = _get(values, "Labels")
    if _v is None:
        parts.append("标签颜色 = gray")
    elif _same(_v, "gray"):
        parts.append("标签颜色 = gray")
    elif _same(_v, "color picker"):
        parts.append("标签颜色 = color picker")
    else:
        parts.append("标签颜色 = " + _one(_v))
    # Line：要填值或数据，取实例值或占位符
    _v = _get(values, "Line")
    if _v not in (None, ''):
        parts.append("用于线条属性设置的通道 channel names = " + _one(_v))
    # Visible：开关量，if/else 分支
    _v = _get(values, "Visible")
    if _v is None:
        parts.append("通道可见性 = 开")
    elif _on(_v):
        parts.append("通道可见性 = 开")
    else:
        parts.append("通道可见性 = 关")
    # Style：选择量，按文档取值分支
    _v = _get(values, "Style")
    if _v is None:
        parts.append("线型 = -")
    elif _same(_v, "-"):
        parts.append("线型 = -")
    elif _same(_v, ":"):
        parts.append("线型 = :")
    elif _same(_v, "-."):
        parts.append("线型 = -.")
    elif _same(_v, "--"):
        parts.append("线型 = --")
    elif _same(_v, "None"):
        parts.append("线型 = None")
    else:
        parts.append("线型 = " + _one(_v))
    # Width：选择量，按文档取值分支
    _v = _get(values, "Width")
    if _v is None:
        parts.append("线宽 = 1.5")
    elif _same(_v, "1.5"):
        parts.append("线宽 = 1.5")
    elif _same(_v, "0.5"):
        parts.append("线宽 = 0.5")
    elif _same(_v, "1"):
        parts.append("线宽 = 1")
    elif _same(_v, "2"):
        parts.append("线宽 = 2")
    else:
        parts.append("线宽 = " + _one(_v))
    # Marker：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("数据点标记 = None")
    elif _same(_v, "None"):
        parts.append("数据点标记 = None")
    elif _same(_v, "+"):
        parts.append("数据点标记 = +")
    elif _same(_v, "x"):
        parts.append("数据点标记 = x")
    else:
        parts.append("数据点标记 = " + _one(_v))
    # Color：选择量，按文档取值分支
    _v = _get(values, "Color")
    if _v is None:
        parts.append("线颜色 = yellow")
    elif _same(_v, "yellow"):
        parts.append("线颜色 = yellow")
    elif _same(_v, "color picker"):
        parts.append("线颜色 = color picker")
    else:
        parts.append("线颜色 = " + _one(_v))
    # Legend：按钮型，只有帮助说明
    parts.append("显示或隐藏信号图例")
    # Colorbar：按钮型，只有帮助说明
    parts.append("显示或隐藏颜色栏")
    # Layout：选择量，按文档取值分支
    _v = _get(values, "Layout")
    if _v is None:
        parts.append("垂直或水平堆叠坐标区 vertical = layout")
    elif _same(_v, "layout"):
        parts.append("垂直或水平堆叠坐标区 vertical = layout")
    elif _same(_v, "horizontal layout"):
        parts.append("垂直或水平堆叠坐标区 vertical = horizontal layout")
    else:
        parts.append("垂直或水平堆叠坐标区 vertical = " + _one(_v))
    # Copy to Clipboard：按钮型，只有帮助说明
    parts.append("将显示发送到剪贴板")
    # Preserve Colors：开关量，if/else 分支
    _v = _get(values, "Preserve Colors")
    if _v is None:
        parts.append("复制到剪贴板时保留颜色 = 关")
    elif _on(_v):
        parts.append("复制到剪贴板时保留颜色 = 开")
    else:
        parts.append("复制到剪贴板时保留颜色 = 关")
    # Print：按钮型，只有帮助说明
    parts.append("打印显示")
    # Input Domain：选择量，按文档取值分支
    _v = _get(values, "Input Domain")
    if _v is None:
        parts.append("输入信号的域 = Time")
    elif _same(_v, "Time"):
        parts.append("输入信号的域 = Time")
    elif _same(_v, "Frequency"):
        parts.append("输入信号的域 = Frequency")
    else:
        parts.append("输入信号的域 = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("频率向量 = Auto")
    else:
        parts.append("频率向量 = " + _one(_v))
    # Input Unit：要填值或数据，取实例值或占位符
    _v = _get(values, "Input Unit")
    if _v in (None, ''):
        parts.append("频率输入的单位 = dBm")
    else:
        parts.append("频率输入的单位 = " + _one(_v))
    # Estimation Method：选择量，按文档取值分支
    _v = _get(values, "Estimation Method")
    if _v is None:
        parts.append("频谱估计方法 Filter = Bank")
    elif _same(_v, "Bank"):
        parts.append("频谱估计方法 Filter = Bank")
    elif _same(_v, "Welch"):
        parts.append("频谱估计方法 Filter = Welch")
    else:
        parts.append("频谱估计方法 Filter = " + _one(_v))
    # Resolution Method：选择量，按文档取值分支
    _v = _get(values, "Resolution Method")
    if _v is None:
        parts.append("频率分辨率方法 = RBW")
    elif _same(_v, "RBW"):
        parts.append("频率分辨率方法 = RBW")
    elif _same(_v, "Number of frequency bands"):
        parts.append("频率分辨率方法 = Number of frequency bands")
    elif _same(_v, "Window length"):
        parts.append("频率分辨率方法 = Window length")
    else:
        parts.append("频率分辨率方法 = " + _one(_v))
    # Filter Sharpness：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter Sharpness")
    if _v in (None, ''):
        parts.append("低通滤波器的锐度 = 0.5")
    else:
        parts.append("低通滤波器的锐度 = " + _one(_v))
    # RBW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "RBW (Hz)")
    if _v in (None, ''):
        parts.append("以 Hz 为单位的分辨率带宽 = Auto")
    else:
        parts.append("以 Hz 为单位的分辨率带宽 = " + _one(_v))
    # Window Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window Length")
    if _v in (None, ''):
        parts.append("窗口长度 = 1024")
    else:
        parts.append("窗口长度 = " + _one(_v))
    # FFT Length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT Length")
    if _v in (None, ''):
        parts.append("FFT 长度 = Auto")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Averaging Method：选择量，按文档取值分支
    _v = _get(values, "Averaging Method")
    if _v is None:
        parts.append("平滑方法 = VBW")
    elif _same(_v, "VBW"):
        parts.append("平滑方法 = VBW")
    elif _same(_v, "Exponential"):
        parts.append("平滑方法 = Exponential")
    elif _same(_v, "Running"):
        parts.append("平滑方法 = Running")
    else:
        parts.append("平滑方法 = " + _one(_v))
    # VBW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "VBW (Hz)")
    if _v in (None, ''):
        parts.append("视频带宽 = Auto")
    else:
        parts.append("视频带宽 = " + _one(_v))
    # Forgetting Factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting Factor")
    if _v in (None, ''):
        parts.append("加权平均法的遗忘因子 = 0.9")
    else:
        parts.append("加权平均法的遗忘因子 = " + _one(_v))
    # Spectral Averages：要填值或数据，取实例值或占位符
    _v = _get(values, "Spectral Averages")
    if _v in (None, ''):
        parts.append("频谱平均次数 = 1")
    else:
        parts.append("频谱平均次数 = " + _one(_v))
    # Frequency Span：选择量，按文档取值分支
    _v = _get(values, "Frequency Span")
    if _v is None:
        parts.append("频率跨度模式 = Full")
    elif _same(_v, "Full"):
        parts.append("频率跨度模式 = Full")
    elif _same(_v, "Span and Center Frequency"):
        parts.append("频率跨度模式 = Span and Center Frequency")
    elif _same(_v, "Start and Stop Frequencies"):
        parts.append("频率跨度模式 = Start and Stop Frequencies")
    else:
        parts.append("频率跨度模式 = " + _one(_v))
    # Span (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Span (Hz)")
    if _v in (None, ''):
        parts.append("用于计算频谱的频率跨度（Hz） = 10e3")
    else:
        parts.append("用于计算频谱的频率跨度（Hz） = " + _one(_v))
    # Center Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Center Frequency (Hz)")
    if _v in (None, ''):
        parts.append("频率跨度中心（Hz） = 0")
    else:
        parts.append("频率跨度中心（Hz） = " + _one(_v))
    # Start Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start Frequency (Hz)")
    if _v in (None, ''):
        parts.append("起始频率（Hz） = -5e3")
    else:
        parts.append("起始频率（Hz） = " + _one(_v))
    # Stop Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stop Frequency (Hz)")
    if _v in (None, ''):
        parts.append("停止频率（Hz） = 5e3")
    else:
        parts.append("停止频率（Hz） = " + _one(_v))
    # Window：要填值或数据，取实例值或占位符
    _v = _get(values, "Window")
    if _v in (None, ''):
        parts.append("加窗方法 = Hann")
    else:
        parts.append("加窗方法 = " + _one(_v))
    # Attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Attenuation (dB)")
    if _v in (None, ''):
        parts.append("旁瓣衰减（dB） = 60")
    else:
        parts.append("旁瓣衰减（dB） = " + _one(_v))
    # Overlap (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap (%)")
    if _v in (None, ''):
        parts.append("重叠百分比 = 0")
    else:
        parts.append("重叠百分比 = " + _one(_v))
    # Channel：要填值或数据，取实例值或占位符
    _v = _get(values, "Channel")
    if _v in (None, ''):
        parts.append("要获取测量的通道 = 1")
    else:
        parts.append("要获取测量的通道 = " + _one(_v))
    # Data Cursors：按钮型，只有帮助说明
    parts.append("启用游标测量")
    # Snap to data：开关量，if/else 分支
    _v = _get(values, "Snap to data")
    if _v is None:
        parts.append("将游标吸附到数据 = 关")
    elif _on(_v):
        parts.append("将游标吸附到数据 = 开")
    else:
        parts.append("将游标吸附到数据 = 关")
    # Lock cursor spacing：开关量，if/else 分支
    _v = _get(values, "Lock cursor spacing")
    if _v is None:
        parts.append("锁定游标间距 = 关")
    elif _on(_v):
        parts.append("锁定游标间距 = 开")
    else:
        parts.append("锁定游标间距 = 关")
    # Peak Finder：按钮型，只有帮助说明
    parts.append("启用峰值查找器测量")
    # Num Peaks：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Peaks")
    if _v in (None, ''):
        parts.append("要显示的最大峰值数 = 3")
    else:
        parts.append("要显示的最大峰值数 = " + _one(_v))
    # Min Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Min Height")
    if _v in (None, ''):
        parts.append("示波器检测峰值所高于的电平 = -Inf")
    else:
        parts.append("示波器检测峰值所高于的电平 = " + _one(_v))
    # Min Distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Min Distance")
    if _v in (None, ''):
        parts.append("相邻峰值之间的最小采样数 = 1")
    else:
        parts.append("相邻峰值之间的最小采样数 = " + _one(_v))
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("峰值高度与其相邻样本之间的最小差 = 0")
    else:
        parts.append("峰值高度与其相邻样本之间的最小差 = " + _one(_v))
    # Label Peaks：按钮型，只有帮助说明
    parts.append("标记峰值")
    # Distortion：按钮型，只有帮助说明
    parts.append("启用失真测量")
    # Distortion Type：选择量，按文档取值分支
    _v = _get(values, "Distortion Type")
    if _v is None:
        parts.append("要显示的测量类型 = Harmonic")
    elif _same(_v, "Harmonic"):
        parts.append("要显示的测量类型 = Harmonic")
    elif _same(_v, "Intermodulation"):
        parts.append("要显示的测量类型 = Intermodulation")
    else:
        parts.append("要显示的测量类型 = " + _one(_v))
    # Num Harmonics：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Harmonics")
    if _v in (None, ''):
        parts.append("要测量的谐波数 = 6")
    else:
        parts.append("要测量的谐波数 = " + _one(_v))
    # Label Harmonics：开关量，if/else 分支
    _v = _get(values, "Label Harmonics")
    if _v is None:
        parts.append("标记谐波 = 关")
    elif _on(_v):
        parts.append("标记谐波 = 开")
    else:
        parts.append("标记谐波 = 关")
    # Label Frequencies：开关量，if/else 分支
    _v = _get(values, "Label Frequencies")
    if _v is None:
        parts.append("标记频率 = 关")
    elif _on(_v):
        parts.append("标记频率 = 开")
    else:
        parts.append("标记频率 = 关")
    # Phase Noise：按钮型，只有帮助说明
    parts.append("启用相位噪声测量")
    # Frequency Offsets (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency Offsets (Hz)")
    if _v in (None, ''):
        parts.append("频率偏移（Hz） = [ 10 100 1000 ]")
    else:
        parts.append("频率偏移（Hz） = " + _one(_v))
    # Plot Target Phase Noise：开关量，if/else 分支
    _v = _get(values, "Plot Target Phase Noise")
    if _v is None:
        parts.append("绘制目标相位噪声分布的选项 = 关")
    elif _on(_v):
        parts.append("绘制目标相位噪声分布的选项 = 开")
    else:
        parts.append("绘制目标相位噪声分布的选项 = 关")
    # Target Phase Noise (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target Phase Noise (dBc/Hz)")
    if _v in (None, ''):
        parts.append("目标相位噪声分布，单位为 dBc/Hz = [ -300 -300 -300 ]")
    else:
        parts.append("目标相位噪声分布，单位为 dBc/Hz = " + _one(_v))
    # Label Phase Noise：开关量，if/else 分支
    _v = _get(values, "Label Phase Noise")
    if _v is None:
        parts.append("在图上标注测得相位噪声的选项 = 关")
    elif _on(_v):
        parts.append("在图上标注测得相位噪声的选项 = 开")
    else:
        parts.append("在图上标注测得相位噪声的选项 = 关")
    # Two-Sided Spectrum：开关量，if/else 分支
    _v = _get(values, "Two-Sided Spectrum")
    if _v is None:
        parts.append("启用双边频谱视图 = 开")
    elif _on(_v):
        parts.append("启用双边频谱视图 = 开")
    else:
        parts.append("启用双边频谱视图 = 关")
    # Normal Trace：开关量，if/else 分支
    _v = _get(values, "Normal Trace")
    if _v is None:
        parts.append("普通轨迹视图 = 开")
    elif _on(_v):
        parts.append("普通轨迹视图 = 开")
    else:
        parts.append("普通轨迹视图 = 关")
    # Max-Hold Trace：开关量，if/else 分支
    _v = _get(values, "Max-Hold Trace")
    if _v is None:
        parts.append("最大保持轨迹视图 = 关")
    elif _on(_v):
        parts.append("最大保持轨迹视图 = 开")
    else:
        parts.append("最大保持轨迹视图 = 关")
    # Min-Hold Trace：开关量，if/else 分支
    _v = _get(values, "Min-Hold Trace")
    if _v is None:
        parts.append("最小保持轨迹视图 = 关")
    elif _on(_v):
        parts.append("最小保持轨迹视图 = 开")
    else:
        parts.append("最小保持轨迹视图 = 关")
    # Frequency Scale：选择量，按文档取值分支
    _v = _get(values, "Frequency Scale")
    if _v is None:
        parts.append("频率轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("频率轴刻度 = Linear")
    elif _same(_v, "Log"):
        parts.append("频率轴刻度 = Log")
    else:
        parts.append("频率轴刻度 = " + _one(_v))
    # Reference load (Ω)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference load (Ω)")
    if _v in (None, ''):
        parts.append("参考负载，单位为 = Ω 1")
    else:
        parts.append("参考负载，单位为 = " + _one(_v))
    # Spectrum Unit：要填值或数据，取实例值或占位符
    _v = _get(values, "Spectrum Unit")
    if _v in (None, ''):
        parts.append("频谱的单位 = dBm")
    else:
        parts.append("频谱的单位 = " + _one(_v))
    # Full Scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Full Scale")
    if _v in (None, ''):
        parts.append("dBFS 单位的满量程 = Auto")
    else:
        parts.append("dBFS 单位的满量程 = " + _one(_v))
    # Time Resolution (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Resolution (s)")
    if _v in (None, ''):
        parts.append("时间分辨率，单位为秒 = Auto")
    else:
        parts.append("时间分辨率，单位为秒 = " + _one(_v))
    # Time Span (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Span (s)")
    if _v in (None, ''):
        parts.append("时间跨度，单位为秒 = Auto")
    else:
        parts.append("时间跨度，单位为秒 = " + _one(_v))
    # Upper Mask：按钮型，只有帮助说明
    parts.append("启用上限频谱模板")
    # Lower Mask：按钮型，只有帮助说明
    parts.append("启用下限频谱模板")
    # Upper Limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper Limits")
    if _v in (None, ''):
        parts.append("上限频谱模板的限值 = Inf")
    else:
        parts.append("上限频谱模板的限值 = " + _one(_v))
    # Lower Limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower Limits")
    if _v in (None, ''):
        parts.append("下限频谱模板的限值 = -Inf")
    else:
        parts.append("下限频谱模板的限值 = " + _one(_v))
    # Reference Level (dBr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference Level (dBr)")
    if _v in (None, ''):
        parts.append("掩模功率值的参考电平 = 0")
    else:
        parts.append("掩模功率值的参考电平 = " + _one(_v))
    # Frequency Offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency Offset (Hz)")
    if _v in (None, ''):
        parts.append("频率偏移，单位为 = Hz 0")
    else:
        parts.append("频率偏移，单位为 = " + _one(_v))
    # Channel Measurements：按钮型，只有帮助说明
    parts.append("启用通道测量")
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("要显示的测量数据类型 Occupied = BW")
    elif _same(_v, "BW"):
        parts.append("要显示的测量数据类型 Occupied = BW")
    elif _same(_v, "ACPR"):
        parts.append("要显示的测量数据类型 Occupied = ACPR")
    else:
        parts.append("要显示的测量数据类型 Occupied = " + _one(_v))
    # Occupied BW (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Occupied BW (%)")
    if _v in (None, ''):
        parts.append("用于计算占用带宽的功率百分比 = 99")
    else:
        parts.append("用于计算占用带宽的功率百分比 = " + _one(_v))
    # Num Pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Pairs")
    if _v in (None, ''):
        parts.append("相邻通道对的数量 = 2")
    else:
        parts.append("相邻通道对的数量 = " + _one(_v))
    # Offsets (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Offsets (Hz)")
    if _v in (None, ''):
        parts.append("ACPR 偏移，单位为 Hz = [2000 3500]")
    else:
        parts.append("ACPR 偏移，单位为 Hz = " + _one(_v))
    # Adjacent BW (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Adjacent BW (Hz)")
    if _v in (None, ''):
        parts.append("相邻通道带宽，单位为 = Hz 1000")
    else:
        parts.append("相邻通道带宽，单位为 = " + _one(_v))
    # Filter Shape：选择量，按文档取值分支
    _v = _get(values, "Filter Shape")
    if _v is None:
        parts.append("滤波器形状 = None")
    elif _same(_v, "None"):
        parts.append("滤波器形状 = None")
    elif _same(_v, "RRC"):
        parts.append("滤波器形状 = RRC")
    elif _same(_v, "Gaussian"):
        parts.append("滤波器形状 = Gaussian")
    else:
        parts.append("滤波器形状 = " + _one(_v))
    # Roll-off Factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll-off Factor")
    if _v in (None, ''):
        parts.append("滚降因子 = 0.5")
    else:
        parts.append("滚降因子 = " + _one(_v))
    # BT Product：要填值或数据，取实例值或占位符
    _v = _get(values, "BT Product")
    if _v in (None, ''):
        parts.append("BT 乘积 = 0.5")
    else:
        parts.append("BT 乘积 = " + _one(_v))
    # Channel Names：要填值或数据，取实例值或占位符
    _v = _get(values, "Channel Names")
    if _v in (None, ''):
        parts.append("输入通道名称 = []")
    else:
        parts.append("输入通道名称 = " + _one(_v))
    # Maximize Axes：选择量，按文档取值分支
    _v = _get(values, "Maximize Axes")
    if _v is None:
        parts.append("最大化绘图大小 = Auto")
    elif _same(_v, "Auto"):
        parts.append("最大化绘图大小 = Auto")
    elif _same(_v, "Off"):
        parts.append("最大化绘图大小 = Off")
    elif _same(_v, "On"):
        parts.append("最大化绘图大小 = On")
    else:
        parts.append("最大化绘图大小 = " + _one(_v))
    # Axes Scaling：选择量，按文档取值分支
    _v = _get(values, "Axes Scaling")
    if _v is None:
        parts.append("Y 轴缩放模式 = OnceAtStop")
    elif _same(_v, "OnceAtStop"):
        parts.append("Y 轴缩放模式 = OnceAtStop")
    elif _same(_v, "Manual"):
        parts.append("Y 轴缩放模式 = Manual")
    elif _same(_v, "Auto"):
        parts.append("Y 轴缩放模式 = Auto")
    elif _same(_v, "Updates"):
        parts.append("Y 轴缩放模式 = Updates")
    else:
        parts.append("Y 轴缩放模式 = " + _one(_v))
    # Number of Updates：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Updates")
    if _v in (None, ''):
        parts.append("缩放前的更新次数 = 100")
    else:
        parts.append("缩放前的更新次数 = " + _one(_v))

