# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vision HDL Toolbox/Geometric Transforms/Image_Resizer.md
"""块描述：visionhdl.ImageResizer（Vision HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "visionhdl.ImageResizer"
TITLE = "Image Resizer"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Geometric Transforms/Image_Resizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "更改像素流中图像的维度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Image Resizer 模块对灰度输入图像进行降采样。水平缩放因子和垂直缩放因子相互独立，您可以选择实时指定输入和输出大小。模块提供可选抗锯齿滤波器，您可以选择最近邻插值或双线性插值。 您可以将此模块用于图像缩放操作，例如： 将图像转换为统一大小，作为深度学习算法的输入、修改不同的源视频以满足处理、资源或显示要求。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "输入像素流 scalar"),
    ("ctrl", "input", "与像素流关联的控制信号 pixelcontrol bus"),
    ("inputSize", "input", "输入流中有效帧的维度 [ ActiveVideoLines, ActivePixelsPerLine ]"),
    ("outputSize", "input", "输出流中有效帧的维度 [ ActiveVideoLines, ActivePixelsPerLine ]"),
    ("pixel", "output", "输出像素流 scalar"),
    ("ctrl", "output", "与像素流关联的控制信号 pixelcontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input height and width", "Input height and width", "输入流中有效帧的维度", "choice", "[1080,1920]"),
    ("Input size source", "Input size source", "输入有效帧大小的来源", "choice", "Property"),
    ("Maximum input height and width", "Maximum input height and width", "可容纳最大预期输入大小的有效帧大小", "choice", "[1080,1920]"),
    ("Output height and width", "Output height and width", "输出流中有效帧的维度", "choice", "[720,1280]"),
    ("Output size source", "Output size source", "输入有效帧大小的来源", "choice", "Property"),
    ("Maximum output height and width", "Maximum output height and width", "可容纳最大预期输出大小的有效帧大小", "choice", "[720, 1280]"),
    ("Insert horizontal blanking", "Insert horizontal blanking", "在有效行之间添加无效周期", "toggle", "off"),
    ("Minimum output horizontal blanking", "Minimum output horizontal blanking", "在输出行之间插入的非活动周期数 370", "value", None),
    ("Interpolation method", "Interpolation method", "像素值的插值方法", "choice", "Bilinear"),
    ("Perform antialiasing on downscale", "Perform antialiasing on downscale", "在调整大小前应用抗混叠滤波器", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "内部定点计算的舍入方法", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "内部定点计算的溢出操作", "toggle", "off"),
    ("Coefficients", "Coefficients", "插值滤波器系数数据类型", "choice", "fixdt(0,16)"),
    ("Output", "Output", "输出数据类型", "choice", "Inherit: Same as first input"),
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
    # Input height and width：选择量，按文档取值分支
    _v = _get(values, "Input height and width")
    if _v is None:
        parts.append("输入流中有效帧的维度 = [1080,1920]")
    elif _same(_v, "[1080,1920]"):
        parts.append("输入流中有效帧的维度 = [1080,1920]")
    elif _same(_v, "[ ActiveVideoLines, ActivePixelsPerLine ]"):
        parts.append("输入流中有效帧的维度 = [ ActiveVideoLines, ActivePixelsPerLine ]")
    else:
        parts.append("输入流中有效帧的维度 = " + _one(_v))
    # Input size source：选择量，按文档取值分支
    _v = _get(values, "Input size source")
    if _v is None:
        parts.append("输入有效帧大小的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("输入有效帧大小的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("输入有效帧大小的来源 = Input port")
    else:
        parts.append("输入有效帧大小的来源 = " + _one(_v))
    # Maximum input height and width：选择量，按文档取值分支
    _v = _get(values, "Maximum input height and width")
    if _v is None:
        parts.append("可容纳最大预期输入大小的有效帧大小 = [1080,1920]")
    elif _same(_v, "[1080,1920]"):
        parts.append("可容纳最大预期输入大小的有效帧大小 = [1080,1920]")
    elif _same(_v, "[ ActiveVideoLines, ActivePixelsPerLine ]"):
        parts.append("可容纳最大预期输入大小的有效帧大小 = [ ActiveVideoLines, ActivePixelsPerLine ]")
    else:
        parts.append("可容纳最大预期输入大小的有效帧大小 = " + _one(_v))
    # Output height and width：选择量，按文档取值分支
    _v = _get(values, "Output height and width")
    if _v is None:
        parts.append("输出流中有效帧的维度 = [720,1280]")
    elif _same(_v, "[720,1280]"):
        parts.append("输出流中有效帧的维度 = [720,1280]")
    elif _same(_v, "[ ActiveVideoLines, ActivePixelsPerLine ]"):
        parts.append("输出流中有效帧的维度 = [ ActiveVideoLines, ActivePixelsPerLine ]")
    else:
        parts.append("输出流中有效帧的维度 = " + _one(_v))
    # Output size source：选择量，按文档取值分支
    _v = _get(values, "Output size source")
    if _v is None:
        parts.append("输入有效帧大小的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("输入有效帧大小的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("输入有效帧大小的来源 = Input port")
    else:
        parts.append("输入有效帧大小的来源 = " + _one(_v))
    # Maximum output height and width：选择量，按文档取值分支
    _v = _get(values, "Maximum output height and width")
    if _v is None:
        parts.append("可容纳最大预期输出大小的有效帧大小 = [720, 1280]")
    elif _same(_v, "[720, 1280]"):
        parts.append("可容纳最大预期输出大小的有效帧大小 = [720, 1280]")
    elif _same(_v, "[ ActiveVideoLines, ActivePixelsPerLine ]"):
        parts.append("可容纳最大预期输出大小的有效帧大小 = [ ActiveVideoLines, ActivePixelsPerLine ]")
    else:
        parts.append("可容纳最大预期输出大小的有效帧大小 = " + _one(_v))
    # Insert horizontal blanking：开关量，if/else 分支
    _v = _get(values, "Insert horizontal blanking")
    if _v is None:
        parts.append("在有效行之间添加无效周期 = 关")
    elif _on(_v):
        parts.append("在有效行之间添加无效周期 = 开")
    else:
        parts.append("在有效行之间添加无效周期 = 关")
    # Minimum output horizontal blanking：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum output horizontal blanking")
    if _v not in (None, ''):
        parts.append("在输出行之间插入的非活动周期数 370 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("像素值的插值方法 = Bilinear")
    elif _same(_v, "Bilinear"):
        parts.append("像素值的插值方法 = Bilinear")
    elif _same(_v, "Nearest Neighbor"):
        parts.append("像素值的插值方法 = Nearest Neighbor")
    else:
        parts.append("像素值的插值方法 = " + _one(_v))
    # Perform antialiasing on downscale：开关量，if/else 分支
    _v = _get(values, "Perform antialiasing on downscale")
    if _v is None:
        parts.append("在调整大小前应用抗混叠滤波器 = 开")
    elif _on(_v):
        parts.append("在调整大小前应用抗混叠滤波器 = 开")
    else:
        parts.append("在调整大小前应用抗混叠滤波器 = 关")
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Floor"):
        parts.append("内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("内部定点计算的舍入方法 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("内部定点计算的舍入方法 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("内部定点计算的舍入方法 = Nearest")
    elif _same(_v, "Round"):
        parts.append("内部定点计算的舍入方法 = Round")
    elif _same(_v, "Zero"):
        parts.append("内部定点计算的舍入方法 = Zero")
    else:
        parts.append("内部定点计算的舍入方法 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("内部定点计算的溢出操作 = 关")
    elif _on(_v):
        parts.append("内部定点计算的溢出操作 = 开")
    else:
        parts.append("内部定点计算的溢出操作 = 关")
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("插值滤波器系数数据类型 = fixdt(0,16)")
    elif _same(_v, "fixdt(0,16)"):
        parts.append("插值滤波器系数数据类型 = fixdt(0,16)")
    else:
        parts.append("插值滤波器系数数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 = Inherit: Same as first input")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("输出数据类型 = Inherit: Same as first input")
    elif _same(_v, "fixdt(0,16,0)"):
        parts.append("输出数据类型 = fixdt(0,16,0)")
    else:
        parts.append("输出数据类型 = " + _one(_v))

