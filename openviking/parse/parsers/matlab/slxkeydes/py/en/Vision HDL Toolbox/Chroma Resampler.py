# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vision HDL Toolbox/Conversions/Chroma_Resampler.md
"""块描述：Chroma Resampler（Vision HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Chroma Resampler"
TITLE = "Chroma Resampler"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Conversions/Chroma_Resampler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Downsample or upsample chrominance component"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Chroma Resampler block downsamples or upsamples a pixel stream. Downsampling reduces bandwidth and storage requirements in a video system。 by combining pixel chrominance components over multiple pixels."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "Input pixel stream in Y'CbCr color space vector | matrix"),
    ("ctrl", "input", "Control signals associated with pixel stream pixelcontrol bus"),
    ("pixel", "output", "Output pixel stream in Y'CbCr color space vector | matrix"),
    ("ctrl", "output", "Control signals associated with pixel stream pixelcontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Resampling", "Resampling", "Type of resampling 4:4:4 to", "choice", "4:2:2"),
    ("Antialiasing filter", "Antialiasing filter", "Lowpass filter to follow downsample operation", "choice", "Auto"),
    ("Horizontal filter coefficients", "Horizontal filter coefficients", "Coefficients for the antialiasing filter", "value", "[0.2 0.6 0.2]"),
    ("Interpolation", "Interpolation", "Interpolation method for an upsample operation", "choice", "Linear"),
    ("Rounding mode", "Rounding mode", "Rounding method for internal fixed-point calculations", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Overflow action for internal fixed-point calculations", "toggle", "off"),
    ("Filter coefficients", "Filter coefficients", "Data type for antialiasing filter coefficients", "value", "fixdt(1,16,15)"),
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
    # Resampling：选择量，按文档取值分支
    _v = _get(values, "Resampling")
    if _v is None:
        parts.append("Type of resampling 4:4:4 to = 4:2:2")
    elif _same(_v, "4:2:2"):
        parts.append("Type of resampling 4:4:4 to = 4:2:2")
    elif _same(_v, "4:2:2 to 4:4:4"):
        parts.append("Type of resampling 4:4:4 to = 4:2:2 to 4:4:4")
    else:
        parts.append("Type of resampling 4:4:4 to = " + _one(_v))
    # Antialiasing filter：选择量，按文档取值分支
    _v = _get(values, "Antialiasing filter")
    if _v is None:
        parts.append("Lowpass filter to follow downsample operation = Auto")
    elif _same(_v, "Auto"):
        parts.append("Lowpass filter to follow downsample operation = Auto")
    elif _same(_v, "Property"):
        parts.append("Lowpass filter to follow downsample operation = Property")
    elif _same(_v, "None"):
        parts.append("Lowpass filter to follow downsample operation = None")
    else:
        parts.append("Lowpass filter to follow downsample operation = " + _one(_v))
    # Horizontal filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal filter coefficients")
    if _v in (None, ''):
        parts.append("Coefficients for the antialiasing filter = [0.2 0.6 0.2]")
    else:
        parts.append("Coefficients for the antialiasing filter = " + _one(_v))
    # Interpolation：选择量，按文档取值分支
    _v = _get(values, "Interpolation")
    if _v is None:
        parts.append("Interpolation method for an upsample operation = Linear")
    elif _same(_v, "Linear"):
        parts.append("Interpolation method for an upsample operation = Linear")
    elif _same(_v, "Pixel replication"):
        parts.append("Interpolation method for an upsample operation = Pixel replication")
    else:
        parts.append("Interpolation method for an upsample operation = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("Rounding method for internal fixed-point calculations = Floor")
    elif _same(_v, "Floor"):
        parts.append("Rounding method for internal fixed-point calculations = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("Rounding method for internal fixed-point calculations = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("Rounding method for internal fixed-point calculations = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("Rounding method for internal fixed-point calculations = Nearest")
    elif _same(_v, "Round"):
        parts.append("Rounding method for internal fixed-point calculations = Round")
    elif _same(_v, "Zero"):
        parts.append("Rounding method for internal fixed-point calculations = Zero")
    else:
        parts.append("Rounding method for internal fixed-point calculations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Overflow action for internal fixed-point calculations = off")
    elif _on(_v):
        parts.append("Overflow action for internal fixed-point calculations = on")
    else:
        parts.append("Overflow action for internal fixed-point calculations = off")
    # Filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficients")
    if _v in (None, ''):
        parts.append("Data type for antialiasing filter coefficients = fixdt(1,16,15)")
    else:
        parts.append("Data type for antialiasing filter coefficients = " + _one(_v))

