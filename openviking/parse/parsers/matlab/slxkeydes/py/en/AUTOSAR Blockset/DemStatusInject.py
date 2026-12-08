# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/AUTOSAR Blockset/Classic Platform/Basic Software/Diagnostic Event Manager (Dem)/Dem_Status_Inject.md
"""块描述：DemStatusInject（AUTOSAR Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DemStatusInject"
TITLE = "Dem Status Inject"
TOOLBOX = "AUTOSAR Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "AUTOSAR Blockset/Classic Platform/Basic Software/Diagnostic Event Manager (Dem)/Dem_Status_Inject.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Inject an event failure to test recovery"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Dem Status Inject block can be configured to instantaneously set the diagnostic status for an AUTOSAR event simulated in the Diagnostic Service Component block."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("EventID", "EventID", "Specify the event", "value", "0"),
    ("Fault type", "Fault type", "Specify the type of fault Event", "value", "Fail"),
    ("Trigger type", "Trigger type", "Specify the inject condition", "choice", "rising"),
    ("Test Failed", "Test Failed", "Indicates the result of the most recently performed test", "choice", "Clear"),
    ("Test Failed this Operation Cycle", "Test Failed this Operation Cycle", "Indicates whether a diagnostic test has reported a failure during the current operation cycle", "choice", "Clear"),
    ("Pending DTC", "Pending DTC", "Indicates whether a diagnostic test has reported a failure during the current or last completed operation cycle", "choice", "Clear"),
    ("Confirmed DTC", "Confirmed DTC", "Indicates whether a malfunction was detected enough times to warrant that the DTC should be stored in long-term memory", "choice", "Clear"),
    ("Test Not Complete Since Last Clear", "Test Not Complete Since Last Clear", "Indicates whether a test has run and completed since the last time a call was made to ClearDiagnosticInformation", "choice", "Clear"),
    ("Test Failed Since Last Clear", "Test Failed Since Last Clear", "Indicates whether a test has failed since the last time a call was made to ClearDiagnosticInformation", "choice", "Clear"),
    ("Test Not Complete This Operation Cycle", "Test Not Complete This Operation Cycle", "Test not performed during the current operation cycle", "choice", "Clear"),
    ("Warning Indicator Requested", "Warning Indicator Requested", "Indicates the status of any warning indicators associated with a particular DTC", "choice", "Clear"),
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
    # EventID：要填值或数据，取实例值或占位符
    _v = _get(values, "EventID")
    if _v in (None, ''):
        parts.append("Specify the event = 0")
    else:
        parts.append("Specify the event = " + _one(_v))
    # Fault type：要填值或数据，取实例值或占位符
    _v = _get(values, "Fault type")
    if _v in (None, ''):
        parts.append("Specify the type of fault Event = Fail")
    else:
        parts.append("Specify the type of fault Event = " + _one(_v))
    # Trigger type：选择量，按文档取值分支
    _v = _get(values, "Trigger type")
    if _v is None:
        parts.append("Specify the inject condition = rising")
    elif _same(_v, "rising"):
        parts.append("Specify the inject condition = rising")
    elif _same(_v, "falling"):
        parts.append("Specify the inject condition = falling")
    elif _same(_v, "either"):
        parts.append("Specify the inject condition = either")
    elif _same(_v, "function-call"):
        parts.append("Specify the inject condition = function-call")
    else:
        parts.append("Specify the inject condition = " + _one(_v))
    # Test Failed：选择量，按文档取值分支
    _v = _get(values, "Test Failed")
    if _v is None:
        parts.append("Indicates the result of the most recently performed test = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates the result of the most recently performed test = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates the result of the most recently performed test = Set")
    else:
        parts.append("Indicates the result of the most recently performed test = " + _one(_v))
    # Test Failed this Operation Cycle：选择量，按文档取值分支
    _v = _get(values, "Test Failed this Operation Cycle")
    if _v is None:
        parts.append("Indicates whether a diagnostic test has reported a failure during the current operation cycle = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates whether a diagnostic test has reported a failure during the current operation cycle = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates whether a diagnostic test has reported a failure during the current operation cycle = Set")
    else:
        parts.append("Indicates whether a diagnostic test has reported a failure during the current operation cycle = " + _one(_v))
    # Pending DTC：选择量，按文档取值分支
    _v = _get(values, "Pending DTC")
    if _v is None:
        parts.append("Indicates whether a diagnostic test has reported a failure during the current or last completed operation cycle = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates whether a diagnostic test has reported a failure during the current or last completed operation cycle = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates whether a diagnostic test has reported a failure during the current or last completed operation cycle = Set")
    else:
        parts.append("Indicates whether a diagnostic test has reported a failure during the current or last completed operation cycle = " + _one(_v))
    # Confirmed DTC：选择量，按文档取值分支
    _v = _get(values, "Confirmed DTC")
    if _v is None:
        parts.append("Indicates whether a malfunction was detected enough times to warrant that the DTC should be stored in long-term memory = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates whether a malfunction was detected enough times to warrant that the DTC should be stored in long-term memory = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates whether a malfunction was detected enough times to warrant that the DTC should be stored in long-term memory = Set")
    else:
        parts.append("Indicates whether a malfunction was detected enough times to warrant that the DTC should be stored in long-term memory = " + _one(_v))
    # Test Not Complete Since Last Clear：选择量，按文档取值分支
    _v = _get(values, "Test Not Complete Since Last Clear")
    if _v is None:
        parts.append("Indicates whether a test has run and completed since the last time a call was made to ClearDiagnosticInformation = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates whether a test has run and completed since the last time a call was made to ClearDiagnosticInformation = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates whether a test has run and completed since the last time a call was made to ClearDiagnosticInformation = Set")
    else:
        parts.append("Indicates whether a test has run and completed since the last time a call was made to ClearDiagnosticInformation = " + _one(_v))
    # Test Failed Since Last Clear：选择量，按文档取值分支
    _v = _get(values, "Test Failed Since Last Clear")
    if _v is None:
        parts.append("Indicates whether a test has failed since the last time a call was made to ClearDiagnosticInformation = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates whether a test has failed since the last time a call was made to ClearDiagnosticInformation = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates whether a test has failed since the last time a call was made to ClearDiagnosticInformation = Set")
    else:
        parts.append("Indicates whether a test has failed since the last time a call was made to ClearDiagnosticInformation = " + _one(_v))
    # Test Not Complete This Operation Cycle：选择量，按文档取值分支
    _v = _get(values, "Test Not Complete This Operation Cycle")
    if _v is None:
        parts.append("Test not performed during the current operation cycle = Clear")
    elif _same(_v, "Clear"):
        parts.append("Test not performed during the current operation cycle = Clear")
    elif _same(_v, "Set"):
        parts.append("Test not performed during the current operation cycle = Set")
    else:
        parts.append("Test not performed during the current operation cycle = " + _one(_v))
    # Warning Indicator Requested：选择量，按文档取值分支
    _v = _get(values, "Warning Indicator Requested")
    if _v is None:
        parts.append("Indicates the status of any warning indicators associated with a particular DTC = Clear")
    elif _same(_v, "Clear"):
        parts.append("Indicates the status of any warning indicators associated with a particular DTC = Clear")
    elif _same(_v, "Set"):
        parts.append("Indicates the status of any warning indicators associated with a particular DTC = Set")
    else:
        parts.append("Indicates the status of any warning indicators associated with a particular DTC = " + _one(_v))

