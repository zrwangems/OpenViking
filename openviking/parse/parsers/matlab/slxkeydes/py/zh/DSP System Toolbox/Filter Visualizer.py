# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Sinks/Filter_Visualizer.md
"""块描述：Filter Visualizer（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Filter Visualizer"
TITLE = "Filter Visualizer"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Sinks/Filter_Visualizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "显示时变数字滤波器的幅值和相位响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Filter Visualizer 模块显示时变数字滤波器或时变滤波器系数的幅值响应和相位响应。使用此可视化工具，一次最多可可视化 20 个滤波器的频率响应。 您可以使用该可视化工具配置绘图设置、查找峰值、启用光标测量，甚至将示波器显示复制到剪贴板。有关详细信息，请参阅 Configure Filter Visualizer。要以编程方式访问滤波器可视化工具，请使用 dsp.DynamicFilterVisualizer 对象。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Num", "input", "分子系数 column vector | row vector | L -by-3 matrix | L -by-5 matrix"),
    ("Den", "input", "分母系数 column vector | row vector | L -by-3 matrix | L -by-5 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Num Filters", "Num Filters", "要显示的滤波器数量", "value", "1"),
    ("Filter Type", "Filter Type", "滤波器响应类型", "choice", "FIR"),
    ("Legend", "Legend", "显示信号图例", "toggle", "off"),
    ("Magnitude Phase", "Magnitude Phase", "绘制滤波器的幅值响应和相位响应 button", "action", None),
    ("FFT Length", "FFT Length", "FFT 长度", "value", "2048"),
    ("Normalized Frequency", "Normalized Frequency", "以归一化单位显示频率响应", "toggle", "on"),
    ("Sample Rate (Hz)", "Sample Rate (Hz)", "采样率", "value", "Hz 44100"),
    ("Range", "Range", "频率范围", "value", "[0,1]"),
    ("Display Unit", "Display Unit", "幅值单位 Magnitude", "choice", "(dB)"),
    ("Display Precision", "Display Precision", "示波器显示中数据的精度", "value", "4"),
    ("Title", "Title", "显示标题 character", "value", None),
    ("X-Scale", "X-Scale", "频率轴刻度", "choice", "Linear"),
    ("Y-Limits", "Y-Limits", "y 轴范围", "choice", "[ −25 25 ]"),
    ("Show Grid", "Show Grid", "显示内部网格线", "toggle", "on"),
    ("Plot Type", "Plot Type", "绘图类型", "choice", "Line"),
    ("Font Size", "Font Size", "标签字体大小", "value", "8.5"),
    ("Background", "Background", "窗口背景", "choice", "black"),
    ("Axes", "Axes", "坐标区背景颜色", "choice", "black"),
    ("Labels", "Labels", "标签颜色", "choice", "gray"),
    ("Line", "Line", "用于线属性设置的滤波器 filter names", "value", None),
    ("Visible", "Visible", "滤波器可见性", "toggle", "on"),
    ("Style", "Style", "线型", "choice", "-"),
    ("Width", "Width", "线宽", "choice", "1.5"),
    ("Marker", "Marker", "数据点标记", "choice", "None"),
    ("Color", "Color", "线颜色", "choice", "yellow"),
    ("Copy to Clipboard", "Copy to Clipboard", "将显示发送到剪贴板 button", "action", None),
    ("Preserve Colors", "Preserve Colors", "复制到剪贴板时保留颜色", "toggle", "off"),
    ("Print", "Print", "打印显示 button", "action", None),
    ("Channel", "Channel", "要为其获取测量的滤波器", "choice", "Filter"),
    ("Data Cursors", "Data Cursors", "启用游标测量 button", "action", None),
    ("Snap to data", "Snap to data", "将游标吸附到数据", "toggle", "off"),
    ("Lock cursor spacing", "Lock cursor spacing", "锁定游标间距", "toggle", "off"),
    ("Peak Finder", "Peak Finder", "启用峰值查找器测量 button", "action", None),
    ("Num Peaks", "Num Peaks", "要显示的最大峰值数", "value", "3"),
    ("Min Height", "Min Height", "示波器检测峰值所高于的电平", "value", "-Inf"),
    ("Min Distance", "Min Distance", "相邻峰值之间的最小采样数", "value", "1"),
    ("Threshold", "Threshold", "峰值与其相邻样本之间的最小高度差", "value", "0"),
    ("Label Peaks", "Label Peaks", "标记峰值 button", "action", None),
    ("Filter Names", "Filter Names", "输入滤波器名称", "value", "[]"),
    ("Maximize Axes", "Maximize Axes", "最大化绘图大小", "choice", "Auto"),
    ("Axes Scaling", "Axes Scaling", "Y 轴缩放模式", "choice", "Auto"),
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
    # Num Filters：要填值或数据，取实例值或占位符
    _v = _get(values, "Num Filters")
    if _v in (None, ''):
        parts.append("要显示的滤波器数量 = 1")
    else:
        parts.append("要显示的滤波器数量 = " + _one(_v))
    # Filter Type：选择量，按文档取值分支
    _v = _get(values, "Filter Type")
    if _v is None:
        parts.append("滤波器响应类型 = FIR")
    elif _same(_v, "FIR"):
        parts.append("滤波器响应类型 = FIR")
    elif _same(_v, "IIR"):
        parts.append("滤波器响应类型 = IIR")
    else:
        parts.append("滤波器响应类型 = " + _one(_v))
    # Legend：开关量，if/else 分支
    _v = _get(values, "Legend")
    if _v is None:
        parts.append("显示信号图例 = 关")
    elif _on(_v):
        parts.append("显示信号图例 = 开")
    else:
        parts.append("显示信号图例 = 关")
    # Magnitude Phase：按钮型，只有帮助说明
    parts.append("绘制滤波器的幅值响应和相位响应")
    # FFT Length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT Length")
    if _v in (None, ''):
        parts.append("FFT 长度 = 2048")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Normalized Frequency：开关量，if/else 分支
    _v = _get(values, "Normalized Frequency")
    if _v is None:
        parts.append("以归一化单位显示频率响应 = 开")
    elif _on(_v):
        parts.append("以归一化单位显示频率响应 = 开")
    else:
        parts.append("以归一化单位显示频率响应 = 关")
    # Sample Rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Rate (Hz)")
    if _v in (None, ''):
        parts.append("采样率 = (Hz) 44100")
    else:
        parts.append("采样率 = " + _one(_v))
    # Range：要填值或数据，取实例值或占位符
    _v = _get(values, "Range")
    if _v in (None, ''):
        parts.append("频率范围 = [0,1]")
    else:
        parts.append("频率范围 = " + _one(_v))
    # Display Unit：选择量，按文档取值分支
    _v = _get(values, "Display Unit")
    if _v is None:
        parts.append("幅值单位 Magnitude = (dB)")
    elif _same(_v, "(dB)"):
        parts.append("幅值单位 Magnitude = (dB)")
    elif _same(_v, "Magnitude"):
        parts.append("幅值单位 Magnitude = Magnitude")
    elif _same(_v, "Magnitude squared"):
        parts.append("幅值单位 Magnitude = Magnitude squared")
    else:
        parts.append("幅值单位 Magnitude = " + _one(_v))
    # Display Precision：要填值或数据，取实例值或占位符
    _v = _get(values, "Display Precision")
    if _v in (None, ''):
        parts.append("示波器显示中数据的精度 = 4")
    else:
        parts.append("示波器显示中数据的精度 = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v not in (None, ''):
        parts.append("显示标题 character = " + _one(_v))
    # X-Scale：选择量，按文档取值分支
    _v = _get(values, "X-Scale")
    if _v is None:
        parts.append("频率轴刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("频率轴刻度 = Linear")
    elif _same(_v, "Log"):
        parts.append("频率轴刻度 = Log")
    else:
        parts.append("频率轴刻度 = " + _one(_v))
    # Y-Limits：选择量，按文档取值分支
    _v = _get(values, "Y-Limits")
    if _v is None:
        parts.append("y 轴范围 = [ −25 25 ]")
    elif _same(_v, "[ −25 25 ]"):
        parts.append("y 轴范围 = [ −25 25 ]")
    elif _same(_v, "[ ymin ymax ]"):
        parts.append("y 轴范围 = [ ymin ymax ]")
    else:
        parts.append("y 轴范围 = " + _one(_v))
    # Show Grid：开关量，if/else 分支
    _v = _get(values, "Show Grid")
    if _v is None:
        parts.append("显示内部网格线 = 开")
    elif _on(_v):
        parts.append("显示内部网格线 = 开")
    else:
        parts.append("显示内部网格线 = 关")
    # Plot Type：选择量，按文档取值分支
    _v = _get(values, "Plot Type")
    if _v is None:
        parts.append("绘图类型 = Line")
    elif _same(_v, "Line"):
        parts.append("绘图类型 = Line")
    elif _same(_v, "Stairs"):
        parts.append("绘图类型 = Stairs")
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
        parts.append("用于线属性设置的滤波器 filter names = " + _one(_v))
    # Visible：开关量，if/else 分支
    _v = _get(values, "Visible")
    if _v is None:
        parts.append("滤波器可见性 = 开")
    elif _on(_v):
        parts.append("滤波器可见性 = 开")
    else:
        parts.append("滤波器可见性 = 关")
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
    # Channel：选择量，按文档取值分支
    _v = _get(values, "Channel")
    if _v is None:
        parts.append("要为其获取测量的滤波器 = Filter")
    elif _same(_v, "Filter"):
        parts.append("要为其获取测量的滤波器 = Filter")
    elif _same(_v, "filter name"):
        parts.append("要为其获取测量的滤波器 = filter name")
    else:
        parts.append("要为其获取测量的滤波器 = " + _one(_v))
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
        parts.append("峰值与其相邻样本之间的最小高度差 = 0")
    else:
        parts.append("峰值与其相邻样本之间的最小高度差 = " + _one(_v))
    # Label Peaks：按钮型，只有帮助说明
    parts.append("标记峰值")
    # Filter Names：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter Names")
    if _v in (None, ''):
        parts.append("输入滤波器名称 = []")
    else:
        parts.append("输入滤波器名称 = " + _one(_v))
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
        parts.append("Y 轴缩放模式 = Auto")
    elif _same(_v, "Auto"):
        parts.append("Y 轴缩放模式 = Auto")
    elif _same(_v, "Manual"):
        parts.append("Y 轴缩放模式 = Manual")
    elif _same(_v, "Updates"):
        parts.append("Y 轴缩放模式 = Updates")
    elif _same(_v, "OnceAtStop"):
        parts.append("Y 轴缩放模式 = OnceAtStop")
    else:
        parts.append("Y 轴缩放模式 = " + _one(_v))
    # Number of Updates：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Updates")
    if _v in (None, ''):
        parts.append("缩放前的更新次数 = 100")
    else:
        parts.append("缩放前的更新次数 = " + _one(_v))

