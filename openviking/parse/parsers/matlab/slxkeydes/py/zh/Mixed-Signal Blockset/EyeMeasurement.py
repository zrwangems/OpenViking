# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Eye_Measurement.md
"""块描述：EyeMeasurement（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EyeMeasurement"
TITLE = "Eye Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Eye_Measurement.md",
    "SerDes Toolbox/Utilities/Eye_Measurement.md",
    "Signal Integrity Toolbox/Utilities/Eye_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从眼图计算指标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Eye Measurement 模块根据时域波形数据生成眼图，并根据生成的图案计算指标。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar"),
    ("clock", "input", "输入数据的采样时钟 scalar"),
    ("thresholds", "input", "用于分隔符号的符号阈值 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable threshold input port", "Enable threshold input port", "启用阈值输入端口", "toggle", "on"),
    ("Modulation", "Modulation", "眼图中的符号电平数", "value", "2"),
    ("Symbol thresholds", "Symbol thresholds", "符号阈值", "value", "auto"),
    ("Enable clock input port", "Enable clock input port", "启用时钟输入端口", "toggle", "on"),
    ("Clock type", "Clock type", "确定如何对波形时钟信号进行采样", "choice", "Rising"),
    ("Clock threshold", "Clock threshold", "波形时钟的边沿检测阈值", "value", "0"),
    ("Clock mode", "Clock mode", "表示恢复时钟如何捕获数据", "choice", "Clocked"),
    ("Clock phase offset", "Clock phase offset", "移动时钟", "value", "PDF 0"),
    ("Window phase offset", "Window phase offset", "理想时钟边沿与定时原点之间的延迟", "value", "0"),
    ("Symbols per diagram", "Symbols per diagram", "以符号为单位的眼图宽度", "value", "2"),
    ("Amplitude range", "Amplitude range", "眼图中的最小和最大眼幅度", "value", "[]"),
    ("Amplitude bins", "Amplitude bins", "眼图中的幅度 bin 数", "value", "257"),
    ("Time bins", "Time bins", "眼图中的时间 bin 数", "value", "256"),
    ("Hold off time", "Hold off time", "测量分析前的延迟", "value", "0"),
    ("Symbol time", "Symbol time", "一个符号的时间", "value", "16e-9"),
    ("Sample time", "Sample time", "一个采样的时间", "value", "[1e-9, 0]"),
    ("Add Metric", "Add Metric", "添加要计算的新指标 button", "action", None),
    ("Remove Selected Metrics", "Remove Selected Metrics", "删除选定的指标 button", "action", None),
    ("Store results in base workspace", "Store results in base workspace", "将指标结果存储到基础工作区", "toggle", "off"),
    ("Metrics variable name", "Metrics variable name", "存储测量结果的指标变量名称", "choice", "ans"),
    ("Export to file", "Export to file", "将仿真结果导出到文件 button", "action", None),
    ("Export to base workspace", "Export to base workspace", "将仿真结果导出到基础工作区 button", "action", None),
    ("Eye mask type", "Eye mask type", "眼图掩码的形状", "choice", "Off"),
    ("W1 (UI)", "W1 (UI)", "矩形、菱形和六边形眼图掩码中心的宽度", "value", "0.2"),
    ("W2 (UI)", "W2 (UI)", "六边形眼图掩码顶部和底部的宽度", "value", "0.1"),
    ("H", "H", "矩形、菱形或六边形眼图掩码的高度", "value", "0.1"),
    ("Position mask in eye", "Position mask in eye", "眼图中掩码形状原点的位置", "choice", "At clock"),
    ("Custom eye mask", "Custom eye mask", "从眼图模板对象定义自定义眼图模板", "value", "[]"),
    ("Margin SER", "Margin SER", "用于测量眼图模板裕量的符号错误率", "value", "1e-5"),
    ("Margin extrapolation", "Margin extrapolation", "用于生成眼图轮廓的外推方法", "value", "none"),
    ("Mask variable name", "Mask variable name", "用于导出眼图模板的模板变量名称", "choice", "ans"),
    ("Export mask to file", "Export mask to file", "将眼图模板导出到文件 button", "action", None),
    ("Export mask to base workspace", "Export mask to base workspace", "将眼图模板导出到基础工作区 button", "action", None),
    ("Show plots at end of simulation", "Show plots at end of simulation", "在仿真结束时自动显示绘图", "toggle", "on"),
    ("Plot grouping", "Plot grouping", "定义绘图如何分组在一起", "choice", "Subplot on same figure"),
    ("Add Plot", "Add Plot", "添加要显示的新绘图 button", "action", None),
    ("Remove Selected Plots", "Remove Selected Plots", "删除所选绘图 button", "action", None),
    ("Show Plots", "Show Plots", "显示绘图 button", "action", None),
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
    # Enable threshold input port：开关量，if/else 分支
    _v = _get(values, "Enable threshold input port")
    if _v is None:
        parts.append("启用阈值输入端口 = 开")
    elif _on(_v):
        parts.append("启用阈值输入端口 = 开")
    else:
        parts.append("启用阈值输入端口 = 关")
    # Modulation：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation")
    if _v in (None, ''):
        parts.append("眼图中的符号电平数 = 2")
    else:
        parts.append("眼图中的符号电平数 = " + _one(_v))
    # Symbol thresholds：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol thresholds")
    if _v in (None, ''):
        parts.append("符号阈值 = auto")
    else:
        parts.append("符号阈值 = " + _one(_v))
    # Enable clock input port：开关量，if/else 分支
    _v = _get(values, "Enable clock input port")
    if _v is None:
        parts.append("启用时钟输入端口 = 开")
    elif _on(_v):
        parts.append("启用时钟输入端口 = 开")
    else:
        parts.append("启用时钟输入端口 = 关")
    # Clock type：选择量，按文档取值分支
    _v = _get(values, "Clock type")
    if _v is None:
        parts.append("确定如何对波形时钟信号进行采样 = Rising")
    elif _same(_v, "Rising"):
        parts.append("确定如何对波形时钟信号进行采样 = Rising")
    elif _same(_v, "Falling"):
        parts.append("确定如何对波形时钟信号进行采样 = Falling")
    elif _same(_v, "Both"):
        parts.append("确定如何对波形时钟信号进行采样 = Both")
    elif _same(_v, "Times"):
        parts.append("确定如何对波形时钟信号进行采样 = Times")
    else:
        parts.append("确定如何对波形时钟信号进行采样 = " + _one(_v))
    # Clock threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock threshold")
    if _v in (None, ''):
        parts.append("波形时钟的边沿检测阈值 = 0")
    else:
        parts.append("波形时钟的边沿检测阈值 = " + _one(_v))
    # Clock mode：选择量，按文档取值分支
    _v = _get(values, "Clock mode")
    if _v is None:
        parts.append("表示恢复时钟如何捕获数据 = Clocked")
    elif _same(_v, "Clocked"):
        parts.append("表示恢复时钟如何捕获数据 = Clocked")
    elif _same(_v, "Ideal"):
        parts.append("表示恢复时钟如何捕获数据 = Ideal")
    elif _same(_v, "Convolved"):
        parts.append("表示恢复时钟如何捕获数据 = Convolved")
    else:
        parts.append("表示恢复时钟如何捕获数据 = " + _one(_v))
    # Clock phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock phase offset")
    if _v in (None, ''):
        parts.append("移动时钟 = PDF 的相位延迟 0")
    else:
        parts.append("移动时钟 = " + _one(_v))
    # Window phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Window phase offset")
    if _v in (None, ''):
        parts.append("理想时钟边沿与定时原点之间的延迟 = 0")
    else:
        parts.append("理想时钟边沿与定时原点之间的延迟 = " + _one(_v))
    # Symbols per diagram：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbols per diagram")
    if _v in (None, ''):
        parts.append("以符号为单位的眼图宽度 = 2")
    else:
        parts.append("以符号为单位的眼图宽度 = " + _one(_v))
    # Amplitude range：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude range")
    if _v in (None, ''):
        parts.append("眼图中的最小和最大眼幅度 = []")
    else:
        parts.append("眼图中的最小和最大眼幅度 = " + _one(_v))
    # Amplitude bins：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude bins")
    if _v in (None, ''):
        parts.append("眼图中的幅度 bin 数 = 257")
    else:
        parts.append("眼图中的幅度 bin 数 = " + _one(_v))
    # Time bins：要填值或数据，取实例值或占位符
    _v = _get(values, "Time bins")
    if _v in (None, ''):
        parts.append("眼图中的时间 bin 数 = 256")
    else:
        parts.append("眼图中的时间 bin 数 = " + _one(_v))
    # Hold off time：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time")
    if _v in (None, ''):
        parts.append("测量分析前的延迟 = 0")
    else:
        parts.append("测量分析前的延迟 = " + _one(_v))
    # Symbol time：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol time")
    if _v in (None, ''):
        parts.append("一个符号的时间 = 16e-9")
    else:
        parts.append("一个符号的时间 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("一个采样的时间 = [1e-9, 0]")
    else:
        parts.append("一个采样的时间 = " + _one(_v))
    # Add Metric：按钮型，只有帮助说明
    parts.append("添加要计算的新指标")
    # Remove Selected Metrics：按钮型，只有帮助说明
    parts.append("删除选定的指标")
    # Store results in base workspace：开关量，if/else 分支
    _v = _get(values, "Store results in base workspace")
    if _v is None:
        parts.append("将指标结果存储到基础工作区 = 关")
    elif _on(_v):
        parts.append("将指标结果存储到基础工作区 = 开")
    else:
        parts.append("将指标结果存储到基础工作区 = 关")
    # Metrics variable name：选择量，按文档取值分支
    _v = _get(values, "Metrics variable name")
    if _v is None:
        parts.append("存储测量结果的指标变量名称 = ans")
    elif _same(_v, "ans"):
        parts.append("存储测量结果的指标变量名称 = ans")
    elif _same(_v, "string"):
        parts.append("存储测量结果的指标变量名称 = string")
    else:
        parts.append("存储测量结果的指标变量名称 = " + _one(_v))
    # Export to file：按钮型，只有帮助说明
    parts.append("将仿真结果导出到文件")
    # Export to base workspace：按钮型，只有帮助说明
    parts.append("将仿真结果导出到基础工作区")
    # Eye mask type：选择量，按文档取值分支
    _v = _get(values, "Eye mask type")
    if _v is None:
        parts.append("眼图掩码的形状 = Off")
    elif _same(_v, "Off"):
        parts.append("眼图掩码的形状 = Off")
    elif _same(_v, "Rectangle"):
        parts.append("眼图掩码的形状 = Rectangle")
    elif _same(_v, "Diamond"):
        parts.append("眼图掩码的形状 = Diamond")
    elif _same(_v, "Hexagon"):
        parts.append("眼图掩码的形状 = Hexagon")
    elif _same(_v, "Custom"):
        parts.append("眼图掩码的形状 = Custom")
    else:
        parts.append("眼图掩码的形状 = " + _one(_v))
    # W1 (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "W1 (UI)")
    if _v in (None, ''):
        parts.append("矩形、菱形和六边形眼图掩码中心的宽度 = 0.2")
    else:
        parts.append("矩形、菱形和六边形眼图掩码中心的宽度 = " + _one(_v))
    # W2 (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "W2 (UI)")
    if _v in (None, ''):
        parts.append("六边形眼图掩码顶部和底部的宽度 = 0.1")
    else:
        parts.append("六边形眼图掩码顶部和底部的宽度 = " + _one(_v))
    # H：要填值或数据，取实例值或占位符
    _v = _get(values, "H")
    if _v in (None, ''):
        parts.append("矩形、菱形或六边形眼图掩码的高度 = 0.1")
    else:
        parts.append("矩形、菱形或六边形眼图掩码的高度 = " + _one(_v))
    # Position mask in eye：选择量，按文档取值分支
    _v = _get(values, "Position mask in eye")
    if _v is None:
        parts.append("眼图中掩码形状原点的位置 = At clock")
    elif _same(_v, "At clock"):
        parts.append("眼图中掩码形状原点的位置 = At clock")
    elif _same(_v, "For best height margin"):
        parts.append("眼图中掩码形状原点的位置 = For best height margin")
    elif _same(_v, "For best width margin"):
        parts.append("眼图中掩码形状原点的位置 = For best width margin")
    else:
        parts.append("眼图中掩码形状原点的位置 = " + _one(_v))
    # Custom eye mask：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom eye mask")
    if _v in (None, ''):
        parts.append("从眼图模板对象定义自定义眼图模板 = []")
    else:
        parts.append("从眼图模板对象定义自定义眼图模板 = " + _one(_v))
    # Margin SER：要填值或数据，取实例值或占位符
    _v = _get(values, "Margin SER")
    if _v in (None, ''):
        parts.append("用于测量眼图模板裕量的符号错误率 = 1e-5")
    else:
        parts.append("用于测量眼图模板裕量的符号错误率 = " + _one(_v))
    # Margin extrapolation：要填值或数据，取实例值或占位符
    _v = _get(values, "Margin extrapolation")
    if _v in (None, ''):
        parts.append("用于生成眼图轮廓的外推方法 = none")
    else:
        parts.append("用于生成眼图轮廓的外推方法 = " + _one(_v))
    # Mask variable name：选择量，按文档取值分支
    _v = _get(values, "Mask variable name")
    if _v is None:
        parts.append("用于导出眼图模板的模板变量名称 = ans")
    elif _same(_v, "ans"):
        parts.append("用于导出眼图模板的模板变量名称 = ans")
    elif _same(_v, "string"):
        parts.append("用于导出眼图模板的模板变量名称 = string")
    else:
        parts.append("用于导出眼图模板的模板变量名称 = " + _one(_v))
    # Export mask to file：按钮型，只有帮助说明
    parts.append("将眼图模板导出到文件")
    # Export mask to base workspace：按钮型，只有帮助说明
    parts.append("将眼图模板导出到基础工作区")
    # Show plots at end of simulation：开关量，if/else 分支
    _v = _get(values, "Show plots at end of simulation")
    if _v is None:
        parts.append("在仿真结束时自动显示绘图 = 开")
    elif _on(_v):
        parts.append("在仿真结束时自动显示绘图 = 开")
    else:
        parts.append("在仿真结束时自动显示绘图 = 关")
    # Plot grouping：选择量，按文档取值分支
    _v = _get(values, "Plot grouping")
    if _v is None:
        parts.append("定义绘图如何分组在一起 = Subplot on same figure")
    elif _same(_v, "Subplot on same figure"):
        parts.append("定义绘图如何分组在一起 = Subplot on same figure")
    elif _same(_v, "One figure per plot"):
        parts.append("定义绘图如何分组在一起 = One figure per plot")
    else:
        parts.append("定义绘图如何分组在一起 = " + _one(_v))
    # Add Plot：按钮型，只有帮助说明
    parts.append("添加要显示的新绘图")
    # Remove Selected Plots：按钮型，只有帮助说明
    parts.append("删除所选绘图")
    # Show Plots：按钮型，只有帮助说明
    parts.append("显示绘图")

