# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Battery/BMS/Estimators/SOH_Estimator.md
"""块描述：SOH Estimator（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SOH Estimator"
TITLE = "SOH Estimator"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Battery/BMS/Estimators/SOH_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "State of health estimator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SOH Estimator block implements an estimator that calculates the state of health (SOH) of a battery. The SOH reflects the condition of a battery relative to its ideal conditions."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SOC", "input", "State of charge of battery, unitless scalar | vector"),
    ("Temperature", "input", "Cell temperature scalar | vector"),
    ("R0", "input", "Terminal resistance, ohm scalar | vector"),
    ("SOH", "output", "State of health of battery scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Vector of state-of-charge values, SOC (-)", "Vector of state-of-charge values, SOC (-)", "SOC breakpoints", "value", "[0,.1,.25,.5,.75,.9, 1]"),
    ("Vector of temperatures, T", "Vector of temperatures, T", "Temperature breakpoints", "value", "[278, 293, 313]"),
    ("Terminal resistance when battery cell is new, R0new(SOC,T), (ohm)", "Terminal resistance when battery cell is new, R0new(SOC,T), (ohm)", "Terminal resistance when battery cell is new", "value", "[.0117,.0085,.009;.011,.0085,.009;.0114,.0087,.0092;.0107,.0082,.0088;.0107,.0083,.0091;.0113,.0085,.0089;.0116,.0085,.0089]"),
    ("Terminal resistance at end of life, R0eol(SOC,T), (ohm)", "Terminal resistance at end of life, R0eol(SOC,T), (ohm)", "Terminal resistance at end of life", "value", "[.0234,.017,.018;.022,.017,.018;.0228,.0174,.0184;.0214,.0164,.0176;.0214,.0166,.0182;.0226,.017,.0178;.0232,.017,.0178]"),
    ("Algorithm data type", "Algorithm data type", "Option to choose data type for block algorithm", "choice", "Inherit: auto"),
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
    # Vector of state-of-charge values, SOC (-)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of state-of-charge values, SOC (-)")
    if _v in (None, ''):
        parts.append("SOC breakpoints = [0,.1,.25,.5,.75,.9, 1]")
    else:
        parts.append("SOC breakpoints = " + _one(_v))
    # Vector of temperatures, T：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of temperatures, T")
    if _v in (None, ''):
        parts.append("Temperature breakpoints = [278, 293, 313]")
    else:
        parts.append("Temperature breakpoints = " + _one(_v))
    # Terminal resistance when battery cell is new, R0new(SOC,T), (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Terminal resistance when battery cell is new, R0new(SOC,T), (ohm)")
    if _v in (None, ''):
        parts.append("Terminal resistance when battery cell is new = [.0117,.0085,.009;.011,.0085,.009;.0114,.0087,.0092;.0107,.0082,.0088;.0107,.0083,.0091;.0113,.0085,.0089;.0116,.0085,.0089]")
    else:
        parts.append("Terminal resistance when battery cell is new = " + _one(_v))
    # Terminal resistance at end of life, R0eol(SOC,T), (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Terminal resistance at end of life, R0eol(SOC,T), (ohm)")
    if _v in (None, ''):
        parts.append("Terminal resistance at end of life = [.0234,.017,.018;.022,.017,.018;.0228,.0174,.0184;.0214,.0164,.0176;.0214,.0166,.0182;.0226,.017,.0178;.0232,.017,.0178]")
    else:
        parts.append("Terminal resistance at end of life = " + _one(_v))
    # Algorithm data type：选择量，按文档取值分支
    _v = _get(values, "Algorithm data type")
    if _v is None:
        parts.append("Option to choose data type for block algorithm = Inherit: auto")
    elif _same(_v, "Inherit: auto"):
        parts.append("Option to choose data type for block algorithm = Inherit: auto")
    elif _same(_v, "double"):
        parts.append("Option to choose data type for block algorithm = double")
    elif _same(_v, "single"):
        parts.append("Option to choose data type for block algorithm = single")
    else:
        parts.append("Option to choose data type for block algorithm = " + _one(_v))

