# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Estimation/Linear Prediction/LPC_to_LSF_LSP_Conversion.md
"""块描述：LPC to LSF/LSP Conversion（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LPC to LSF/LSP Conversion"
TITLE = "LPC to LSF/LSP Conversion"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Linear Prediction/LPC_to_LSF_LSP_Conversion.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Convert linear prediction coefficients to line spectral pairs or line spectral frequencies"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The LPC to LSF/LSP Conversion block converts linear prediction coefficients (LPCs) to line spectral pairs (LSPs) or line spectral frequencies (LSFs). When converting LPCs to LSFs, the block outputs match those of the poly2lsf function."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A", "input", "Linear prediction coefficients column vector | unoriented vector | matrix"),
    ("LSP", "output", "Line spectral pairs column vector | unoriented vector | matrix"),
    ("LSFn", "output", "Line spectral frequencies normalized in range (0 0.5) column vector | unoriented vector | matrix"),
    ("LSFr", "output", "Line spectral frequencies in range (0 π) column vector | unoriented vector | matrix"),
    ("Status", "output", "Validity status of output scalar | row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output", "Output", "Conversion output LSP in range", "choice", "(-1 1)"),
    ("Root finding coarse grid points", "Root finding coarse grid points", "Number of search steps", "value", "64"),
    ("Root finding bisection refinement", "Root finding bisection refinement", "Number of bisections", "value", "4"),
    ("Show output validity status", "Show output validity status", "Show status of output validity", "toggle", "off"),
    ("If current output is invalid, overwrite with previous output", "If current output is invalid, overwrite with previous output", "Overwrite invalid outputs with previous output", "toggle", "off"),
    ("When first output is invalid, overwrite with user-defined values", "When first output is invalid, overwrite with user-defined values", "Overwrite invalid first output with user-defined values", "toggle", "off"),
    ("User-defined LSP/LSF values for overwriting invalid first output", "User-defined LSP/LSF values for overwriting invalid first output", "User-defined", "value", None),
    ("If first input value is not 1", "If first input value is not 1", "Action to take if first input value is not 1", "choice", "Ignore"),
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
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Conversion output LSP in range = (-1 1)")
    elif _same(_v, "(-1 1)"):
        parts.append("Conversion output LSP in range = (-1 1)")
    elif _same(_v, "LSF normalized in range (0 0.5)"):
        parts.append("Conversion output LSP in range = LSF normalized in range (0 0.5)")
    elif _same(_v, "LSF in range (0 pi)"):
        parts.append("Conversion output LSP in range = LSF in range (0 pi)")
    else:
        parts.append("Conversion output LSP in range = " + _one(_v))
    # Root finding coarse grid points：要填值或数据，取实例值或占位符
    _v = _get(values, "Root finding coarse grid points")
    if _v in (None, ''):
        parts.append("Number of search steps = 64")
    else:
        parts.append("Number of search steps = " + _one(_v))
    # Root finding bisection refinement：要填值或数据，取实例值或占位符
    _v = _get(values, "Root finding bisection refinement")
    if _v in (None, ''):
        parts.append("Number of bisections = 4")
    else:
        parts.append("Number of bisections = " + _one(_v))
    # Show output validity status：开关量，if/else 分支
    _v = _get(values, "Show output validity status")
    if _v is None:
        parts.append("Show status of output validity = off")
    elif _on(_v):
        parts.append("Show status of output validity = on")
    else:
        parts.append("Show status of output validity = off")
    # If current output is invalid, overwrite with previous output：开关量，if/else 分支
    _v = _get(values, "If current output is invalid, overwrite with previous output")
    if _v is None:
        parts.append("Overwrite invalid outputs with previous output = off")
    elif _on(_v):
        parts.append("Overwrite invalid outputs with previous output = on")
    else:
        parts.append("Overwrite invalid outputs with previous output = off")
    # When first output is invalid, overwrite with user-defined values：开关量，if/else 分支
    _v = _get(values, "When first output is invalid, overwrite with user-defined values")
    if _v is None:
        parts.append("Overwrite invalid first output with user-defined values = off")
    elif _on(_v):
        parts.append("Overwrite invalid first output with user-defined values = on")
    else:
        parts.append("Overwrite invalid first output with user-defined values = off")
    # User-defined LSP/LSF values for overwriting invalid first output：要填值或数据，取实例值或占位符
    _v = _get(values, "User-defined LSP/LSF values for overwriting invalid first output")
    if _v not in (None, ''):
        parts.append("User-defined = " + _one(_v))
    # If first input value is not 1：选择量，按文档取值分支
    _v = _get(values, "If first input value is not 1")
    if _v is None:
        parts.append("Action to take if first input value is not 1 = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("Action to take if first input value is not 1 = Ignore")
    elif _same(_v, "Normalize"):
        parts.append("Action to take if first input value is not 1 = Normalize")
    elif _same(_v, "Normalize and warn"):
        parts.append("Action to take if first input value is not 1 = Normalize and warn")
    elif _same(_v, "Error"):
        parts.append("Action to take if first input value is not 1 = Error")
    else:
        parts.append("Action to take if first input value is not 1 = " + _one(_v))

