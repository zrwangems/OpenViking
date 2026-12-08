# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Geometric Transformations/Warp.md
"""块描述：vision.internal.blocks.Warp（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "vision.internal.blocks.Warp"
TITLE = "Warp"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Geometric Transformations/Warp.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "应用投影或仿射变换"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Warp 模块通过应用投影或仿射变换对图像进行变换。可以通过定义矩形感兴趣区域 (ROI) 来变换整个图像或图像中的某个区域。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "输入图像 matrix | 3-D numeric array"),
    ("TForm", "input", "变换矩阵 3-by-2 matrix | 3-by-3 matrix"),
    ("ROI", "input", "感兴趣区域 4-element vector"),
    ("Image", "output", "变换后的图像 matrix | 3-D numeric array"),
    ("Err_roi", "output", "变换后的 ROI 位于图像区域外的指示 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Transformation matrix for source", "Transformation matrix for source", "用于传递变换矩阵的源", "choice", "Input port"),
    ("Transformation matrix", "Transformation matrix", "变换矩阵的值 3-by-2", "value", None),
    ("Interpolation method", "Interpolation method", "变换后像素值的插值方法", "choice", "Bilinear"),
    ("Background fill value", "Background fill value", "变换后图像中背景像素的强度值", "value", "0"),
    ("Output image position source", "Output image position source", "用于传递输出图像大小的源", "choice", "Same as input image"),
    ("Output image position vector [x y width height]", "Output image position vector [x y width height]", "输出图像的大小", "value", "[ 1 1 512 512 ]"),
    ("Enable ROI input port", "Enable ROI input port", "输入 ROI", "toggle", "off"),
    ("Enable output port indicating if any part of ROI is outside input image", "Enable output port indicating if any part of ROI is outside input image", "变换后的 ROI 位于指定图像大小之外时的输出", "toggle", "off"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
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
    # Transformation matrix for source：选择量，按文档取值分支
    _v = _get(values, "Transformation matrix for source")
    if _v is None:
        parts.append("用于传递变换矩阵的源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("用于传递变换矩阵的源 = Input port")
    elif _same(_v, "Custom"):
        parts.append("用于传递变换矩阵的源 = Custom")
    else:
        parts.append("用于传递变换矩阵的源 = " + _one(_v))
    # Transformation matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Transformation matrix")
    if _v not in (None, ''):
        parts.append("变换矩阵的值 3-by-2 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("变换后像素值的插值方法 = Bilinear")
    elif _same(_v, "Bilinear"):
        parts.append("变换后像素值的插值方法 = Bilinear")
    elif _same(_v, "Nearest neighbor"):
        parts.append("变换后像素值的插值方法 = Nearest neighbor")
    elif _same(_v, "Bicubic"):
        parts.append("变换后像素值的插值方法 = Bicubic")
    else:
        parts.append("变换后像素值的插值方法 = " + _one(_v))
    # Background fill value：要填值或数据，取实例值或占位符
    _v = _get(values, "Background fill value")
    if _v in (None, ''):
        parts.append("变换后图像中背景像素的强度值 = 0")
    else:
        parts.append("变换后图像中背景像素的强度值 = " + _one(_v))
    # Output image position source：选择量，按文档取值分支
    _v = _get(values, "Output image position source")
    if _v is None:
        parts.append("用于传递输出图像大小的源 = Same as input image")
    elif _same(_v, "Same as input image"):
        parts.append("用于传递输出图像大小的源 = Same as input image")
    elif _same(_v, "Custom"):
        parts.append("用于传递输出图像大小的源 = Custom")
    else:
        parts.append("用于传递输出图像大小的源 = " + _one(_v))
    # Output image position vector [x y width height]：要填值或数据，取实例值或占位符
    _v = _get(values, "Output image position vector [x y width height]")
    if _v in (None, ''):
        parts.append("输出图像的大小 = [ 1 1 512 512 ]")
    else:
        parts.append("输出图像的大小 = " + _one(_v))
    # Enable ROI input port：开关量，if/else 分支
    _v = _get(values, "Enable ROI input port")
    if _v is None:
        parts.append("输入 ROI = 关")
    elif _on(_v):
        parts.append("输入 ROI = 开")
    else:
        parts.append("输入 ROI = 关")
    # Enable output port indicating if any part of ROI is outside input image：开关量，if/else 分支
    _v = _get(values, "Enable output port indicating if any part of ROI is outside input image")
    if _v is None:
        parts.append("变换后的 ROI 位于指定图像大小之外时的输出 = 关")
    elif _on(_v):
        parts.append("变换后的 ROI 位于指定图像大小之外时的输出 = 开")
    else:
        parts.append("变换后的 ROI 位于指定图像大小之外时的输出 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))

