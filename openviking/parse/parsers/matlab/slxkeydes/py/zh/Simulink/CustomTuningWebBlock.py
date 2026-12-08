# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Dashboard/Customizable Blocks/Horizontal_Slider.md
"""块描述：CustomTuningWebBlock（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CustomTuningWebBlock"
TITLE = "Horizontal Slider"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Dashboard/Customizable Blocks/Horizontal_Slider.md",
    "Simulink/Dashboard/Customizable Blocks/Vertical_Slider.md",
    "Simulink/Dashboard/Customizable Blocks/Check_Box.md",
    "Simulink/Dashboard/Customizable Blocks/Combo_Box.md",
    "Simulink/Dashboard/Customizable Blocks/Knob.md",
    "Simulink/Dashboard/Customizable Blocks/Push_Button.md",
    "Simulink/Dashboard/Customizable Blocks/Radio_Button.md",
    "Simulink/Dashboard/Customizable Blocks/Rocker_Switch.md",
    "Simulink/Dashboard/Customizable Blocks/Rotary_Switch.md",
    "Simulink/Dashboard/Customizable Blocks/Slider_Switch.md",
    "Simulink/Dashboard/Customizable Blocks/Toggle_Switch.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用具有可自定义外观的水平滑块更改参数或变量值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Horizontal Slider 模块在仿真期间调节变量或模块参数的值。您可以自定义 Horizontal Slider 模块的外观，使其看起来像真实系统中的控件。您可以调整刻度范围和刻度值，以适合要调节的值所需的范围。将 Horizontal Slider 模块与其他仪表板模块一起使用，可创建用于控制模型的交互式仪表板。 要在仿真运行时调节值，请使用指针将手柄拖动到目标刻度值，以将连接的变量或模块参数设置为该值。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "Connection", "要连接的模块参数值 parameter value connection options", "value", None),
    ("Minimum", "Minimum", "最小刻度线值", "value", "0"),
    ("Maximum", "Maximum", "最大刻度标记值", "value", "100"),
    ("Tick Interval", "Tick Interval", "主刻度标记之间的间隔", "value", "auto"),
    ("Scale Direction", "Scale Direction", "刻度值递增方向", "choice", "'Left to right'"),
    ("Label", "Label", "显示所连接元素名称的标签位置", "choice", "Hide"),
    ("Lock Aspect Ratio", "Lock Aspect Ratio", "用于保持模块宽高比的选项", "toggle", "on"),
    ("Origin", "Origin", "刻度上的值，手柄从该值处移动，值条从该值处增长", "value", "auto"),
    ("X Offset", "X Offset", "刻度边界框左边缘相对于模块左边缘的水平偏移 scalar", "value", None),
    ("Y Offset", "Y Offset", "刻度边界框上边缘相对于模块上边缘的垂直偏移 scalar", "value", None),
    ("Width", "Width", "刻度宽度 scalar", "value", None),
    ("Height", "Height", "刻度高度 scalar", "value", None),
    ("Tick Color", "Tick Color", "刻度线、跨度线和模块名称的颜色 [r g b] vector", "value", None),
    ("Label Color", "Label Color", "刻度标签字体颜色 [r g b] vector", "value", None),
    ("Label Offset", "Label Offset", "刻度标签与刻度线自由端之间的垂直距离", "value", "0.3"),
    ("Offset from Scale", "Offset from Scale", "值条顶边相对于跨度线的距离", "value", "0"),
    ("Size", "Size", "值条厚度 scalar", "value", None),
    ("Use Background Color", "Use Background Color", "用于指定纯色模块背景色的选项", "toggle", "off"),
    ("Color", "Color", "模块背景色 [r g b] vector", "value", None),
    ("Opacity", "Opacity", "模块背景不透明度", "value", "1"),
    ("Corner Radius", "Corner Radius", "具有模块背景色的区域的圆角半径 scalar", "value", None),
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
    # Connection：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("要连接的模块参数值 parameter value connection options = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("最小刻度线值 = 0")
    else:
        parts.append("最小刻度线值 = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("最大刻度标记值 = 100")
    else:
        parts.append("最大刻度标记值 = " + _one(_v))
    # Tick Interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Tick Interval")
    if _v in (None, ''):
        parts.append("主刻度标记之间的间隔 = auto")
    else:
        parts.append("主刻度标记之间的间隔 = " + _one(_v))
    # Scale Direction：选择量，按文档取值分支
    _v = _get(values, "Scale Direction")
    if _v is None:
        parts.append("刻度值递增方向 = 'Left to right'")
    elif _same(_v, "'Left to right'"):
        parts.append("刻度值递增方向 = 'Left to right'")
    elif _same(_v, "'Right to left'"):
        parts.append("刻度值递增方向 = 'Right to left'")
    else:
        parts.append("刻度值递增方向 = " + _one(_v))
    # Label：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("显示所连接元素名称的标签位置 = Hide")
    elif _same(_v, "Hide"):
        parts.append("显示所连接元素名称的标签位置 = Hide")
    elif _same(_v, "Bottom"):
        parts.append("显示所连接元素名称的标签位置 = Bottom")
    elif _same(_v, "Top"):
        parts.append("显示所连接元素名称的标签位置 = Top")
    else:
        parts.append("显示所连接元素名称的标签位置 = " + _one(_v))
    # Lock Aspect Ratio：开关量，if/else 分支
    _v = _get(values, "Lock Aspect Ratio")
    if _v is None:
        parts.append("用于保持模块宽高比的选项 = 开")
    elif _on(_v):
        parts.append("用于保持模块宽高比的选项 = 开")
    else:
        parts.append("用于保持模块宽高比的选项 = 关")
    # Origin：要填值或数据，取实例值或占位符
    _v = _get(values, "Origin")
    if _v in (None, ''):
        parts.append("刻度上的值，手柄从该值处移动，值条从该值处增长 = auto")
    else:
        parts.append("刻度上的值，手柄从该值处移动，值条从该值处增长 = " + _one(_v))
    # X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "X Offset")
    if _v not in (None, ''):
        parts.append("刻度边界框左边缘相对于模块左边缘的水平偏移 scalar = " + _one(_v))
    # Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Y Offset")
    if _v not in (None, ''):
        parts.append("刻度边界框上边缘相对于模块上边缘的垂直偏移 scalar = " + _one(_v))
    # Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Width")
    if _v not in (None, ''):
        parts.append("刻度宽度 scalar = " + _one(_v))
    # Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Height")
    if _v not in (None, ''):
        parts.append("刻度高度 scalar = " + _one(_v))
    # Tick Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Tick Color")
    if _v not in (None, ''):
        parts.append("刻度线、跨度线和模块名称的颜色 [r g b] vector = " + _one(_v))
    # Label Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Label Color")
    if _v not in (None, ''):
        parts.append("刻度标签字体颜色 [r g b] vector = " + _one(_v))
    # Label Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Label Offset")
    if _v in (None, ''):
        parts.append("刻度标签与刻度线自由端之间的垂直距离 = 0.3")
    else:
        parts.append("刻度标签与刻度线自由端之间的垂直距离 = " + _one(_v))
    # Offset from Scale：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset from Scale")
    if _v in (None, ''):
        parts.append("值条顶边相对于跨度线的距离 = 0")
    else:
        parts.append("值条顶边相对于跨度线的距离 = " + _one(_v))
    # Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Size")
    if _v not in (None, ''):
        parts.append("值条厚度 scalar = " + _one(_v))
    # Use Background Color：开关量，if/else 分支
    _v = _get(values, "Use Background Color")
    if _v is None:
        parts.append("用于指定纯色模块背景色的选项 = 关")
    elif _on(_v):
        parts.append("用于指定纯色模块背景色的选项 = 开")
    else:
        parts.append("用于指定纯色模块背景色的选项 = 关")
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v not in (None, ''):
        parts.append("模块背景色 [r g b] vector = " + _one(_v))
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("模块背景不透明度 = 1")
    else:
        parts.append("模块背景不透明度 = " + _one(_v))
    # Corner Radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Corner Radius")
    if _v not in (None, ''):
        parts.append("具有模块背景色的区域的圆角半径 scalar = " + _one(_v))

