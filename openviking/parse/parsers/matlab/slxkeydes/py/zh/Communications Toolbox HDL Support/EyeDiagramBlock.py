# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox HDL Support/Comm Sinks/Eye_Diagram.md
"""块描述：EyeDiagramBlock（Communications Toolbox HDL Support，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EyeDiagramBlock"
TITLE = "Eye Diagram"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sinks/Eye_Diagram.md",
    "Communications Toolbox/Comm Sinks/Eye_Diagram.md",
    "Mixed-Signal Blockset/Utilities/Eye_Diagram.md",
    "SerDes Toolbox/Utilities/Eye_Diagram.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "（已删除）显示时域信号的眼图"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Eye Diagram 模块显示调制信号的多条轨迹，以生成眼图。您可以使用该模块揭示信号的调制特性，例如脉冲整形或信道失真的影响。 Eye Diagram 模块有一个输入端口。该模块接受列向量或标量输入信号。该模块接受具有以下数据类型的信号：double、single、基本整数和定点。在模块显示结果之前，所有数据类型都会转换为 double。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入信号 scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Display mode", "Display mode", "显示模式", "choice", "Line plot"),
    ("Enable measurements", "Enable measurements", "启用测量", "toggle", "off"),
    ("Show horizontal (jitter) histogram", "Show horizontal (jitter) histogram", "显示抖动直方图", "toggle", "off"),
    ("Show vertical (noise) histogram", "Show vertical (noise) histogram", "显示噪声直方图", "toggle", "off"),
    ("Do not show horizontal or vertical histogram", "Do not show horizontal or vertical histogram", "不显示水平或垂直直方图", "toggle", "on"),
    ("Show horizontal bathtub curve", "Show horizontal bathtub curve", "显示水平浴盆曲线", "toggle", "off"),
    ("Show vertical bathtub curve", "Show vertical bathtub curve", "显示垂直浴盆曲线", "toggle", "off"),
    ("Eye diagram to display", "Eye diagram to display", "要显示的眼图", "choice", "Real only"),
    ("Color fading", "Color fading", "颜色渐隐", "toggle", "off"),
    ("Samples per symbol", "Samples per symbol", "每符号样本数", "value", "8"),
    ("Sample offset", "Sample offset", "采样偏移", "value", "0"),
    ("Symbols per trace", "Symbols per trace", "每条轨迹的符号数", "value", "2"),
    ("Traces to display", "Traces to display", "要显示的轨迹数", "value", "40"),
    ("Title", "Title", "标题标签 None", "value", None),
    ("Show grid", "Show grid", "切换示波器网格", "toggle", "on"),
    ("Y-limits (Minimum)", "Y-limits (Minimum)", "y 轴的下限", "value", "-1.1"),
    ("Y-limits (Maximum)", "Y-limits (Maximum)", "y 轴的上限", "value", "1.1"),
    ("Real axis label", "Real axis label", "实轴标签 Real Amplitude", "value", None),
    ("Imaginary axis label", "Imaginary axis label", "虚轴标签 Imaginary Amplitude", "value", None),
    ("Oversampling method", "Oversampling method", "过采样方法", "choice", "None"),
    ("Color scale", "Color scale", "颜色刻度", "choice", "Linear"),
    ("Export measurements, histograms and bathtub curves", "Export measurements, histograms and bathtub curves", "导出测量值、直方图和浴盆曲线", "choice", "Off"),
    ("Variable name", "Variable name", "变量名称 EyeData", "value", None),
    ("Figure color", "Figure color", "图窗颜色 black", "value", None),
    ("Axes colors", "Axes colors", "坐标轴颜色", "choice", "black"),
    ("Line", "Line", "线图的线型、粗细和颜色", "choice", "continuous"),
    ("Marker", "Marker", "数据点标记", "choice", "None"),
    ("Colormap", "Colormap", "直方图的颜色图", "value", "Hot"),
    ("Eye level boundaries", "Eye level boundaries", "计算眼图电平的时间范围", "value", "[40 60]"),
    ("Decision boundary", "Decision boundary", "幅度电平阈值", "value", "0"),
    ("Rise/Fall thresholds", "Rise/Fall thresholds", "上升和下降过渡的幅度电平", "value", "[10 90]"),
    ("Hysteresis", "Hysteresis", "水平交叉的幅度容差", "value", "0"),
    ("BER threshold", "BER threshold", "用于眼图测量的", "value", "1e-12"),
    ("Bathtub BERs", "Bathtub BERs", "用于计算浴盆曲线开口的 BER 值", "value", "[0.5 0.1 0.01 0.001 0.0001 1e-05 1e-06 1e-07 1e-08 1e-09 1e-10 1e-11 1e-12]"),
    ("Measurement delay", "Measurement delay", "从测量中丢弃的初始数据的持续时间", "value", "0"),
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
    # Display mode：选择量，按文档取值分支
    _v = _get(values, "Display mode")
    if _v is None:
        parts.append("显示模式 = Line plot")
    elif _same(_v, "Line plot"):
        parts.append("显示模式 = Line plot")
    elif _same(_v, "2D color Histogram"):
        parts.append("显示模式 = 2D color Histogram")
    else:
        parts.append("显示模式 = " + _one(_v))
    # Enable measurements：开关量，if/else 分支
    _v = _get(values, "Enable measurements")
    if _v is None:
        parts.append("启用测量 = 关")
    elif _on(_v):
        parts.append("启用测量 = 开")
    else:
        parts.append("启用测量 = 关")
    # Show horizontal (jitter) histogram：开关量，if/else 分支
    _v = _get(values, "Show horizontal (jitter) histogram")
    if _v is None:
        parts.append("显示抖动直方图 = 关")
    elif _on(_v):
        parts.append("显示抖动直方图 = 开")
    else:
        parts.append("显示抖动直方图 = 关")
    # Show vertical (noise) histogram：开关量，if/else 分支
    _v = _get(values, "Show vertical (noise) histogram")
    if _v is None:
        parts.append("显示噪声直方图 = 关")
    elif _on(_v):
        parts.append("显示噪声直方图 = 开")
    else:
        parts.append("显示噪声直方图 = 关")
    # Do not show horizontal or vertical histogram：开关量，if/else 分支
    _v = _get(values, "Do not show horizontal or vertical histogram")
    if _v is None:
        parts.append("不显示水平或垂直直方图 = 开")
    elif _on(_v):
        parts.append("不显示水平或垂直直方图 = 开")
    else:
        parts.append("不显示水平或垂直直方图 = 关")
    # Show horizontal bathtub curve：开关量，if/else 分支
    _v = _get(values, "Show horizontal bathtub curve")
    if _v is None:
        parts.append("显示水平浴盆曲线 = 关")
    elif _on(_v):
        parts.append("显示水平浴盆曲线 = 开")
    else:
        parts.append("显示水平浴盆曲线 = 关")
    # Show vertical bathtub curve：开关量，if/else 分支
    _v = _get(values, "Show vertical bathtub curve")
    if _v is None:
        parts.append("显示垂直浴盆曲线 = 关")
    elif _on(_v):
        parts.append("显示垂直浴盆曲线 = 开")
    else:
        parts.append("显示垂直浴盆曲线 = 关")
    # Eye diagram to display：选择量，按文档取值分支
    _v = _get(values, "Eye diagram to display")
    if _v is None:
        parts.append("要显示的眼图 = Real only")
    elif _same(_v, "Real only"):
        parts.append("要显示的眼图 = Real only")
    elif _same(_v, "Real and imaginary"):
        parts.append("要显示的眼图 = Real and imaginary")
    else:
        parts.append("要显示的眼图 = " + _one(_v))
    # Color fading：开关量，if/else 分支
    _v = _get(values, "Color fading")
    if _v is None:
        parts.append("颜色渐隐 = 关")
    elif _on(_v):
        parts.append("颜色渐隐 = 开")
    else:
        parts.append("颜色渐隐 = 关")
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("每符号样本数 = 8")
    else:
        parts.append("每符号样本数 = " + _one(_v))
    # Sample offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample offset")
    if _v in (None, ''):
        parts.append("采样偏移 = 0")
    else:
        parts.append("采样偏移 = " + _one(_v))
    # Symbols per trace：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbols per trace")
    if _v in (None, ''):
        parts.append("每条轨迹的符号数 = 2")
    else:
        parts.append("每条轨迹的符号数 = " + _one(_v))
    # Traces to display：要填值或数据，取实例值或占位符
    _v = _get(values, "Traces to display")
    if _v in (None, ''):
        parts.append("要显示的轨迹数 = 40")
    else:
        parts.append("要显示的轨迹数 = " + _one(_v))
    # Title：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v not in (None, ''):
        parts.append("标题标签 None = " + _one(_v))
    # Show grid：开关量，if/else 分支
    _v = _get(values, "Show grid")
    if _v is None:
        parts.append("切换示波器网格 = 开")
    elif _on(_v):
        parts.append("切换示波器网格 = 开")
    else:
        parts.append("切换示波器网格 = 关")
    # Y-limits (Minimum)：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-limits (Minimum)")
    if _v in (None, ''):
        parts.append("y 轴的下限 = -1.1")
    else:
        parts.append("y 轴的下限 = " + _one(_v))
    # Y-limits (Maximum)：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-limits (Maximum)")
    if _v in (None, ''):
        parts.append("y 轴的上限 = 1.1")
    else:
        parts.append("y 轴的上限 = " + _one(_v))
    # Real axis label：要填值或数据，取实例值或占位符
    _v = _get(values, "Real axis label")
    if _v not in (None, ''):
        parts.append("实轴标签 Real Amplitude = " + _one(_v))
    # Imaginary axis label：要填值或数据，取实例值或占位符
    _v = _get(values, "Imaginary axis label")
    if _v not in (None, ''):
        parts.append("虚轴标签 Imaginary Amplitude = " + _one(_v))
    # Oversampling method：选择量，按文档取值分支
    _v = _get(values, "Oversampling method")
    if _v is None:
        parts.append("过采样方法 = None")
    elif _same(_v, "None"):
        parts.append("过采样方法 = None")
    elif _same(_v, "Input interpolation"):
        parts.append("过采样方法 = Input interpolation")
    elif _same(_v, "Histogram interpolation"):
        parts.append("过采样方法 = Histogram interpolation")
    else:
        parts.append("过采样方法 = " + _one(_v))
    # Color scale：选择量，按文档取值分支
    _v = _get(values, "Color scale")
    if _v is None:
        parts.append("颜色刻度 = Linear")
    elif _same(_v, "Linear"):
        parts.append("颜色刻度 = Linear")
    elif _same(_v, "Logarithmic"):
        parts.append("颜色刻度 = Logarithmic")
    else:
        parts.append("颜色刻度 = " + _one(_v))
    # Export measurements, histograms and bathtub curves：选择量，按文档取值分支
    _v = _get(values, "Export measurements, histograms and bathtub curves")
    if _v is None:
        parts.append("导出测量值、直方图和浴盆曲线 = Off")
    elif _same(_v, "Off"):
        parts.append("导出测量值、直方图和浴盆曲线 = Off")
    else:
        parts.append("导出测量值、直方图和浴盆曲线 = " + _one(_v))
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v not in (None, ''):
        parts.append("变量名称 EyeData = " + _one(_v))
    # Figure color：要填值或数据，取实例值或占位符
    _v = _get(values, "Figure color")
    if _v not in (None, ''):
        parts.append("图窗颜色 black = " + _one(_v))
    # Axes colors：选择量，按文档取值分支
    _v = _get(values, "Axes colors")
    if _v is None:
        parts.append("坐标轴颜色 = black")
    elif _same(_v, "black"):
        parts.append("坐标轴颜色 = black")
    elif _same(_v, "gray"):
        parts.append("坐标轴颜色 = gray")
    else:
        parts.append("坐标轴颜色 = " + _one(_v))
    # Line：选择量，按文档取值分支
    _v = _get(values, "Line")
    if _v is None:
        parts.append("线图的线型、粗细和颜色 = continuous")
    elif _same(_v, "continuous"):
        parts.append("线图的线型、粗细和颜色 = continuous")
    elif _same(_v, "0.5"):
        parts.append("线图的线型、粗细和颜色 = 0.5")
    elif _same(_v, "yellow"):
        parts.append("线图的线型、粗细和颜色 = yellow")
    else:
        parts.append("线图的线型、粗细和颜色 = " + _one(_v))
    # Marker：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("数据点标记 = None")
    elif _same(_v, "None"):
        parts.append("数据点标记 = None")
    else:
        parts.append("数据点标记 = " + _one(_v))
    # Colormap：要填值或数据，取实例值或占位符
    _v = _get(values, "Colormap")
    if _v in (None, ''):
        parts.append("直方图的颜色图 = Hot")
    else:
        parts.append("直方图的颜色图 = " + _one(_v))
    # Eye level boundaries：要填值或数据，取实例值或占位符
    _v = _get(values, "Eye level boundaries")
    if _v in (None, ''):
        parts.append("计算眼图电平的时间范围 = [40 60]")
    else:
        parts.append("计算眼图电平的时间范围 = " + _one(_v))
    # Decision boundary：要填值或数据，取实例值或占位符
    _v = _get(values, "Decision boundary")
    if _v in (None, ''):
        parts.append("幅度电平阈值 = 0")
    else:
        parts.append("幅度电平阈值 = " + _one(_v))
    # Rise/Fall thresholds：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/Fall thresholds")
    if _v in (None, ''):
        parts.append("上升和下降过渡的幅度电平 = [10 90]")
    else:
        parts.append("上升和下降过渡的幅度电平 = " + _one(_v))
    # Hysteresis：要填值或数据，取实例值或占位符
    _v = _get(values, "Hysteresis")
    if _v in (None, ''):
        parts.append("水平交叉的幅度容差 = 0")
    else:
        parts.append("水平交叉的幅度容差 = " + _one(_v))
    # BER threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "BER threshold")
    if _v in (None, ''):
        parts.append("用于眼图测量的 = BER 1e-12")
    else:
        parts.append("用于眼图测量的 = " + _one(_v))
    # Bathtub BERs：要填值或数据，取实例值或占位符
    _v = _get(values, "Bathtub BERs")
    if _v in (None, ''):
        parts.append("用于计算浴盆曲线开口的 BER 值 = [0.5 0.1 0.01 0.001 0.0001 1e-05 1e-06 1e-07 1e-08 1e-09 1e-10 1e-11 1e-12]")
    else:
        parts.append("用于计算浴盆曲线开口的 BER 值 = " + _one(_v))
    # Measurement delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement delay")
    if _v in (None, ''):
        parts.append("从测量中丢弃的初始数据的持续时间 = 0")
    else:
        parts.append("从测量中丢弃的初始数据的持续时间 = " + _one(_v))

