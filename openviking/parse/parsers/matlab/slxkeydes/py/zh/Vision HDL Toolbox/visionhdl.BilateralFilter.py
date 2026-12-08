# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vision HDL Toolbox/Filtering/Bilateral_Filter.md
"""块描述：visionhdl.BilateralFilter（Vision HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "visionhdl.BilateralFilter"
TITLE = "Bilateral Filter"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Filtering/Bilateral_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "二维双边滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Bilateral Filter 模块在保留边缘的同时对图像进行滤波。双边滤波的一些应用包括在保留边缘的同时去噪、将纹理与光照分离，以及通过卡通化增强边缘。该滤波器使用空间高斯滤波器和强度高斯滤波器计算平均值，并用该平均值替换邻域中心的每个像素。该模块根据以下因素确定滤波器系数： 邻域中的空间位置（类似于高斯模糊滤波器）、与邻域中心值的强度差。 该模块提供两个标准差参数，用于独立控制空间系数和强度系数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "输入像素流 scalar | vector"),
    ("ctrl", "input", "与像素流关联的控制信号 pixelcontrol bus"),
    ("pixel", "output", "输出像素流 scalar | vector"),
    ("ctrl", "output", "与像素流关联的控制信号 pixelcontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Neighborhood size", "Neighborhood size", "用于求平均的图像区域大小", "value", "3×3"),
    ("Spatial standard deviation", "Spatial standard deviation", "空间标准差目标", "value", "0.5"),
    ("Intensity standard deviation", "Intensity standard deviation", "强度标准差目标值", "value", "0.5"),
    ("Padding method", "Padding method", "填充输入图像边界的方法", "choice", "Constant"),
    ("Padding value", "Padding value", "用于填充输入图像边界的值", "value", "0"),
    ("Line buffer size", "Line buffer size", "行存储缓冲区的大小", "value", "2048"),
    ("Rounding mode", "Rounding mode", "内部定点计算的舍入方法", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "内部定点计算的溢出模式", "toggle", "on"),
    ("Coefficients", "Coefficients", "确定滤波器系数数据类型的方法", "value", "Inherit: Same as first input"),
    ("Output", "Output", "确定输出像素数据类型的方法", "value", "Inherit: Same as first input"),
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
    # Neighborhood size：要填值或数据，取实例值或占位符
    _v = _get(values, "Neighborhood size")
    if _v in (None, ''):
        parts.append("用于求平均的图像区域大小 = 3×3")
    else:
        parts.append("用于求平均的图像区域大小 = " + _one(_v))
    # Spatial standard deviation：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial standard deviation")
    if _v in (None, ''):
        parts.append("空间标准差目标 = 0.5")
    else:
        parts.append("空间标准差目标 = " + _one(_v))
    # Intensity standard deviation：要填值或数据，取实例值或占位符
    _v = _get(values, "Intensity standard deviation")
    if _v in (None, ''):
        parts.append("强度标准差目标值 = 0.5")
    else:
        parts.append("强度标准差目标值 = " + _one(_v))
    # Padding method：选择量，按文档取值分支
    _v = _get(values, "Padding method")
    if _v is None:
        parts.append("填充输入图像边界的方法 = Constant")
    elif _same(_v, "Constant"):
        parts.append("填充输入图像边界的方法 = Constant")
    elif _same(_v, "Replicate"):
        parts.append("填充输入图像边界的方法 = Replicate")
    elif _same(_v, "Symmetric"):
        parts.append("填充输入图像边界的方法 = Symmetric")
    elif _same(_v, "Reflection"):
        parts.append("填充输入图像边界的方法 = Reflection")
    elif _same(_v, "None"):
        parts.append("填充输入图像边界的方法 = None")
    else:
        parts.append("填充输入图像边界的方法 = " + _one(_v))
    # Padding value：要填值或数据，取实例值或占位符
    _v = _get(values, "Padding value")
    if _v in (None, ''):
        parts.append("用于填充输入图像边界的值 = 0")
    else:
        parts.append("用于填充输入图像边界的值 = " + _one(_v))
    # Line buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Line buffer size")
    if _v in (None, ''):
        parts.append("行存储缓冲区的大小 = 2048")
    else:
        parts.append("行存储缓冲区的大小 = " + _one(_v))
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
        parts.append("内部定点计算的溢出模式 = 开")
    elif _on(_v):
        parts.append("内部定点计算的溢出模式 = 开")
    else:
        parts.append("内部定点计算的溢出模式 = 关")
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("确定滤波器系数数据类型的方法 = Inherit: Same as first input")
    else:
        parts.append("确定滤波器系数数据类型的方法 = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("确定输出像素数据类型的方法 = Inherit: Same as first input")
    else:
        parts.append("确定输出像素数据类型的方法 = " + _one(_v))

