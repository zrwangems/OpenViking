# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox HDL Support/Filtering/CIC_Interpolation.md
"""块描述：CIC Interpolation（DSP System Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CIC Interpolation"
TITLE = "CIC Interpolation"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Filtering/CIC_Interpolation.md",
    "DSP System Toolbox/Filtering/Multirate Filters/CIC_Interpolation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Interpolate signal using cascaded integrator-comb filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CIC Interpolation block performs a sample rate increase (interpolation) on an input signal by an integer factor."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal vector | matrix"),
    ("Port_1", "output", "CIC interpolated output vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "Source of filter information", "choice", "Dialog parameters"),
    ("Interpolation factor (R)", "Interpolation factor (R)", "Interpolation factor", "value", "2"),
    ("Differential Delay (M)", "Differential Delay (M)", "Differential delay", "value", "1"),
    ("Number of sections (N)", "Number of sections (N)", "Number of filter sections", "value", "2"),
    ("Data type specification mode", "Data type specification mode", "Specify word length and fraction length of filter sections and output", "choice", "Full precision"),
    ("Section word lengths", "Section word lengths", "Word length of filter sections", "value", "[ 16 16 16 16 ]"),
    ("Section fraction lengths", "Section fraction lengths", "Fraction length of filter sections", "value", "0"),
    ("Output word length", "Output word length", "Word length of filter output", "value", "32"),
    ("Output fraction length", "Output fraction length", "Fraction length of filter output", "value", "0"),
    ("Input processing", "Input processing", "Method of processing input Columns as channels", "choice", "(frame based)"),
    ("Rate options", "Rate options", "Rate processing rule", "choice", "Enforce single-rate processing"),
    ("Filter object", "Filter object", "Multirate filter object dsp.CICInterpolator System object", "value", None),
    ("View Filter Response", "View Filter Response", "View filter response button", "action", None),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("Source of filter information = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("Source of filter information = Dialog parameters")
    elif _same(_v, "Filter object"):
        parts.append("Source of filter information = Filter object")
    else:
        parts.append("Source of filter information = " + _one(_v))
    # Interpolation factor (R)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation factor (R)")
    if _v in (None, ''):
        parts.append("Interpolation factor = 2")
    else:
        parts.append("Interpolation factor = " + _one(_v))
    # Differential Delay (M)：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential Delay (M)")
    if _v in (None, ''):
        parts.append("Differential delay = 1")
    else:
        parts.append("Differential delay = " + _one(_v))
    # Number of sections (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sections (N)")
    if _v in (None, ''):
        parts.append("Number of filter sections = 2")
    else:
        parts.append("Number of filter sections = " + _one(_v))
    # Data type specification mode：选择量，按文档取值分支
    _v = _get(values, "Data type specification mode")
    if _v is None:
        parts.append("Specify word length and fraction length of filter sections and output = Full precision")
    elif _same(_v, "Full precision"):
        parts.append("Specify word length and fraction length of filter sections and output = Full precision")
    elif _same(_v, "Minimum section word lengths"):
        parts.append("Specify word length and fraction length of filter sections and output = Minimum section word lengths")
    elif _same(_v, "Specify word lengths"):
        parts.append("Specify word length and fraction length of filter sections and output = Specify word lengths")
    elif _same(_v, "Binary point scaling"):
        parts.append("Specify word length and fraction length of filter sections and output = Binary point scaling")
    else:
        parts.append("Specify word length and fraction length of filter sections and output = " + _one(_v))
    # Section word lengths：要填值或数据，取实例值或占位符
    _v = _get(values, "Section word lengths")
    if _v in (None, ''):
        parts.append("Word length of filter sections = [ 16 16 16 16 ]")
    else:
        parts.append("Word length of filter sections = " + _one(_v))
    # Section fraction lengths：要填值或数据，取实例值或占位符
    _v = _get(values, "Section fraction lengths")
    if _v in (None, ''):
        parts.append("Fraction length of filter sections = 0")
    else:
        parts.append("Fraction length of filter sections = " + _one(_v))
    # Output word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output word length")
    if _v in (None, ''):
        parts.append("Word length of filter output = 32")
    else:
        parts.append("Word length of filter output = " + _one(_v))
    # Output fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output fraction length")
    if _v in (None, ''):
        parts.append("Fraction length of filter output = 0")
    else:
        parts.append("Fraction length of filter output = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Method of processing input Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Method of processing input Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Method of processing input Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Method of processing input Columns as channels = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("Rate processing rule = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("Rate processing rule = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("Rate processing rule = Allow multirate processing")
    else:
        parts.append("Rate processing rule = " + _one(_v))
    # Filter object：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter object")
    if _v not in (None, ''):
        parts.append("Multirate filter object dsp.CICInterpolator System object = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View filter response")

