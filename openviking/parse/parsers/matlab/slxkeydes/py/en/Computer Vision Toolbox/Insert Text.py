# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Text & Graphics/Insert_Text.md
"""块描述：Insert Text（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Insert Text"
TITLE = "Insert Text"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Text & Graphics/Insert_Text.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Draw text on images or video frames"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Insert Text block draws formatted text on an input image or video stream. The block produces stylized text bitmaps using the open-source font engine Free Type 2.3.5 library."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Input image matrix | array"),
    ("R", "input", "Red color component of input image matrix | array"),
    ("G", "input", "Green color component of input image matrix | array"),
    ("B", "input", "Blue color component of input image matrix | array"),
    ("Select", "input", "Select the display text positive integer"),
    ("Color", "input", "Text color value scalar | vector | matrix"),
    ("Location", "input", "Location index vector | matrix"),
    ("Opacity", "input", "Opacity factor scalar | vector"),
    ("Variables", "input", "Text variable values scalar | vector"),
    ("Port_1", "output", "Output image matrix | array"),
    ("R", "output", "Red color component of output image matrix | array"),
    ("G", "output", "Green color component of output image matrix | array"),
    ("B", "output", "Blue color component of output image matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Text", "Text", "Text to insert", "value", "'Text'"),
    ("Color value source", "Color value source", "Source of text color", "choice", "Specify via dialog"),
    ("Color value", "Color value", "Text color value", "value", "[0 0 0]"),
    ("Location source", "Location source", "Source of location indices", "choice", "Specify via dialog"),
    ("Location [x y]", "Location [x y]", "Text location index", "value", "[1,1]"),
    ("Opacity source", "Opacity source", "Source of opacity factor", "choice", "Specify via dialog"),
    ("Opacity", "Opacity", "Opacity factor", "value", "1"),
    ("Image signal", "Image signal", "Input and output signal format", "choice", "One multidimensional signal"),
    ("Input image is transposed (data order is row major)", "Input image is transposed (data order is row major)", "Mirror text and text location", "toggle", "off"),
    ("Font face", "Font face", "Font of text", "value", "LucidaSansRegular"),
    ("Font size (points)", "Font size (points)", "Font size", "value", "12"),
    ("Anti-aliased", "Anti-aliased", "Smooth text edges", "toggle", "on"),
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
    # Text：要填值或数据，取实例值或占位符
    _v = _get(values, "Text")
    if _v in (None, ''):
        parts.append("Text to insert = 'Text'")
    else:
        parts.append("Text to insert = " + _one(_v))
    # Color value source：选择量，按文档取值分支
    _v = _get(values, "Color value source")
    if _v is None:
        parts.append("Source of text color = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of text color = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of text color = Input port")
    else:
        parts.append("Source of text color = " + _one(_v))
    # Color value：要填值或数据，取实例值或占位符
    _v = _get(values, "Color value")
    if _v in (None, ''):
        parts.append("Text color value = [0 0 0]")
    else:
        parts.append("Text color value = " + _one(_v))
    # Location source：选择量，按文档取值分支
    _v = _get(values, "Location source")
    if _v is None:
        parts.append("Source of location indices = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of location indices = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of location indices = Input port")
    else:
        parts.append("Source of location indices = " + _one(_v))
    # Location [x y]：要填值或数据，取实例值或占位符
    _v = _get(values, "Location [x y]")
    if _v in (None, ''):
        parts.append("Text location index = [1,1]")
    else:
        parts.append("Text location index = " + _one(_v))
    # Opacity source：选择量，按文档取值分支
    _v = _get(values, "Opacity source")
    if _v is None:
        parts.append("Source of opacity factor = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source of opacity factor = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of opacity factor = Input port")
    else:
        parts.append("Source of opacity factor = " + _one(_v))
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("Opacity factor = 1")
    else:
        parts.append("Opacity factor = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("Input and output signal format = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("Input and output signal format = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("Input and output signal format = Separate color signals")
    else:
        parts.append("Input and output signal format = " + _one(_v))
    # Input image is transposed (data order is row major)：开关量，if/else 分支
    _v = _get(values, "Input image is transposed (data order is row major)")
    if _v is None:
        parts.append("Mirror text and text location = off")
    elif _on(_v):
        parts.append("Mirror text and text location = on")
    else:
        parts.append("Mirror text and text location = off")
    # Font face：要填值或数据，取实例值或占位符
    _v = _get(values, "Font face")
    if _v in (None, ''):
        parts.append("Font of text = LucidaSansRegular")
    else:
        parts.append("Font of text = " + _one(_v))
    # Font size (points)：要填值或数据，取实例值或占位符
    _v = _get(values, "Font size (points)")
    if _v in (None, ''):
        parts.append("Font size = 12")
    else:
        parts.append("Font size = " + _one(_v))
    # Anti-aliased：开关量，if/else 分支
    _v = _get(values, "Anti-aliased")
    if _v is None:
        parts.append("Smooth text edges = on")
    elif _on(_v):
        parts.append("Smooth text edges = on")
    else:
        parts.append("Smooth text edges = off")

