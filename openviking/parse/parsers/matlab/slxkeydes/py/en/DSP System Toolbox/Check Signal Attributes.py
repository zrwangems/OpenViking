# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Management/Signal Attributes/Check_Signal_Attributes.md
"""块描述：Check Signal Attributes（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Check Signal Attributes"
TITLE = "Check Signal Attributes"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Management/Signal Attributes/Check_Signal_Attributes.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Error when input signal does or does not match selected attributes exactly"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Check Signal Attributes block terminates the simulation with an error when the input characteristics differ from the characteristics you specify in the block parameters."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input signal scalar | vector | matrix | N-D array"),
    ("Output", "output", "Output signal scalar | vector | matrix | N-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Error when input", "Error when input", "Generate error when input", "choice", "Does not match attributes exactly"),
    ("Complexity", "Complexity", "Specify complexity", "choice", "Ignore"),
    ("Dimensionality", "Dimensionality", "Dimensionality check", "choice", "Ignore"),
    ("Dimensions", "Dimensions", "Specify dimensions", "value", "1-D"),
    ("Data type", "Data type", "Data type check", "choice", "Ignore"),
    ("General data type", "General data type", "General data type check", "value", "Boolean"),
    ("Specific floating-point", "Specific floating-point", "Specific floating-point check", "choice", "Any floating-point"),
    ("Specific fixed-point", "Specific fixed-point", "Specific fixed-point check", "choice", "Any fixed-point"),
    ("Specific integer", "Specific integer", "Specific integer check", "value", None),
    ("Sample time", "Sample time", "Sample time check", "choice", "Ignore"),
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
    # Error when input：选择量，按文档取值分支
    _v = _get(values, "Error when input")
    if _v is None:
        parts.append("Generate error when input = Does not match attributes exactly")
    elif _same(_v, "Does not match attributes exactly"):
        parts.append("Generate error when input = Does not match attributes exactly")
    elif _same(_v, "Matches attributes exactly"):
        parts.append("Generate error when input = Matches attributes exactly")
    else:
        parts.append("Generate error when input = " + _one(_v))
    # Complexity：选择量，按文档取值分支
    _v = _get(values, "Complexity")
    if _v is None:
        parts.append("Specify complexity = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("Specify complexity = Ignore")
    elif _same(_v, "Real"):
        parts.append("Specify complexity = Real")
    elif _same(_v, "Complex"):
        parts.append("Specify complexity = Complex")
    else:
        parts.append("Specify complexity = " + _one(_v))
    # Dimensionality：选择量，按文档取值分支
    _v = _get(values, "Dimensionality")
    if _v is None:
        parts.append("Dimensionality check = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("Dimensionality check = Ignore")
    elif _same(_v, "Is..."):
        parts.append("Dimensionality check = Is...")
    elif _same(_v, "Is not..."):
        parts.append("Dimensionality check = Is not...")
    else:
        parts.append("Dimensionality check = " + _one(_v))
    # Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions")
    if _v in (None, ''):
        parts.append("Specify dimensions = 1-D")
    else:
        parts.append("Specify dimensions = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Data type check = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("Data type check = Ignore")
    elif _same(_v, "Is..."):
        parts.append("Data type check = Is...")
    elif _same(_v, "Is not..."):
        parts.append("Data type check = Is not...")
    else:
        parts.append("Data type check = " + _one(_v))
    # General data type：要填值或数据，取实例值或占位符
    _v = _get(values, "General data type")
    if _v in (None, ''):
        parts.append("General data type check = Boolean")
    else:
        parts.append("General data type check = " + _one(_v))
    # Specific floating-point：选择量，按文档取值分支
    _v = _get(values, "Specific floating-point")
    if _v is None:
        parts.append("Specific floating-point check = Any floating-point")
    elif _same(_v, "Any floating-point"):
        parts.append("Specific floating-point check = Any floating-point")
    elif _same(_v, "Double precision"):
        parts.append("Specific floating-point check = Double precision")
    elif _same(_v, "Single precision"):
        parts.append("Specific floating-point check = Single precision")
    else:
        parts.append("Specific floating-point check = " + _one(_v))
    # Specific fixed-point：选择量，按文档取值分支
    _v = _get(values, "Specific fixed-point")
    if _v is None:
        parts.append("Specific fixed-point check = Any fixed-point")
    elif _same(_v, "Any fixed-point"):
        parts.append("Specific fixed-point check = Any fixed-point")
    elif _same(_v, "Signed fixed-point"):
        parts.append("Specific fixed-point check = Signed fixed-point")
    elif _same(_v, "Unsigned fixed-point"):
        parts.append("Specific fixed-point check = Unsigned fixed-point")
    else:
        parts.append("Specific fixed-point check = " + _one(_v))
    # Specific integer：要填值或数据，取实例值或占位符
    _v = _get(values, "Specific integer")
    if _v not in (None, ''):
        parts.append("Specific integer check = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("Sample time check = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("Sample time check = Ignore")
    elif _same(_v, "Discrete"):
        parts.append("Sample time check = Discrete")
    elif _same(_v, "Continuous"):
        parts.append("Sample time check = Continuous")
    else:
        parts.append("Sample time check = " + _one(_v))

