# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Linear Analysis Plots/Linear_Step_Response_Plot.md
"""块描述：Checks_LinearStepResponse（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Checks_LinearStepResponse"
TITLE = "Linear Step Response Plot"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Linear Analysis Plots/Linear_Step_Response_Plot.md",
    "Simulink Control Design/Model Verification/Check_Linear_Step_Response_Characteristics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从非线性 Simulink 模型计算得到的线性系统阶跃响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Linear Step Response Plot 和 Check Linear Step Response Characteristics 模块会从非线性 Simulink® 模型计算线性系统，并在仿真期间绘制该线性系统的阶跃响应。除 Bounds 选项卡上的默认设置外，这些模块完全相同。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Trigger", "input", "外部触发信号 scalar"),
    ("z –1", "output", "断言信号 1 | 0"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show Plot", "Show Plot", "打开图 button", "action", None),
    ("Show plot on block open", "Show plot on block open", "打开模块时打开图", "toggle", "off"),
    ("Response Optimization", "Response Optimization", "打开 Response Optimizer button", "action", None),
    ("Linearization inputs/outputs", "Linearization inputs/outputs", "指定要线性化的模型部分 linear analysis points", "value", None),
    ("Enable regular expression", "Enable regular expression", "启用使用正则表达式进行信号搜索", "toggle", "on"),
    ("Show filtered results as a flat list", "Show filtered results as a flat list", "使用平铺列表显示筛选后的总线信号层次结构", "toggle", "off"),
    ("Linearize on", "Linearize on", "何时计算线性模型", "choice", "Simulation snapshots"),
    ("Snapshot times", "Snapshot times", "计算线性模型的仿真时间", "value", "0"),
    ("Trigger type", "Trigger type", "要检测的外部触发类型", "choice", "Rising edge"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "启用过零检测", "toggle", "on"),
    ("Use exact delays", "Use exact delays", "在线性模型中使用精确延迟", "toggle", "off"),
    ("Linear system sample time", "Linear system sample time", "线性系统的采样时间", "value", "'auto'"),
    ("Sample time rate conversion method", "Sample time rate conversion method", "速率转换方法 Zero-Order", "choice", "Hold"),
    ("Prewarp frequency", "Prewarp frequency", "Tustin 速率转换的预扭曲频率", "value", "'10'"),
    ("Use full block names", "Use full block names", "在状态、输入和输出名称中使用完整模块路径", "toggle", "off"),
    ("Use bus signal names", "Use bus signal names", "在线性系统中使用总线信号名称", "toggle", "off"),
    ("Include step response bound in assertion", "Include step response bound in assertion", "检查阶跃响应是否违反特性边界", "toggle", "on"),
    ("Final value", "Final value", "输出信号对阶跃输入的响应的最终值 finite real scalar", "value", None),
    ("Rise time", "Rise time", "上升时间上限 finite positive scalar", "value", None),
    ("% Rise", "% Rise", "用于计算上升时间的最终值百分比 positive scalar less than (100 - % Settling)", "value", None),
    ("Settling time", "Settling time", "调节时间上限 finite scalar greater than rise time", "value", None),
    ("% Settling", "% Settling", "用于计算调节范围的最终值百分比 positive scalar less than (100 - % Rise)", "value", None),
    ("% Overshoot", "% Overshoot", "超调量上限 scalar between 0 and 100", "value", None),
    ("% Undershoot", "% Undershoot", "下冲量上限 scalar between 0 and 100", "value", None),
    ("Save data to workspace", "Save data to workspace", "保存线性系统以供进一步分析", "toggle", "off"),
    ("Variable name", "Variable name", "用于保存线性系统的数据结构名称", "value", "sys"),
    ("Save operating points for each linearization", "Save operating points for each linearization", "保存线性化工作点", "toggle", "off"),
    ("Enable assertion", "Enable assertion", "启用边界检查", "toggle", "on"),
    ("Simulation callback when assertion fails", "Simulation callback when assertion fails", "违反边界时要计算的表达式", "value", "''"),
    ("Stop simulation when assertion fails", "Stop simulation when assertion fails", "违反边界时停止仿真", "toggle", "off"),
    ("Output assertion signal", "Output assertion signal", "添加断言输出端口", "toggle", "off"),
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
    # Show Plot：按钮型，只有帮助说明
    parts.append("打开图")
    # Show plot on block open：开关量，if/else 分支
    _v = _get(values, "Show plot on block open")
    if _v is None:
        parts.append("打开模块时打开图 = 关")
    elif _on(_v):
        parts.append("打开模块时打开图 = 开")
    else:
        parts.append("打开模块时打开图 = 关")
    # Response Optimization：按钮型，只有帮助说明
    parts.append("打开 Response Optimizer")
    # Linearization inputs/outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Linearization inputs/outputs")
    if _v not in (None, ''):
        parts.append("指定要线性化的模型部分 linear analysis points = " + _one(_v))
    # Enable regular expression：开关量，if/else 分支
    _v = _get(values, "Enable regular expression")
    if _v is None:
        parts.append("启用使用正则表达式进行信号搜索 = 开")
    elif _on(_v):
        parts.append("启用使用正则表达式进行信号搜索 = 开")
    else:
        parts.append("启用使用正则表达式进行信号搜索 = 关")
    # Show filtered results as a flat list：开关量，if/else 分支
    _v = _get(values, "Show filtered results as a flat list")
    if _v is None:
        parts.append("使用平铺列表显示筛选后的总线信号层次结构 = 关")
    elif _on(_v):
        parts.append("使用平铺列表显示筛选后的总线信号层次结构 = 开")
    else:
        parts.append("使用平铺列表显示筛选后的总线信号层次结构 = 关")
    # Linearize on：选择量，按文档取值分支
    _v = _get(values, "Linearize on")
    if _v is None:
        parts.append("何时计算线性模型 = Simulation snapshots")
    elif _same(_v, "Simulation snapshots"):
        parts.append("何时计算线性模型 = Simulation snapshots")
    elif _same(_v, "External trigger"):
        parts.append("何时计算线性模型 = External trigger")
    else:
        parts.append("何时计算线性模型 = " + _one(_v))
    # Snapshot times：要填值或数据，取实例值或占位符
    _v = _get(values, "Snapshot times")
    if _v in (None, ''):
        parts.append("计算线性模型的仿真时间 = 0")
    else:
        parts.append("计算线性模型的仿真时间 = " + _one(_v))
    # Trigger type：选择量，按文档取值分支
    _v = _get(values, "Trigger type")
    if _v is None:
        parts.append("要检测的外部触发类型 = Rising edge")
    elif _same(_v, "Rising edge"):
        parts.append("要检测的外部触发类型 = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("要检测的外部触发类型 = Falling edge")
    else:
        parts.append("要检测的外部触发类型 = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 开")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # Use exact delays：开关量，if/else 分支
    _v = _get(values, "Use exact delays")
    if _v is None:
        parts.append("在线性模型中使用精确延迟 = 关")
    elif _on(_v):
        parts.append("在线性模型中使用精确延迟 = 开")
    else:
        parts.append("在线性模型中使用精确延迟 = 关")
    # Linear system sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear system sample time")
    if _v in (None, ''):
        parts.append("线性系统的采样时间 = 'auto'")
    else:
        parts.append("线性系统的采样时间 = " + _one(_v))
    # Sample time rate conversion method：选择量，按文档取值分支
    _v = _get(values, "Sample time rate conversion method")
    if _v is None:
        parts.append("速率转换方法 Zero-Order = Hold")
    elif _same(_v, "Hold"):
        parts.append("速率转换方法 Zero-Order = Hold")
    elif _same(_v, "Tustin (bilinear)"):
        parts.append("速率转换方法 Zero-Order = Tustin (bilinear)")
    elif _same(_v, "Tustin with Prewarping"):
        parts.append("速率转换方法 Zero-Order = Tustin with Prewarping")
    else:
        parts.append("速率转换方法 Zero-Order = " + _one(_v))
    # Prewarp frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Prewarp frequency")
    if _v in (None, ''):
        parts.append("Tustin 速率转换的预扭曲频率 = '10'")
    else:
        parts.append("Tustin 速率转换的预扭曲频率 = " + _one(_v))
    # Use full block names：开关量，if/else 分支
    _v = _get(values, "Use full block names")
    if _v is None:
        parts.append("在状态、输入和输出名称中使用完整模块路径 = 关")
    elif _on(_v):
        parts.append("在状态、输入和输出名称中使用完整模块路径 = 开")
    else:
        parts.append("在状态、输入和输出名称中使用完整模块路径 = 关")
    # Use bus signal names：开关量，if/else 分支
    _v = _get(values, "Use bus signal names")
    if _v is None:
        parts.append("在线性系统中使用总线信号名称 = 关")
    elif _on(_v):
        parts.append("在线性系统中使用总线信号名称 = 开")
    else:
        parts.append("在线性系统中使用总线信号名称 = 关")
    # Include step response bound in assertion：开关量，if/else 分支
    _v = _get(values, "Include step response bound in assertion")
    if _v is None:
        parts.append("检查阶跃响应是否违反特性边界 = 开")
    elif _on(_v):
        parts.append("检查阶跃响应是否违反特性边界 = 开")
    else:
        parts.append("检查阶跃响应是否违反特性边界 = 关")
    # Final value：要填值或数据，取实例值或占位符
    _v = _get(values, "Final value")
    if _v not in (None, ''):
        parts.append("输出信号对阶跃输入的响应的最终值 finite real scalar = " + _one(_v))
    # Rise time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise time")
    if _v not in (None, ''):
        parts.append("上升时间上限 finite positive scalar = " + _one(_v))
    # % Rise：要填值或数据，取实例值或占位符
    _v = _get(values, "% Rise")
    if _v not in (None, ''):
        parts.append("用于计算上升时间的最终值百分比 positive scalar less than (100 - % Settling) = " + _one(_v))
    # Settling time：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time")
    if _v not in (None, ''):
        parts.append("调节时间上限 finite scalar greater than rise time = " + _one(_v))
    # % Settling：要填值或数据，取实例值或占位符
    _v = _get(values, "% Settling")
    if _v not in (None, ''):
        parts.append("用于计算调节范围的最终值百分比 positive scalar less than (100 - % Rise) = " + _one(_v))
    # % Overshoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Overshoot")
    if _v not in (None, ''):
        parts.append("超调量上限 scalar between 0 and 100 = " + _one(_v))
    # % Undershoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Undershoot")
    if _v not in (None, ''):
        parts.append("下冲量上限 scalar between 0 and 100 = " + _one(_v))
    # Save data to workspace：开关量，if/else 分支
    _v = _get(values, "Save data to workspace")
    if _v is None:
        parts.append("保存线性系统以供进一步分析 = 关")
    elif _on(_v):
        parts.append("保存线性系统以供进一步分析 = 开")
    else:
        parts.append("保存线性系统以供进一步分析 = 关")
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("用于保存线性系统的数据结构名称 = sys")
    else:
        parts.append("用于保存线性系统的数据结构名称 = " + _one(_v))
    # Save operating points for each linearization：开关量，if/else 分支
    _v = _get(values, "Save operating points for each linearization")
    if _v is None:
        parts.append("保存线性化工作点 = 关")
    elif _on(_v):
        parts.append("保存线性化工作点 = 开")
    else:
        parts.append("保存线性化工作点 = 关")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("启用边界检查 = 开")
    elif _on(_v):
        parts.append("启用边界检查 = 开")
    else:
        parts.append("启用边界检查 = 关")
    # Simulation callback when assertion fails：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation callback when assertion fails")
    if _v in (None, ''):
        parts.append("违反边界时要计算的表达式 = ''")
    else:
        parts.append("违反边界时要计算的表达式 = " + _one(_v))
    # Stop simulation when assertion fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when assertion fails")
    if _v is None:
        parts.append("违反边界时停止仿真 = 关")
    elif _on(_v):
        parts.append("违反边界时停止仿真 = 开")
    else:
        parts.append("违反边界时停止仿真 = 关")
    # Output assertion signal：开关量，if/else 分支
    _v = _get(values, "Output assertion signal")
    if _v is None:
        parts.append("添加断言输出端口 = 关")
    elif _on(_v):
        parts.append("添加断言输出端口 = 开")
    else:
        parts.append("添加断言输出端口 = 关")

