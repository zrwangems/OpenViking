# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox HDL Support/Signal Operations/Upsample.md
"""块描述：Upsample（DSP System Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Upsample"
TITLE = "Upsample"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Signal Operations/Upsample.md",
    "DSP System Toolbox/Signal Operations/Upsample.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Resample input at higher rate by inserting zeros"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Upsample block resamples each channel of the *M*i-by-N input at a rate L times higher than the input sample rate by inserting L−1 zeros between consecutive samples."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("in", "input", "Input signal scalar | vector | matrix"),
    ("L", "input", "Upsample factor positive integer ≤ Lmax"),
    ("Port_1", "output", "Upsampled signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Upsample factor source", "Upsample factor source", "Mode of specifying upsample factor", "choice", "Dialog parameter"),
    ("Upsample factor, L", "Upsample factor, L", "Upsample factor", "value", "3"),
    ("Sample offset (0 to L−1)", "Sample offset (0 to L−1)", "Sample offset", "value", "0"),
    ("Maximum upsample factor, Lmax", "Maximum upsample factor, Lmax", "Maximum upsample factor", "value", "16"),
    ("Input processing", "Input processing", "Method to process input signals Columns as channels", "choice", "(frame based)"),
    ("Rate options", "Rate options", "Method to upsample input", "choice", "Enforce single-rate processing"),
    ("Initial conditions", "Initial conditions", "Initial conditions", "value", "0"),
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
    # Upsample factor source：选择量，按文档取值分支
    _v = _get(values, "Upsample factor source")
    if _v is None:
        parts.append("Mode of specifying upsample factor = Dialog parameter")
    elif _same(_v, "Dialog parameter"):
        parts.append("Mode of specifying upsample factor = Dialog parameter")
    elif _same(_v, "Input port"):
        parts.append("Mode of specifying upsample factor = Input port")
    else:
        parts.append("Mode of specifying upsample factor = " + _one(_v))
    # Upsample factor, L：要填值或数据，取实例值或占位符
    _v = _get(values, "Upsample factor, L")
    if _v in (None, ''):
        parts.append("Upsample factor = 3")
    else:
        parts.append("Upsample factor = " + _one(_v))
    # Sample offset (0 to L−1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample offset (0 to L−1)")
    if _v in (None, ''):
        parts.append("Sample offset = 0")
    else:
        parts.append("Sample offset = " + _one(_v))
    # Maximum upsample factor, Lmax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum upsample factor, Lmax")
    if _v in (None, ''):
        parts.append("Maximum upsample factor = 16")
    else:
        parts.append("Maximum upsample factor = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Method to process input signals Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Method to process input signals Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Method to process input signals Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Method to process input signals Columns as channels = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("Method to upsample input = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("Method to upsample input = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("Method to upsample input = Allow multirate processing")
    else:
        parts.append("Method to upsample input = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("Initial conditions = 0")
    else:
        parts.append("Initial conditions = " + _one(_v))

