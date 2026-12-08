# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Dashboard/Callback_Button.md
"""块描述：CustomCallbackButton（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CustomCallbackButton"
TITLE = "Callback Button"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Dashboard/Callback_Button.md",
    "Simulink/Dashboard/Customizable Blocks/Callback_Button.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用按钮执行 MATLAB 代码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Callback Button 模块响应单击（立即释放指针）或按下（延迟释放指针）运行 MATLAB® 代码。可以为单击指定与按下不同的代码。按下按钮时，代码在指定时间跨度后执行，或按指定时间间隔执行。可以自定义 Callback Button 模块的外观，使其看起来像真实系统中的按钮。将 Callback Button 模块与其他仪表板模块配合使用，创建交互式仪表板来控制模型。 当 Callback Button 模块处于*活动*状态时，可以与模块所代表的控件交互。"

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
    ("Button Type", "Button Type", "按钮对点击的响应", "choice", "Momentary"),
    ("Text", "Text", "按钮标签文本", "value", "'Callback Button'"),
    ("Lock Aspect Ratio", "Lock Aspect Ratio", "用于保持模块宽高比的选项", "toggle", "on"),
    ("ClickFcn", "ClickFcn", "响应点击而执行的 MATLAB 代码 MATLAB code", "value", None),
    ("PressFcn", "PressFcn", "响应按下而执行的 MATLAB 代码 MATLAB code", "value", None),
    ("Press Delay (ms)", "Press Delay (ms)", "为触发按下而按住按钮的时间", "value", "500"),
    ("Repeat Interval (ms)", "Repeat Interval (ms)", "重复执行", "value", "PressFcn code 0"),
    ("Select State", "Select State", "要配置的状态选择", "choice", "Default"),
    ("Color", "Color", "标签字体颜色 [r g b] vector", "value", None),
    ("Horizontal Alignment", "Horizontal Alignment", "标签和图标对与模块的水平对齐", "choice", "Left"),
    ("Vertical Alignment", "Vertical Alignment", "标签和图标对与模块的垂直对齐", "choice", "Center"),
    ("Icon and Label X Offset", "Icon and Label X Offset", "图标和标签对相对于模块的水平偏移", "value", "0"),
    ("Icon and Label Y Offset", "Icon and Label Y Offset", "图标和标签对相对于模块的垂直偏移", "value", "0"),
    ("Icon Placement", "Icon Placement", "图标相对于标签的位置", "choice", "Left"),
    ("Icon Width", "Icon Width", "图标宽度 scalar", "value", None),
    ("Icon Height", "Icon Height", "图标高度 scalar", "value", None),
    ("Image X Offset", "Image X Offset", "图像左边缘相对于模块左边缘的水平偏移 scalar", "value", None),
    ("Image Y Offset", "Image Y Offset", "图像上边缘相对于模块上边缘的垂直偏移 scalar", "value", None),
    ("Image Width", "Image Width", "图像宽度 scalar", "value", None),
    ("Image Height", "Image Height", "图像高度 scalar", "value", None),
    ("Use Background Color", "Use Background Color", "用于为按钮指定纯色背景颜色的选项", "toggle", "on"),
    ("Opacity", "Opacity", "按钮背景不透明度", "value", "1"),
    ("Corner Radius", "Corner Radius", "按钮背景颜色区域的圆角半径 scalar", "value", None),
    ("X Offset", "X Offset", "前景图像左边缘相对于模块左边缘的水平偏移 scalar", "value", None),
    ("Y Offset", "Y Offset", "前景图像上边缘相对于模块上边缘的垂直偏移 scalar", "value", None),
    ("Width", "Width", "前景图像宽度 scalar", "value", None),
    ("Height", "Height", "前景图像高度 scalar", "value", None),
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
    # Button Type：选择量，按文档取值分支
    _v = _get(values, "Button Type")
    if _v is None:
        parts.append("按钮对点击的响应 = Momentary")
    elif _same(_v, "Momentary"):
        parts.append("按钮对点击的响应 = Momentary")
    elif _same(_v, "Latch"):
        parts.append("按钮对点击的响应 = Latch")
    else:
        parts.append("按钮对点击的响应 = " + _one(_v))
    # Text：要填值或数据，取实例值或占位符
    _v = _get(values, "Text")
    if _v in (None, ''):
        parts.append("按钮标签文本 = 'Callback Button'")
    else:
        parts.append("按钮标签文本 = " + _one(_v))
    # Lock Aspect Ratio：开关量，if/else 分支
    _v = _get(values, "Lock Aspect Ratio")
    if _v is None:
        parts.append("用于保持模块宽高比的选项 = 开")
    elif _on(_v):
        parts.append("用于保持模块宽高比的选项 = 开")
    else:
        parts.append("用于保持模块宽高比的选项 = 关")
    # ClickFcn：要填值或数据，取实例值或占位符
    _v = _get(values, "ClickFcn")
    if _v not in (None, ''):
        parts.append("响应点击而执行的 MATLAB 代码 MATLAB code = " + _one(_v))
    # PressFcn：要填值或数据，取实例值或占位符
    _v = _get(values, "PressFcn")
    if _v not in (None, ''):
        parts.append("响应按下而执行的 MATLAB 代码 MATLAB code = " + _one(_v))
    # Press Delay (ms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Press Delay (ms)")
    if _v in (None, ''):
        parts.append("为触发按下而按住按钮的时间 = 500")
    else:
        parts.append("为触发按下而按住按钮的时间 = " + _one(_v))
    # Repeat Interval (ms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Repeat Interval (ms)")
    if _v in (None, ''):
        parts.append("重复执行 = PressFcn 代码的时间间隔 0")
    else:
        parts.append("重复执行 = " + _one(_v))
    # Select State：选择量，按文档取值分支
    _v = _get(values, "Select State")
    if _v is None:
        parts.append("要配置的状态选择 = Default")
    elif _same(_v, "Default"):
        parts.append("要配置的状态选择 = Default")
    elif _same(_v, "Pressed"):
        parts.append("要配置的状态选择 = Pressed")
    elif _same(_v, "Latched"):
        parts.append("要配置的状态选择 = Latched")
    elif _same(_v, "Latched and Pressed"):
        parts.append("要配置的状态选择 = Latched and Pressed")
    else:
        parts.append("要配置的状态选择 = " + _one(_v))
    # Color：要填值或数据，取实例值或占位符
    _v = _get(values, "Color")
    if _v not in (None, ''):
        parts.append("标签字体颜色 [r g b] vector = " + _one(_v))
    # Horizontal Alignment：选择量，按文档取值分支
    _v = _get(values, "Horizontal Alignment")
    if _v is None:
        parts.append("标签和图标对与模块的水平对齐 = Left")
    elif _same(_v, "Left"):
        parts.append("标签和图标对与模块的水平对齐 = Left")
    elif _same(_v, "Center"):
        parts.append("标签和图标对与模块的水平对齐 = Center")
    elif _same(_v, "Right"):
        parts.append("标签和图标对与模块的水平对齐 = Right")
    else:
        parts.append("标签和图标对与模块的水平对齐 = " + _one(_v))
    # Vertical Alignment：选择量，按文档取值分支
    _v = _get(values, "Vertical Alignment")
    if _v is None:
        parts.append("标签和图标对与模块的垂直对齐 = Center")
    elif _same(_v, "Center"):
        parts.append("标签和图标对与模块的垂直对齐 = Center")
    elif _same(_v, "Bottom"):
        parts.append("标签和图标对与模块的垂直对齐 = Bottom")
    elif _same(_v, "Top"):
        parts.append("标签和图标对与模块的垂直对齐 = Top")
    else:
        parts.append("标签和图标对与模块的垂直对齐 = " + _one(_v))
    # Icon and Label X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon and Label X Offset")
    if _v in (None, ''):
        parts.append("图标和标签对相对于模块的水平偏移 = 0")
    else:
        parts.append("图标和标签对相对于模块的水平偏移 = " + _one(_v))
    # Icon and Label Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon and Label Y Offset")
    if _v in (None, ''):
        parts.append("图标和标签对相对于模块的垂直偏移 = 0")
    else:
        parts.append("图标和标签对相对于模块的垂直偏移 = " + _one(_v))
    # Icon Placement：选择量，按文档取值分支
    _v = _get(values, "Icon Placement")
    if _v is None:
        parts.append("图标相对于标签的位置 = Left")
    elif _same(_v, "Left"):
        parts.append("图标相对于标签的位置 = Left")
    elif _same(_v, "Top"):
        parts.append("图标相对于标签的位置 = Top")
    elif _same(_v, "Right"):
        parts.append("图标相对于标签的位置 = Right")
    elif _same(_v, "Bottom"):
        parts.append("图标相对于标签的位置 = Bottom")
    else:
        parts.append("图标相对于标签的位置 = " + _one(_v))
    # Icon Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon Width")
    if _v not in (None, ''):
        parts.append("图标宽度 scalar = " + _one(_v))
    # Icon Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon Height")
    if _v not in (None, ''):
        parts.append("图标高度 scalar = " + _one(_v))
    # Image X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Image X Offset")
    if _v not in (None, ''):
        parts.append("图像左边缘相对于模块左边缘的水平偏移 scalar = " + _one(_v))
    # Image Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Image Y Offset")
    if _v not in (None, ''):
        parts.append("图像上边缘相对于模块上边缘的垂直偏移 scalar = " + _one(_v))
    # Image Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Image Width")
    if _v not in (None, ''):
        parts.append("图像宽度 scalar = " + _one(_v))
    # Image Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Image Height")
    if _v not in (None, ''):
        parts.append("图像高度 scalar = " + _one(_v))
    # Use Background Color：开关量，if/else 分支
    _v = _get(values, "Use Background Color")
    if _v is None:
        parts.append("用于为按钮指定纯色背景颜色的选项 = 开")
    elif _on(_v):
        parts.append("用于为按钮指定纯色背景颜色的选项 = 开")
    else:
        parts.append("用于为按钮指定纯色背景颜色的选项 = 关")
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("按钮背景不透明度 = 1")
    else:
        parts.append("按钮背景不透明度 = " + _one(_v))
    # Corner Radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Corner Radius")
    if _v not in (None, ''):
        parts.append("按钮背景颜色区域的圆角半径 scalar = " + _one(_v))
    # X Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "X Offset")
    if _v not in (None, ''):
        parts.append("前景图像左边缘相对于模块左边缘的水平偏移 scalar = " + _one(_v))
    # Y Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Y Offset")
    if _v not in (None, ''):
        parts.append("前景图像上边缘相对于模块上边缘的垂直偏移 scalar = " + _one(_v))
    # Width：要填值或数据，取实例值或占位符
    _v = _get(values, "Width")
    if _v not in (None, ''):
        parts.append("前景图像宽度 scalar = " + _one(_v))
    # Height：要填值或数据，取实例值或占位符
    _v = _get(values, "Height")
    if _v not in (None, ''):
        parts.append("前景图像高度 scalar = " + _one(_v))

