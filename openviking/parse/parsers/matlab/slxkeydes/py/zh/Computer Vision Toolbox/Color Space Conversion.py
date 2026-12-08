# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Conversions/Color_Space_Conversion.md
"""块描述：Color Space Conversion（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Color Space Conversion"
TITLE = "Color Space Conversion"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Conversions/Color_Space_Conversion.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "转换图像的颜色空间"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Color Space Conversion 模块在颜色空间之间转换颜色信息。使用 Conversion 参数指定要在其间进行转换的颜色空间。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入图像 array"),
    ("R'", "input", "图像的红色分量 matrix"),
    ("G'", "input", "图像的绿色分量 matrix"),
    ("B'", "input", "图像的蓝色分量 matrix"),
    ("Y'", "input", "图像的亮度分量 matrix"),
    ("Cb", "input", "图像的蓝色差色度分量 matrix"),
    ("Cr", "input", "图像的红色差色度分量 matrix"),
    ("H", "input", "图像的色调分量 matrix"),
    ("S", "input", "图像的饱和度分量 matrix"),
    ("V", "input", "图像的亮度分量 matrix"),
    ("X", "input", "图像的 X 分量 matrix"),
    ("Y", "input", "图像的 Y 分量 matrix"),
    ("Z", "input", "图像的 Z 分量 matrix"),
    ("L*", "input", "图像的明度分量 matrix"),
    ("a*", "input", "图像的红绿分量 M -by- N matrix"),
    ("b*", "input", "图像的黄蓝分量 M -by- N matrix"),
    ("Port_1", "output", "输出图像 array"),
    ("R'", "output", "图像的红色分量 matrix"),
    ("G'", "output", "图像的绿色分量 matrix"),
    ("B'", "output", "图像的蓝色分量 matrix"),
    ("Y'", "output", "图像的亮度分量 matrix"),
    ("Cb", "output", "图像的蓝色差色度分量 matrix"),
    ("Cr", "output", "图像的红色差色度分量 matrix"),
    ("I'", "output", "强度图像 matrix"),
    ("H", "output", "图像的色调分量 matrix"),
    ("S", "output", "图像的饱和度分量 matrix"),
    ("V", "output", "图像的亮度分量 matrix"),
    ("X", "output", "图像的 X 分量 matrix"),
    ("Y", "output", "图像的 Y 分量 matrix"),
    ("Z", "output", "图像的 Z 分量 matrix"),
    ("L*", "output", "图像的明度分量 matrix"),
    ("a*", "output", "图像的红绿分量 matrix"),
    ("b*", "output", "图像的黄蓝分量 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Conversion", "Conversion", "颜色空间转换 R'G'B' to", "choice", "Y'CbCr"),
    ("Use conversion specified by", "Use conversion specified by", "颜色转换标准 Rec. 601", "choice", "(SDTV)"),
    ("Scanning standard", "Scanning standard", "扫描标准", "choice", "1125/60/2:1"),
    ("White point", "White point", "白点", "choice", "D50"),
    ("Image signal", "Image signal", "图像信号输入", "choice", "One multidimensional signal"),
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
    # Conversion：选择量，按文档取值分支
    _v = _get(values, "Conversion")
    if _v is None:
        parts.append("颜色空间转换 R'G'B' to = Y'CbCr")
    elif _same(_v, "Y'CbCr"):
        parts.append("颜色空间转换 R'G'B' to = Y'CbCr")
    elif _same(_v, "Y'CbCr to R'G'B'"):
        parts.append("颜色空间转换 R'G'B' to = Y'CbCr to R'G'B'")
    elif _same(_v, "R'G'B' to intensity"):
        parts.append("颜色空间转换 R'G'B' to = R'G'B' to intensity")
    else:
        parts.append("颜色空间转换 R'G'B' to = " + _one(_v))
    # Use conversion specified by：选择量，按文档取值分支
    _v = _get(values, "Use conversion specified by")
    if _v is None:
        parts.append("颜色转换标准 Rec. 601 = (SDTV)")
    elif _same(_v, "(SDTV)"):
        parts.append("颜色转换标准 Rec. 601 = (SDTV)")
    elif _same(_v, "Rec. 709 (HDTV)"):
        parts.append("颜色转换标准 Rec. 601 = Rec. 709 (HDTV)")
    else:
        parts.append("颜色转换标准 Rec. 601 = " + _one(_v))
    # Scanning standard：选择量，按文档取值分支
    _v = _get(values, "Scanning standard")
    if _v is None:
        parts.append("扫描标准 = 1125/60/2:1")
    elif _same(_v, "1125/60/2:1"):
        parts.append("扫描标准 = 1125/60/2:1")
    elif _same(_v, "1250/50/2:1"):
        parts.append("扫描标准 = 1250/50/2:1")
    else:
        parts.append("扫描标准 = " + _one(_v))
    # White point：选择量，按文档取值分支
    _v = _get(values, "White point")
    if _v is None:
        parts.append("白点 = D50")
    elif _same(_v, "D50"):
        parts.append("白点 = D50")
    elif _same(_v, "D55"):
        parts.append("白点 = D55")
    elif _same(_v, "D65"):
        parts.append("白点 = D65")
    else:
        parts.append("白点 = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("图像信号输入 = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("图像信号输入 = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("图像信号输入 = Separate color signals")
    else:
        parts.append("图像信号输入 = " + _one(_v))

