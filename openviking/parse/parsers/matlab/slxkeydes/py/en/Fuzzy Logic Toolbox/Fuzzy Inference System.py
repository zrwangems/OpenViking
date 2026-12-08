# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Fuzzy Logic Toolbox/Fuzzy_Logic_Controller.md
"""块描述：Fuzzy Inference System（Fuzzy Logic Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Fuzzy Inference System"
TITLE = "Fuzzy Logic Controller"
TOOLBOX = "Fuzzy Logic Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Fuzzy Logic Toolbox/Fuzzy_Logic_Controller.md",
    "Fuzzy Logic Toolbox/Fuzzy_Logic_Controller_with_Ruleviewer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Evaluate fuzzy inference system"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Fuzzy Logic Controller block implements a fuzzy inference system (FIS) in Simulink®. You specify the FIS to evaluate using the FIS name parameter. For more information on fuzzy inference, see Fuzzy Inference Process."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("in", "input", "Input signal scalar | vector"),
    ("out", "output", "Defuzzified output signal scalar | vector"),
    ("fi", "output", "Fuzzified input values matrix"),
    ("rfs", "output", "Rule firing strengths column vector"),
    ("ro", "output", "Rule outputs matrix"),
    ("ao", "output", "Aggregated output matrix | row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("FIS name", "FIS name", "Fuzzy inference system to evaluate mamfis", "choice", "object"),
    ("Design", "Design", "Open Fuzzy Logic Designer button", "action", None),
    ("Number of samples for output discretization", "Number of samples for output discretization", "Number of points in output fuzzy sets", "value", "101"),
    ("Data type", "Data type", "Signal data type", "value", "double"),
    ("Implement FIS as lookup table", "Implement FIS as lookup table", "Convert FIS to lookup table", "toggle", "off"),
    ("Number of input breakpoints (samples)", "Number of input breakpoints (samples)", "Number of lookup table breakpoints", "value", "10"),
    ("Fuzzified inputs (fi)", "Fuzzified inputs (fi)", "Enable fi output port", "toggle", "off"),
    ("Rule firing strengths (rfs)", "Rule firing strengths (rfs)", "Enable rfs output port", "toggle", "off"),
    ("Rule outputs (ro)", "Rule outputs (ro)", "Enable ro output port", "toggle", "off"),
    ("Aggregated outputs (ao)", "Aggregated outputs (ao)", "Enable ao output port", "toggle", "off"),
    ("Simulate using", "Simulate using", "Simulation mode", "choice", "Interpreted execution"),
    ("Out of range input value", "Out of range input value", "Diagnostic message behavior when an input is out of range", "choice", "warning"),
    ("No rule fired", "No rule fired", "Diagnostic message behavior when no rules fire", "choice", "warning"),
    ("Empty output fuzzy set", "Empty output fuzzy set", "Diagnostic message behavior when an output fuzzy set is empty", "choice", "warning"),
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
    # FIS name：选择量，按文档取值分支
    _v = _get(values, "FIS name")
    if _v is None:
        parts.append("Fuzzy inference system to evaluate mamfis = object")
    elif _same(_v, "object"):
        parts.append("Fuzzy inference system to evaluate mamfis = object")
    elif _same(_v, "sugfis object"):
        parts.append("Fuzzy inference system to evaluate mamfis = sugfis object")
    elif _same(_v, "mamfistype2 object"):
        parts.append("Fuzzy inference system to evaluate mamfis = mamfistype2 object")
    elif _same(_v, "sugfistype2 object"):
        parts.append("Fuzzy inference system to evaluate mamfis = sugfistype2 object")
    elif _same(_v, "FIS file name in quotes"):
        parts.append("Fuzzy inference system to evaluate mamfis = FIS file name in quotes")
    elif _same(_v, "MAT file name in quotes"):
        parts.append("Fuzzy inference system to evaluate mamfis = MAT file name in quotes")
    else:
        parts.append("Fuzzy inference system to evaluate mamfis = " + _one(_v))
    # Design：按钮型，只有帮助说明
    parts.append("Open Fuzzy Logic Designer")
    # Number of samples for output discretization：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples for output discretization")
    if _v in (None, ''):
        parts.append("Number of points in output fuzzy sets = 101")
    else:
        parts.append("Number of points in output fuzzy sets = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Signal data type = double")
    else:
        parts.append("Signal data type = " + _one(_v))
    # Implement FIS as lookup table：开关量，if/else 分支
    _v = _get(values, "Implement FIS as lookup table")
    if _v is None:
        parts.append("Convert FIS to lookup table = off")
    elif _on(_v):
        parts.append("Convert FIS to lookup table = on")
    else:
        parts.append("Convert FIS to lookup table = off")
    # Number of input breakpoints (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input breakpoints (samples)")
    if _v in (None, ''):
        parts.append("Number of lookup table breakpoints = 10")
    else:
        parts.append("Number of lookup table breakpoints = " + _one(_v))
    # Fuzzified inputs (fi)：开关量，if/else 分支
    _v = _get(values, "Fuzzified inputs (fi)")
    if _v is None:
        parts.append("Enable fi output port = off")
    elif _on(_v):
        parts.append("Enable fi output port = on")
    else:
        parts.append("Enable fi output port = off")
    # Rule firing strengths (rfs)：开关量，if/else 分支
    _v = _get(values, "Rule firing strengths (rfs)")
    if _v is None:
        parts.append("Enable rfs output port = off")
    elif _on(_v):
        parts.append("Enable rfs output port = on")
    else:
        parts.append("Enable rfs output port = off")
    # Rule outputs (ro)：开关量，if/else 分支
    _v = _get(values, "Rule outputs (ro)")
    if _v is None:
        parts.append("Enable ro output port = off")
    elif _on(_v):
        parts.append("Enable ro output port = on")
    else:
        parts.append("Enable ro output port = off")
    # Aggregated outputs (ao)：开关量，if/else 分支
    _v = _get(values, "Aggregated outputs (ao)")
    if _v is None:
        parts.append("Enable ao output port = off")
    elif _on(_v):
        parts.append("Enable ao output port = on")
    else:
        parts.append("Enable ao output port = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Simulation mode = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Simulation mode = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Simulation mode = Code generation")
    else:
        parts.append("Simulation mode = " + _one(_v))
    # Out of range input value：选择量，按文档取值分支
    _v = _get(values, "Out of range input value")
    if _v is None:
        parts.append("Diagnostic message behavior when an input is out of range = warning")
    elif _same(_v, "warning"):
        parts.append("Diagnostic message behavior when an input is out of range = warning")
    elif _same(_v, "error"):
        parts.append("Diagnostic message behavior when an input is out of range = error")
    elif _same(_v, "none"):
        parts.append("Diagnostic message behavior when an input is out of range = none")
    else:
        parts.append("Diagnostic message behavior when an input is out of range = " + _one(_v))
    # No rule fired：选择量，按文档取值分支
    _v = _get(values, "No rule fired")
    if _v is None:
        parts.append("Diagnostic message behavior when no rules fire = warning")
    elif _same(_v, "warning"):
        parts.append("Diagnostic message behavior when no rules fire = warning")
    elif _same(_v, "error"):
        parts.append("Diagnostic message behavior when no rules fire = error")
    elif _same(_v, "none"):
        parts.append("Diagnostic message behavior when no rules fire = none")
    else:
        parts.append("Diagnostic message behavior when no rules fire = " + _one(_v))
    # Empty output fuzzy set：选择量，按文档取值分支
    _v = _get(values, "Empty output fuzzy set")
    if _v is None:
        parts.append("Diagnostic message behavior when an output fuzzy set is empty = warning")
    elif _same(_v, "warning"):
        parts.append("Diagnostic message behavior when an output fuzzy set is empty = warning")
    elif _same(_v, "error"):
        parts.append("Diagnostic message behavior when an output fuzzy set is empty = error")
    elif _same(_v, "none"):
        parts.append("Diagnostic message behavior when an output fuzzy set is empty = none")
    else:
        parts.append("Diagnostic message behavior when an output fuzzy set is empty = " + _one(_v))

