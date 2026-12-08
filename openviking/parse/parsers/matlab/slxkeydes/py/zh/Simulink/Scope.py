# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Scope.md
"""块描述：Scope（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Scope"
TITLE = "Scope"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Scope.md",
    "Simulink/Sinks/Scope.md",
    "Simulink/Sinks/Floating_Scope.md",
    "DSP System Toolbox HDL Support/Sinks/Time_Scope.md",
    "DSP System Toolbox/Sinks/Time_Scope.md",
    "HDL Coder/Commonly Used Blocks/Scope.md",
    "HDL Coder/Sinks/Scope.md",
    "HDL Coder/Sinks/Floating_Scope.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "显示仿真过程中生成的信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simulink® Scope 模块和 DSP System Toolbox™ Time Scope 模块显示时域信号。 这两个模块具有相同的功能，但是默认设置不同。Time Scope 针对离散时间处理进行了优化。Scope 针对一般时域仿真进行了优化。如需并排比较，请参阅 Simulink Scope 模块与 DSP System Toolbox Time Scope 模块。 “示波器”选项卡 此屏幕截图突出显示示波器窗口的重要方面。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "要可视化的信号 标量 | 向量 | 矩阵 | 数组 | 总线 | 非虚拟总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Open at simulation start", "仿真开始时打开", "指定示波器何时打开 off（Scope", "choice", "(default for Scope)"),
    ("Display the full path", "显示完整路径", "在示波器标题栏上显示模块路径", "toggle", "off"),
    ("Number of input ports", "输入端口数目", "示波器上输入端口的数量", "value", "1"),
    ("Display grid", "显示网格", "显示网格的维度", "value", "[1, 1]"),
    ("Input processing", "输入处理", "基于采样或基于帧的处理 元素作为通道(基于采样) （Scope", "value", "(sample based) (default for Scope)"),
    ("Maximize axes", "最大化坐标区", "最大化图的大小 off （Scope", "choice", "(default for Scope)"),
    ("Sample time", "采样时间", "示波器更新之间的仿真间隔 -1", "value", "(for inherited)"),
    ("Time span", "时间跨度", "要显示的 x 轴的长度", "choice", "Auto"),
    ("Overrun action", "超限操作", "显示超出 x 轴可见范围的数据", "choice", "Wrap"),
    ("Time units", "时间单位", "x 轴单位 无 （Scope", "value", "(default for Scope)"),
    ("Time display offset", "时间显示偏移量", "x 轴偏移量", "value", "0"),
    ("T-axis and ticks labels", "T 轴和刻度标签", "x 轴（时间）和刻度标签的显示 仅底部显示 （Scope", "value", "(time) and tick labels Bottom displays only (default for Scope)"),
    ("Time offset view", "时间偏移量视图", "在状态栏上显示时间偏移量", "toggle", "on"),
    ("Show time-axis label", "显示时间轴标签", "显示或隐藏 x 轴标签 off（Scope", "choice", "(default for Scope)"),
    ("Scale Y-axis limits", "缩放 Y 轴范围", "y 轴缩放模式", "choice", "Manual"),
    ("Y-axis limits do not shrink", "Y 轴范围不会缩小", "允许 y 轴范围界限增大", "toggle", "on"),
    ("Number of updates", "更新次数", "缩放之前的更新次数", "value", "10"),
    ("Scale Y-axis limits at stop", "停止时缩放 Y 轴范围", "仿真停止时缩放 y 轴范围", "toggle", "on"),
    ("Y-axis data range (%)", "Y 轴数据范围(%)", "绘图空间占 y 轴范围的百分比", "value", "80"),
    ("Y-axis align", "Y 轴对齐", "沿 y 轴对齐", "choice", "Center"),
    ("Scale X-axis limits", "自动缩放 X 轴范围", "缩放 x 轴范围界限", "toggle", "off"),
    ("X-axis data range (%)", "X 轴数据范围(%)", "绘图空间占 x 轴范围的百分比", "value", "100"),
    ("X-axis align", "X 轴对齐", "沿 x 轴对齐", "choice", "Center"),
    ("Limit data points to last", "将数据点限制为最后", "限制缓冲的数据点或帧", "toggle", "off"),
    ("Max points", "最大点数", "要保存的数据点的最大数量", "value", "5000"),
    ("Decimation", "抽取", "减少要显示和保存的波形数据量", "toggle", "off"),
    ("Decimation value", "抽取值", "抽取值", "value", "2"),
    ("Log data to workspace", "将数据记录到工作区", "将数据保存到 MATLAB 工作区", "toggle", "off"),
    ("Variable name", "变量名称", "所保存数据变量的名称", "value", "ScopeData"),
    ("Save format", "保存格式", "MATLAB 变量格式", "value", "Dataset"),
    ("Plot type", "绘图类型", "绘图类型 自动 （Scope", "choice", "(default for Scope)"),
    ("Axes background", "坐标区背景", "单个显示画面的背景颜色", "choice", "black"),
    ("Axes and grid", "坐标区和网格", "单个显示画面的坐标区、网格和标签颜色", "choice", "gray"),
    ("Scope background", "示波器背景", "示波器窗口的背景色", "choice", "black"),
    ("Preserve colors for copy", "为副本保留颜色", "复制示波器时保留颜色", "toggle", "off"),
    ("Active Display", "活动画面", "活动画面", "value", "1"),
    ("Line", "线图", "要更改的线条 通道", "choice", "Channel 1"),
    ("Style", "样式", "线型", "choice", "-"),
    ("Width", "宽度", "线宽", "value", "1.5"),
    ("Marker", "标记", "数据点标记样式", "choice", "none"),
    ("Color", "颜色", "线条颜色", "choice", "yellow"),
    ("Line visible", "线条可见", "线条可见性", "toggle", "on"),
    ("Y-axis label", "Y 轴标签", "Y 轴标签 无（Scope", "value", "(default for Scope)"),
    ("Y-axis limits", "Y 轴范围", "Y 轴范围", "value", "[ -10 10 ]"),
    ("Title", "标题", "画面名称", "value", "%<SignalLabel>"),
    ("Show legend", "显示图例", "显示信号图例", "toggle", "off"),
    ("Show grid", "显示网格", "显示内部网格线", "toggle", "on"),
    ("Plot as magnitude-phase", "绘制幅值-相位图", "将画面拆分为幅值图和相位图", "toggle", "off"),
    ("Display Grid", "显示网格", "显示布局 1×1", "choice", "display"),
    ("Dock", "停靠", "将示波器停靠到示波器容器中", "choice", "Scope"),
    ("Undock", "取消停靠", "从示波器容器取消停靠示波器", "choice", "Undock"),
    ("Dock New Scopes on Open", "新示波器打开时停靠", "在新示波器打开时将其添加到容器", "toggle", "off"),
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
    # 仿真开始时打开：选择量，按文档取值分支
    _v = _get(values, "Open at simulation start")
    if _v is None:
        parts.append("指定示波器何时打开 off（Scope = 的默认值）")
    elif _same(_v, "(default for Scope)"):
        parts.append("指定示波器何时打开 off（Scope = 的默认值）")
    elif _same(_v, "on (default for Time Scope)"):
        parts.append("指定示波器何时打开 off（Scope = on（Time Scope 的默认值）")
    else:
        parts.append("指定示波器何时打开 off（Scope = " + _one(_v))
    # 显示完整路径：开关量，if/else 分支
    _v = _get(values, "Display the full path")
    if _v is None:
        parts.append("在示波器标题栏上显示模块路径 = 关")
    elif _on(_v):
        parts.append("在示波器标题栏上显示模块路径 = 开")
    else:
        parts.append("在示波器标题栏上显示模块路径 = 关")
    # 输入端口数目：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input ports")
    if _v in (None, ''):
        parts.append("示波器上输入端口的数量 = 1")
    else:
        parts.append("示波器上输入端口的数量 = " + _one(_v))
    # 显示网格：要填值或数据，取实例值或占位符
    _v = _get(values, "Display grid")
    if _v in (None, ''):
        parts.append("显示网格的维度 = [1, 1]")
    else:
        parts.append("显示网格的维度 = " + _one(_v))
    # 输入处理：要填值或数据，取实例值或占位符
    _v = _get(values, "Input processing")
    if _v in (None, ''):
        parts.append("基于采样或基于帧的处理 元素作为通道(基于采样) （Scope = 的默认值）")
    else:
        parts.append("基于采样或基于帧的处理 元素作为通道(基于采样) （Scope = " + _one(_v))
    # 最大化坐标区：选择量，按文档取值分支
    _v = _get(values, "Maximize axes")
    if _v is None:
        parts.append("最大化图的大小 off （Scope = 的默认值）")
    elif _same(_v, "(default for Scope)"):
        parts.append("最大化图的大小 off （Scope = 的默认值）")
    elif _same(_v, "Auto (default for Time Scope)"):
        parts.append("最大化图的大小 off （Scope = 自动 （Time Scope 的默认值）")
    elif _same(_v, "On"):
        parts.append("最大化图的大小 off （Scope = on")
    else:
        parts.append("最大化图的大小 off （Scope = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("示波器更新之间的仿真间隔 -1 = （表示继承）")
    else:
        parts.append("示波器更新之间的仿真间隔 -1 = " + _one(_v))
    # 时间跨度：选择量，按文档取值分支
    _v = _get(values, "Time span")
    if _v is None:
        parts.append("要显示的 x 轴的长度 = 自动")
    elif _same(_v, "Auto"):
        parts.append("要显示的 x 轴的长度 = 自动")
    elif _same(_v, "One frame period"):
        parts.append("要显示的 x 轴的长度 = 一帧周期")
    else:
        parts.append("要显示的 x 轴的长度 = " + _one(_v))
    # 超限操作：选择量，按文档取值分支
    _v = _get(values, "Overrun action")
    if _v is None:
        parts.append("显示超出 x 轴可见范围的数据 = 绕回")
    elif _same(_v, "Wrap"):
        parts.append("显示超出 x 轴可见范围的数据 = 绕回")
    elif _same(_v, "Scroll"):
        parts.append("显示超出 x 轴可见范围的数据 = 滚动")
    else:
        parts.append("显示超出 x 轴可见范围的数据 = " + _one(_v))
    # 时间单位：要填值或数据，取实例值或占位符
    _v = _get(values, "Time units")
    if _v in (None, ''):
        parts.append("x 轴单位 无 （Scope = 的默认值）")
    else:
        parts.append("x 轴单位 无 （Scope = " + _one(_v))
    # 时间显示偏移量：要填值或数据，取实例值或占位符
    _v = _get(values, "Time display offset")
    if _v in (None, ''):
        parts.append("x 轴偏移量 = 0")
    else:
        parts.append("x 轴偏移量 = " + _one(_v))
    # T 轴和刻度标签：要填值或数据，取实例值或占位符
    _v = _get(values, "T-axis and ticks labels")
    if _v in (None, ''):
        parts.append("x 轴（时间）和刻度标签的显示 仅底部显示 （Scope = 的默认值）")
    else:
        parts.append("x 轴（时间）和刻度标签的显示 仅底部显示 （Scope = " + _one(_v))
    # 时间偏移量视图：开关量，if/else 分支
    _v = _get(values, "Time offset view")
    if _v is None:
        parts.append("在状态栏上显示时间偏移量 = 开")
    elif _on(_v):
        parts.append("在状态栏上显示时间偏移量 = 开")
    else:
        parts.append("在状态栏上显示时间偏移量 = 关")
    # 显示时间轴标签：选择量，按文档取值分支
    _v = _get(values, "Show time-axis label")
    if _v is None:
        parts.append("显示或隐藏 x 轴标签 off（Scope = 的默认值）")
    elif _same(_v, "(default for Scope)"):
        parts.append("显示或隐藏 x 轴标签 off（Scope = 的默认值）")
    elif _same(_v, "on (default for Time Scope)"):
        parts.append("显示或隐藏 x 轴标签 off（Scope = on（Time Scope 的默认值）")
    else:
        parts.append("显示或隐藏 x 轴标签 off（Scope = " + _one(_v))
    # 缩放 Y 轴范围：选择量，按文档取值分支
    _v = _get(values, "Scale Y-axis limits")
    if _v is None:
        parts.append("y 轴缩放模式 = 手动")
    elif _same(_v, "Manual"):
        parts.append("y 轴缩放模式 = 手动")
    elif _same(_v, "Auto"):
        parts.append("y 轴缩放模式 = 自动")
    elif _same(_v, "After N Updates"):
        parts.append("y 轴缩放模式 = N 次更新后")
    else:
        parts.append("y 轴缩放模式 = " + _one(_v))
    # Y 轴范围不会缩小：开关量，if/else 分支
    _v = _get(values, "Y-axis limits do not shrink")
    if _v is None:
        parts.append("允许 y 轴范围界限增大 = 开")
    elif _on(_v):
        parts.append("允许 y 轴范围界限增大 = 开")
    else:
        parts.append("允许 y 轴范围界限增大 = 关")
    # 更新次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of updates")
    if _v in (None, ''):
        parts.append("缩放之前的更新次数 = 10")
    else:
        parts.append("缩放之前的更新次数 = " + _one(_v))
    # 停止时缩放 Y 轴范围：开关量，if/else 分支
    _v = _get(values, "Scale Y-axis limits at stop")
    if _v is None:
        parts.append("仿真停止时缩放 y 轴范围 = 开")
    elif _on(_v):
        parts.append("仿真停止时缩放 y 轴范围 = 开")
    else:
        parts.append("仿真停止时缩放 y 轴范围 = 关")
    # Y 轴数据范围(%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-axis data range (%)")
    if _v in (None, ''):
        parts.append("绘图空间占 y 轴范围的百分比 = 80")
    else:
        parts.append("绘图空间占 y 轴范围的百分比 = " + _one(_v))
    # Y 轴对齐：选择量，按文档取值分支
    _v = _get(values, "Y-axis align")
    if _v is None:
        parts.append("沿 y 轴对齐 = Center")
    elif _same(_v, "Center"):
        parts.append("沿 y 轴对齐 = Center")
    elif _same(_v, "Top"):
        parts.append("沿 y 轴对齐 = Top")
    elif _same(_v, "Bottom"):
        parts.append("沿 y 轴对齐 = Bottom")
    else:
        parts.append("沿 y 轴对齐 = " + _one(_v))
    # 自动缩放 X 轴范围：开关量，if/else 分支
    _v = _get(values, "Scale X-axis limits")
    if _v is None:
        parts.append("缩放 x 轴范围界限 = 关")
    elif _on(_v):
        parts.append("缩放 x 轴范围界限 = 开")
    else:
        parts.append("缩放 x 轴范围界限 = 关")
    # X 轴数据范围(%)：要填值或数据，取实例值或占位符
    _v = _get(values, "X-axis data range (%)")
    if _v in (None, ''):
        parts.append("绘图空间占 x 轴范围的百分比 = 100")
    else:
        parts.append("绘图空间占 x 轴范围的百分比 = " + _one(_v))
    # X 轴对齐：选择量，按文档取值分支
    _v = _get(values, "X-axis align")
    if _v is None:
        parts.append("沿 x 轴对齐 = Center")
    elif _same(_v, "Center"):
        parts.append("沿 x 轴对齐 = Center")
    elif _same(_v, "Left"):
        parts.append("沿 x 轴对齐 = Left")
    elif _same(_v, "Right"):
        parts.append("沿 x 轴对齐 = Right")
    else:
        parts.append("沿 x 轴对齐 = " + _one(_v))
    # 将数据点限制为最后：开关量，if/else 分支
    _v = _get(values, "Limit data points to last")
    if _v is None:
        parts.append("限制缓冲的数据点或帧 = 关")
    elif _on(_v):
        parts.append("限制缓冲的数据点或帧 = 开")
    else:
        parts.append("限制缓冲的数据点或帧 = 关")
    # 最大点数：要填值或数据，取实例值或占位符
    _v = _get(values, "Max points")
    if _v in (None, ''):
        parts.append("要保存的数据点的最大数量 = 5000")
    else:
        parts.append("要保存的数据点的最大数量 = " + _one(_v))
    # 抽取：开关量，if/else 分支
    _v = _get(values, "Decimation")
    if _v is None:
        parts.append("减少要显示和保存的波形数据量 = 关")
    elif _on(_v):
        parts.append("减少要显示和保存的波形数据量 = 开")
    else:
        parts.append("减少要显示和保存的波形数据量 = 关")
    # 抽取值：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation value")
    if _v in (None, ''):
        parts.append("抽取值 = 2")
    else:
        parts.append("抽取值 = " + _one(_v))
    # 将数据记录到工作区：开关量，if/else 分支
    _v = _get(values, "Log data to workspace")
    if _v is None:
        parts.append("将数据保存到 MATLAB 工作区 = 关")
    elif _on(_v):
        parts.append("将数据保存到 MATLAB 工作区 = 开")
    else:
        parts.append("将数据保存到 MATLAB 工作区 = 关")
    # 变量名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("所保存数据变量的名称 = ScopeData")
    else:
        parts.append("所保存数据变量的名称 = " + _one(_v))
    # 保存格式：要填值或数据，取实例值或占位符
    _v = _get(values, "Save format")
    if _v in (None, ''):
        parts.append("MATLAB 变量格式 = 数据集")
    else:
        parts.append("MATLAB 变量格式 = " + _one(_v))
    # 绘图类型：选择量，按文档取值分支
    _v = _get(values, "Plot type")
    if _v is None:
        parts.append("绘图类型 自动 （Scope = 的默认值）")
    elif _same(_v, "(default for Scope)"):
        parts.append("绘图类型 自动 （Scope = 的默认值）")
    elif _same(_v, "Line (default for Time Scope)"):
        parts.append("绘图类型 自动 （Scope = 线图 （Time Scope 的默认值）")
    elif _same(_v, "Stairs"):
        parts.append("绘图类型 自动 （Scope = 阶梯图")
    elif _same(_v, "Stem"):
        parts.append("绘图类型 自动 （Scope = 针状图")
    else:
        parts.append("绘图类型 自动 （Scope = " + _one(_v))
    # 坐标区背景：选择量，按文档取值分支
    _v = _get(values, "Axes background")
    if _v is None:
        parts.append("单个显示画面的背景颜色 = 黑色")
    elif _same(_v, "black"):
        parts.append("单个显示画面的背景颜色 = 黑色")
    elif _same(_v, "color"):
        parts.append("单个显示画面的背景颜色 = 颜色")
    else:
        parts.append("单个显示画面的背景颜色 = " + _one(_v))
    # 坐标区和网格：选择量，按文档取值分支
    _v = _get(values, "Axes and grid")
    if _v is None:
        parts.append("单个显示画面的坐标区、网格和标签颜色 = 灰色")
    elif _same(_v, "gray"):
        parts.append("单个显示画面的坐标区、网格和标签颜色 = 灰色")
    elif _same(_v, "color"):
        parts.append("单个显示画面的坐标区、网格和标签颜色 = 颜色")
    else:
        parts.append("单个显示画面的坐标区、网格和标签颜色 = " + _one(_v))
    # 示波器背景：选择量，按文档取值分支
    _v = _get(values, "Scope background")
    if _v is None:
        parts.append("示波器窗口的背景色 = 黑色")
    elif _same(_v, "black"):
        parts.append("示波器窗口的背景色 = 黑色")
    elif _same(_v, "color"):
        parts.append("示波器窗口的背景色 = 颜色")
    else:
        parts.append("示波器窗口的背景色 = " + _one(_v))
    # 为副本保留颜色：开关量，if/else 分支
    _v = _get(values, "Preserve colors for copy")
    if _v is None:
        parts.append("复制示波器时保留颜色 = 关")
    elif _on(_v):
        parts.append("复制示波器时保留颜色 = 开")
    else:
        parts.append("复制示波器时保留颜色 = 关")
    # 活动画面：要填值或数据，取实例值或占位符
    _v = _get(values, "Active Display")
    if _v in (None, ''):
        parts.append("活动画面 = 1")
    else:
        parts.append("活动画面 = " + _one(_v))
    # 线图：选择量，按文档取值分支
    _v = _get(values, "Line")
    if _v is None:
        parts.append("要更改的线条 通道 = 1")
    elif _same(_v, "Channel 1"):
        parts.append("要更改的线条 通道 = 1")
    elif _same(_v, "channel name"):
        parts.append("要更改的线条 通道 = 通道名称")
    else:
        parts.append("要更改的线条 通道 = " + _one(_v))
    # 样式：选择量，按文档取值分支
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
        parts.append("线型 = 无")
    else:
        parts.append("线型 = " + _one(_v))
    # 宽度：要填值或数据，取实例值或占位符
    _v = _get(values, "Width")
    if _v in (None, ''):
        parts.append("线宽 = 1.5")
    else:
        parts.append("线宽 = " + _one(_v))
    # 标记：选择量，按文档取值分支
    _v = _get(values, "Marker")
    if _v is None:
        parts.append("数据点标记样式 = 无")
    elif _same(_v, "none"):
        parts.append("数据点标记样式 = 无")
    elif _same(_v, "o"):
        parts.append("数据点标记样式 = o")
    elif _same(_v, "+"):
        parts.append("数据点标记样式 = +")
    elif _same(_v, "x"):
        parts.append("数据点标记样式 = x")
    else:
        parts.append("数据点标记样式 = " + _one(_v))
    # 颜色：选择量，按文档取值分支
    _v = _get(values, "Color")
    if _v is None:
        parts.append("线条颜色 = 黄色")
    elif _same(_v, "yellow"):
        parts.append("线条颜色 = 黄色")
    elif _same(_v, "color picker"):
        parts.append("线条颜色 = 颜色选择器")
    else:
        parts.append("线条颜色 = " + _one(_v))
    # 线条可见：开关量，if/else 分支
    _v = _get(values, "Line visible")
    if _v is None:
        parts.append("线条可见性 = 开")
    elif _on(_v):
        parts.append("线条可见性 = 开")
    else:
        parts.append("线条可见性 = 关")
    # Y 轴标签：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-axis label")
    if _v in (None, ''):
        parts.append("Y 轴标签 无（Scope = 的默认值）")
    else:
        parts.append("Y 轴标签 无（Scope = " + _one(_v))
    # Y 轴范围：要填值或数据，取实例值或占位符
    _v = _get(values, "Y-axis limits")
    if _v in (None, ''):
        parts.append("Y 轴范围 = [ -10 10 ]")
    else:
        parts.append("Y 轴范围 = " + _one(_v))
    # 标题：要填值或数据，取实例值或占位符
    _v = _get(values, "Title")
    if _v in (None, ''):
        parts.append("画面名称 = %<SignalLabel>")
    else:
        parts.append("画面名称 = " + _one(_v))
    # 显示图例：开关量，if/else 分支
    _v = _get(values, "Show legend")
    if _v is None:
        parts.append("显示信号图例 = 关")
    elif _on(_v):
        parts.append("显示信号图例 = 开")
    else:
        parts.append("显示信号图例 = 关")
    # 显示网格：开关量，if/else 分支
    _v = _get(values, "Show grid")
    if _v is None:
        parts.append("显示内部网格线 = 开")
    elif _on(_v):
        parts.append("显示内部网格线 = 开")
    else:
        parts.append("显示内部网格线 = 关")
    # 绘制幅值-相位图：开关量，if/else 分支
    _v = _get(values, "Plot as magnitude-phase")
    if _v is None:
        parts.append("将画面拆分为幅值图和相位图 = 关")
    elif _on(_v):
        parts.append("将画面拆分为幅值图和相位图 = 开")
    else:
        parts.append("将画面拆分为幅值图和相位图 = 关")
    # 显示网格：选择量，按文档取值分支
    _v = _get(values, "Display Grid")
    if _v is None:
        parts.append("显示布局 1×1 = 画面")
    elif _same(_v, "display"):
        parts.append("显示布局 1×1 = 画面")
    elif _same(_v, "an arrangement of m -by- n axes"):
        parts.append("显示布局 1×1 = m × n 个坐标区")
    else:
        parts.append("显示布局 1×1 = " + _one(_v))
    # 停靠：选择量，按文档取值分支
    _v = _get(values, "Dock")
    if _v is None:
        parts.append("将示波器停靠到示波器容器中 = 停靠示波器")
    elif _same(_v, "Scope"):
        parts.append("将示波器停靠到示波器容器中 = 停靠示波器")
    elif _same(_v, "Dock All Scopes"):
        parts.append("将示波器停靠到示波器容器中 = 停靠所有示波器")
    else:
        parts.append("将示波器停靠到示波器容器中 = " + _one(_v))
    # 取消停靠：选择量，按文档取值分支
    _v = _get(values, "Undock")
    if _v is None:
        parts.append("从示波器容器取消停靠示波器 = 取消停靠")
    elif _same(_v, "Undock"):
        parts.append("从示波器容器取消停靠示波器 = 取消停靠")
    elif _same(_v, "Undock All"):
        parts.append("从示波器容器取消停靠示波器 = 全部取消停靠")
    else:
        parts.append("从示波器容器取消停靠示波器 = " + _one(_v))
    # 新示波器打开时停靠：开关量，if/else 分支
    _v = _get(values, "Dock New Scopes on Open")
    if _v is None:
        parts.append("在新示波器打开时将其添加到容器 = 关")
    elif _on(_v):
        parts.append("在新示波器打开时将其添加到容器 = 开")
    else:
        parts.append("在新示波器打开时将其添加到容器 = 关")

