# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/AUTOSAR Blockset/Classic Platform/Basic Software/Diagnostic Event Manager (Dem)/Diagnostic_Service_Component.md
"""块描述：Diagnostic Service Component（AUTOSAR Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Diagnostic Service Component"
TITLE = "Diagnostic Service Component"
TOOLBOX = "AUTOSAR Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "AUTOSAR Blockset/Classic Platform/Basic Software/Diagnostic Event Manager (Dem)/Diagnostic_Service_Component.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为仿真配置 AUTOSAR 诊断服务和运行时环境 (RTE)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Diagnostic Service Component 模块提供 AUTOSAR 基础软件 (BSW) 调用方模块所支持的 Diagnostic Event Manager (Dem) 和 Function Inhibition Manager (FiM) 服务的参考实现。与 Dem 和 FiM 调用方模块配合使用时，这些参考实现使您能够配置并运行 AUTOSAR Dem 和 FiM 服务调用的系统级或组合级仿真。"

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
    ("ID (RTE tab)", "ID (RTE tab)", "标识服务事件、操作周期或带抑制条件的函数的", "value", "1"),
    ("Increment step size", "Increment step size", "当 PREFAIL 事件到达时用于递增事件", "choice", "PREFAIL events arrive 1"),
    ("Decrement step size", "Decrement step size", "当 PREPASS 事件到达时用于递减事件", "choice", "PREPASS events arrive 1"),
    ("Failed threshold", "Failed threshold", "表示失败状态的 Dem 事件", "value", "ID counter threshold that represents a failed status 2"),
    ("Passed threshold", "Passed threshold", "表示通过状态的 Dem 事件", "value", "ID counter threshold that represents passed status -1"),
    ("ID (FiM tab)", "ID (FiM tab)", "抑制条件", "value", "ID 1"),
    ("Mask", "Mask", "抑制条件掩码", "choice", "LAST_FAILED"),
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
    # ID (RTE tab)：要填值或数据，取实例值或占位符
    _v = _get(values, "ID (RTE tab)")
    if _v in (None, ''):
        parts.append("标识服务事件、操作周期或带抑制条件的函数的 = ID 1")
    else:
        parts.append("标识服务事件、操作周期或带抑制条件的函数的 = " + _one(_v))
    # Increment step size：选择量，按文档取值分支
    _v = _get(values, "Increment step size")
    if _v is None:
        parts.append("当 PREFAIL 事件到达时用于递增事件 = ID 计数器的固定步长值 1")
    elif _same(_v, "PREFAIL events arrive 1"):
        parts.append("当 PREFAIL 事件到达时用于递增事件 = ID 计数器的固定步长值 1")
    elif _same(_v, "scalar (1 to 32767)"):
        parts.append("当 PREFAIL 事件到达时用于递增事件 = scalar (1 to 32767)")
    else:
        parts.append("当 PREFAIL 事件到达时用于递增事件 = " + _one(_v))
    # Decrement step size：选择量，按文档取值分支
    _v = _get(values, "Decrement step size")
    if _v is None:
        parts.append("当 PREPASS 事件到达时用于递减事件 = ID 计数器的固定步长值 1")
    elif _same(_v, "PREPASS events arrive 1"):
        parts.append("当 PREPASS 事件到达时用于递减事件 = ID 计数器的固定步长值 1")
    elif _same(_v, "scalar (1 to 32767)"):
        parts.append("当 PREPASS 事件到达时用于递减事件 = scalar (1 to 32767)")
    else:
        parts.append("当 PREPASS 事件到达时用于递减事件 = " + _one(_v))
    # Failed threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Failed threshold")
    if _v in (None, ''):
        parts.append("表示失败状态的 Dem 事件 = ID 计数器阈值 2")
    else:
        parts.append("表示失败状态的 Dem 事件 = " + _one(_v))
    # Passed threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Passed threshold")
    if _v in (None, ''):
        parts.append("表示通过状态的 Dem 事件 = ID 计数器阈值 -1")
    else:
        parts.append("表示通过状态的 Dem 事件 = " + _one(_v))
    # ID (FiM tab)：要填值或数据，取实例值或占位符
    _v = _get(values, "ID (FiM tab)")
    if _v in (None, ''):
        parts.append("抑制条件 = ID 1")
    else:
        parts.append("抑制条件 = " + _one(_v))
    # Mask：选择量，按文档取值分支
    _v = _get(values, "Mask")
    if _v is None:
        parts.append("抑制条件掩码 = LAST_FAILED")
    elif _same(_v, "LAST_FAILED"):
        parts.append("抑制条件掩码 = LAST_FAILED")
    elif _same(_v, "NOT_TESTED"):
        parts.append("抑制条件掩码 = NOT_TESTED")
    elif _same(_v, "TESTED"):
        parts.append("抑制条件掩码 = TESTED")
    elif _same(_v, "TESTED_AND_FAILED"):
        parts.append("抑制条件掩码 = TESTED_AND_FAILED")
    else:
        parts.append("抑制条件掩码 = " + _one(_v))

