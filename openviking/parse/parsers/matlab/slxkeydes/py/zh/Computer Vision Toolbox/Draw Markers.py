# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Text & Graphics/Draw_Markers.md
"""块描述：Draw Markers（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Draw Markers"
TITLE = "Draw Markers"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Text & Graphics/Draw_Markers.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在图像上绘制标记"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Draw Markers 模块通过覆盖输入图像中的像素值，在图像或视频帧上绘制标记。这会将标记嵌入输出图像中。该模块支持五种标记类型：Circle、X-mark、Plus、Star 和 Square。 该模块使用 Bresenham 圆绘制算法绘制圆，并使用 Bresenham 线绘制算法绘制所有其他标记。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "输入图像 matrix | array"),
    ("R", "input", "图像的红色分量 matrix"),
    ("G", "input", "图像的绿色分量 matrix"),
    ("B", "input", "图像的蓝色分量 matrix"),
    ("Pts", "input", "标记坐标 vector | matrix"),
    ("Clr", "input", "标记颜色 scalar | vector | matrix"),
    ("ROI", "input", "感兴趣区域 vector"),
    ("Port_1", "output", "输出图像 matrix | array"),
    ("R", "output", "输出图像的红色分量 matrix"),
    ("G", "output", "输出图像的绿色分量 matrix"),
    ("B", "output", "输出图像的蓝色分量 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Marker shape", "Marker shape", "标记形状", "choice", "Circle"),
    ("Marker size", "Marker size", "标记大小", "value", "3"),
    ("Filled", "Filled", "填充标记", "toggle", "off"),
    ("Border color source", "Border color source", "标记边框的颜色源", "choice", "Specify via dialog"),
    ("Border color", "Border color", "标记的颜色值", "choice", "Black"),
    ("Fill color source", "Fill color source", "填充标记的颜色源", "choice", "Specify via dialog"),
    ("Fill color", "Fill color", "填充标记的颜色值", "choice", "Black"),
    ("Opacity factor (between 0 and 1)", "Opacity factor (between 0 and 1)", "不透明度因子", "value", "0.6"),
    ("Color value(s)", "Color value(s)", "用户指定的颜色值", "value", "[200 255 100]"),
    ("Draw Markers in", "Draw Markers in", "标记区域", "choice", "Entire image"),
    ("Use antialiasing", "Use antialiasing", "平滑算法", "toggle", "off"),
    ("Image signal", "Image signal", "RGB 图像的端口配置", "choice", "One multidimensional signal"),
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
    # Marker shape：选择量，按文档取值分支
    _v = _get(values, "Marker shape")
    if _v is None:
        parts.append("标记形状 = Circle")
    elif _same(_v, "Circle"):
        parts.append("标记形状 = Circle")
    elif _same(_v, "X-mark"):
        parts.append("标记形状 = X-mark")
    elif _same(_v, "Plus"):
        parts.append("标记形状 = Plus")
    elif _same(_v, "Star"):
        parts.append("标记形状 = Star")
    elif _same(_v, "Square"):
        parts.append("标记形状 = Square")
    else:
        parts.append("标记形状 = " + _one(_v))
    # Marker size：要填值或数据，取实例值或占位符
    _v = _get(values, "Marker size")
    if _v in (None, ''):
        parts.append("标记大小 = 3")
    else:
        parts.append("标记大小 = " + _one(_v))
    # Filled：开关量，if/else 分支
    _v = _get(values, "Filled")
    if _v is None:
        parts.append("填充标记 = 关")
    elif _on(_v):
        parts.append("填充标记 = 开")
    else:
        parts.append("填充标记 = 关")
    # Border color source：选择量，按文档取值分支
    _v = _get(values, "Border color source")
    if _v is None:
        parts.append("标记边框的颜色源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("标记边框的颜色源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("标记边框的颜色源 = Input port")
    else:
        parts.append("标记边框的颜色源 = " + _one(_v))
    # Border color：选择量，按文档取值分支
    _v = _get(values, "Border color")
    if _v is None:
        parts.append("标记的颜色值 = Black")
    elif _same(_v, "Black"):
        parts.append("标记的颜色值 = Black")
    elif _same(_v, "White"):
        parts.append("标记的颜色值 = White")
    elif _same(_v, "User-specified value"):
        parts.append("标记的颜色值 = User-specified value")
    else:
        parts.append("标记的颜色值 = " + _one(_v))
    # Fill color source：选择量，按文档取值分支
    _v = _get(values, "Fill color source")
    if _v is None:
        parts.append("填充标记的颜色源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("填充标记的颜色源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("填充标记的颜色源 = Input port")
    else:
        parts.append("填充标记的颜色源 = " + _one(_v))
    # Fill color：选择量，按文档取值分支
    _v = _get(values, "Fill color")
    if _v is None:
        parts.append("填充标记的颜色值 = Black")
    elif _same(_v, "Black"):
        parts.append("填充标记的颜色值 = Black")
    elif _same(_v, "White"):
        parts.append("填充标记的颜色值 = White")
    elif _same(_v, "User-specified value"):
        parts.append("填充标记的颜色值 = User-specified value")
    else:
        parts.append("填充标记的颜色值 = " + _one(_v))
    # Opacity factor (between 0 and 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity factor (between 0 and 1)")
    if _v in (None, ''):
        parts.append("不透明度因子 = 0.6")
    else:
        parts.append("不透明度因子 = " + _one(_v))
    # Color value(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Color value(s)")
    if _v in (None, ''):
        parts.append("用户指定的颜色值 = [200 255 100]")
    else:
        parts.append("用户指定的颜色值 = " + _one(_v))
    # Draw Markers in：选择量，按文档取值分支
    _v = _get(values, "Draw Markers in")
    if _v is None:
        parts.append("标记区域 = Entire image")
    elif _same(_v, "Entire image"):
        parts.append("标记区域 = Entire image")
    elif _same(_v, "Specify region of interest via port"):
        parts.append("标记区域 = Specify region of interest via port")
    else:
        parts.append("标记区域 = " + _one(_v))
    # Use antialiasing：开关量，if/else 分支
    _v = _get(values, "Use antialiasing")
    if _v is None:
        parts.append("平滑算法 = 关")
    elif _on(_v):
        parts.append("平滑算法 = 开")
    else:
        parts.append("平滑算法 = 关")
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("RGB 图像的端口配置 = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("RGB 图像的端口配置 = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("RGB 图像的端口配置 = Separate color signals")
    else:
        parts.append("RGB 图像的端口配置 = " + _one(_v))

