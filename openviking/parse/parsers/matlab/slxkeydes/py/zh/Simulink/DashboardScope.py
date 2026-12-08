# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Dashboard/Dashboard_Scope.md
"""块描述：DashboardScope（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DashboardScope"
TITLE = "Dashboard Scope"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Dashboard/Dashboard_Scope.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "仿真期间跟踪示波器显示画面上的信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Dashboard Scope 模块在波形视图上绘制仿真过程中的连接信号。您可以将 Dashboard Scope 模块与其他 Dashboard 模块结合使用，为您的模型构建包含各种控件和指示器的交互式仪表板。连接到 Dashboard Scope 模块的信号记录到仿真数据检查器，以便在仿真期间或仿真后进行分析。Dashboard Scope 模块可以显示 Simulink® 支持的任何数据类型的信号，包括枚举数据类型，以及来自数组或总线的多达 8 个信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "连接", "要连接和显示的信号 信号连接选项", "value", None),
    ("Line Style", "线型", "连接的信号的线型和颜色 线型和颜色选项", "value", None),
    ("Time Span", "时间跨度", "时间轴跨度", "value", "auto"),
    ("Update Mode", "更新模式", "显示更新行为", "choice", "Wrap"),
    ("Min", "最小值", "垂直轴最小值", "value", "-3"),
    ("Max", "最大值", "垂直轴最大值", "value", "3"),
    ("Normalize y-axis limits", "归一化 y 轴范围", "归一化 y 轴的选项", "toggle", "off"),
    ("Scale axes limits at stop", "停止时缩放坐标区范围", "仿真停止时执行适应视图的选项", "toggle", "on"),
    ("Show \"Double-click to connect\" message", "显示 \"双击以连接\" 消息", "连接说明可见性", "toggle", "on"),
    ("Ticks", "刻度", "坐标轴刻度位置", "choice", "Outside"),
    ("Tick Labels", "刻度标签", "刻度标签可见性", "choice", "All"),
    ("Legend", "图例", "图例位置", "choice", "Top"),
    ("Horizontal", "水平", "水平网格线可见性", "toggle", "on"),
    ("Vertical", "垂直", "垂直网格线可见性", "toggle", "on"),
    ("Border", "边框", "绘图边框可见性", "toggle", "on"),
    ("Markers", "标记", "显示信号数据标记的选项", "toggle", "off"),
    ("Foreground Color", "前景颜色", "网格线颜色 [r g b] 向量", "value", None),
    ("Font Color", "字体颜色", "刻度和刻度标签颜色 [r g b] 向量", "value", None),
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
    # 连接：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("要连接和显示的信号 信号连接选项 = " + _one(_v))
    # 线型：要填值或数据，取实例值或占位符
    _v = _get(values, "Line Style")
    if _v not in (None, ''):
        parts.append("连接的信号的线型和颜色 线型和颜色选项 = " + _one(_v))
    # 时间跨度：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Span")
    if _v in (None, ''):
        parts.append("时间轴跨度 = auto")
    else:
        parts.append("时间轴跨度 = " + _one(_v))
    # 更新模式：选择量，按文档取值分支
    _v = _get(values, "Update Mode")
    if _v is None:
        parts.append("显示更新行为 = Wrap")
    elif _same(_v, "Wrap"):
        parts.append("显示更新行为 = Wrap")
    elif _same(_v, "Scroll"):
        parts.append("显示更新行为 = Scroll")
    else:
        parts.append("显示更新行为 = " + _one(_v))
    # 最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Min")
    if _v in (None, ''):
        parts.append("垂直轴最小值 = -3")
    else:
        parts.append("垂直轴最小值 = " + _one(_v))
    # 最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Max")
    if _v in (None, ''):
        parts.append("垂直轴最大值 = 3")
    else:
        parts.append("垂直轴最大值 = " + _one(_v))
    # 归一化 y 轴范围：开关量，if/else 分支
    _v = _get(values, "Normalize y-axis limits")
    if _v is None:
        parts.append("归一化 y 轴的选项 = 关")
    elif _on(_v):
        parts.append("归一化 y 轴的选项 = 开")
    else:
        parts.append("归一化 y 轴的选项 = 关")
    # 停止时缩放坐标区范围：开关量，if/else 分支
    _v = _get(values, "Scale axes limits at stop")
    if _v is None:
        parts.append("仿真停止时执行适应视图的选项 = 开")
    elif _on(_v):
        parts.append("仿真停止时执行适应视图的选项 = 开")
    else:
        parts.append("仿真停止时执行适应视图的选项 = 关")
    # 显示 "双击以连接" 消息：开关量，if/else 分支
    _v = _get(values, "Show \"Double-click to connect\" message")
    if _v is None:
        parts.append("连接说明可见性 = 开")
    elif _on(_v):
        parts.append("连接说明可见性 = 开")
    else:
        parts.append("连接说明可见性 = 关")
    # 刻度：选择量，按文档取值分支
    _v = _get(values, "Ticks")
    if _v is None:
        parts.append("坐标轴刻度位置 = 外部")
    elif _same(_v, "Outside"):
        parts.append("坐标轴刻度位置 = 外部")
    elif _same(_v, "Inside"):
        parts.append("坐标轴刻度位置 = 内部")
    elif _same(_v, "None"):
        parts.append("坐标轴刻度位置 = 无")
    else:
        parts.append("坐标轴刻度位置 = " + _one(_v))
    # 刻度标签：选择量，按文档取值分支
    _v = _get(values, "Tick Labels")
    if _v is None:
        parts.append("刻度标签可见性 = 全部")
    elif _same(_v, "All"):
        parts.append("刻度标签可见性 = 全部")
    elif _same(_v, "T-Axis"):
        parts.append("刻度标签可见性 = T 轴")
    elif _same(_v, "Y-Axis"):
        parts.append("刻度标签可见性 = Y 轴")
    elif _same(_v, "None"):
        parts.append("刻度标签可见性 = 无")
    else:
        parts.append("刻度标签可见性 = " + _one(_v))
    # 图例：选择量，按文档取值分支
    _v = _get(values, "Legend")
    if _v is None:
        parts.append("图例位置 = 顶端")
    elif _same(_v, "Top"):
        parts.append("图例位置 = 顶端")
    elif _same(_v, "Right"):
        parts.append("图例位置 = 右侧")
    elif _same(_v, "Inside top"):
        parts.append("图例位置 = 内部顶端")
    elif _same(_v, "Inside right"):
        parts.append("图例位置 = 内部右侧")
    elif _same(_v, "Hide"):
        parts.append("图例位置 = 隐藏")
    else:
        parts.append("图例位置 = " + _one(_v))
    # 水平：开关量，if/else 分支
    _v = _get(values, "Horizontal")
    if _v is None:
        parts.append("水平网格线可见性 = 开")
    elif _on(_v):
        parts.append("水平网格线可见性 = 开")
    else:
        parts.append("水平网格线可见性 = 关")
    # 垂直：开关量，if/else 分支
    _v = _get(values, "Vertical")
    if _v is None:
        parts.append("垂直网格线可见性 = 开")
    elif _on(_v):
        parts.append("垂直网格线可见性 = 开")
    else:
        parts.append("垂直网格线可见性 = 关")
    # 边框：开关量，if/else 分支
    _v = _get(values, "Border")
    if _v is None:
        parts.append("绘图边框可见性 = 开")
    elif _on(_v):
        parts.append("绘图边框可见性 = 开")
    else:
        parts.append("绘图边框可见性 = 关")
    # 标记：开关量，if/else 分支
    _v = _get(values, "Markers")
    if _v is None:
        parts.append("显示信号数据标记的选项 = 关")
    elif _on(_v):
        parts.append("显示信号数据标记的选项 = 开")
    else:
        parts.append("显示信号数据标记的选项 = 关")
    # 前景颜色：要填值或数据，取实例值或占位符
    _v = _get(values, "Foreground Color")
    if _v not in (None, ''):
        parts.append("网格线颜色 [r g b] 向量 = " + _one(_v))
    # 字体颜色：要填值或数据，取实例值或占位符
    _v = _get(values, "Font Color")
    if _v not in (None, ''):
        parts.append("刻度和刻度标签颜色 [r g b] 向量 = " + _one(_v))

