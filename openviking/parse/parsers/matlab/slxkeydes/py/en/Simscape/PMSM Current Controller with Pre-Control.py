# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/PMSM Control/PMSM_Current_Controller_with_Pre_Control.md
"""块描述：PMSM Current Controller with Pre-Control（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PMSM Current Controller with Pre-Control"
TITLE = "PMSM Current Controller with Pre-Control"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/PMSM Control/PMSM_Current_Controller_with_Pre_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time permanent magnet synchronous machine current controller with pre-control"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PMSM Current Controller with Pre-Control block implements a discrete-time PI-based permanent magnet synchronous machine (PMSM) current controller in the rotor d-q reference frame with internal feedforward pre-control."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("idqRef", "input", "Reference currents vector"),
    ("idq", "input", "Measured currents vector"),
    ("wElectrical", "input", "Measured electrical velocity vector"),
    ("VphMax", "input", "Maximum phase voltage scalar"),
    ("Reset", "input", "External reset scalar"),
    ("vdqRef", "output", "Reference voltages vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("D-axis current proportional gain", "D-axis current proportional gain", "D-axis proportional gain", "value", "1"),
    ("D-axis current integral gain", "D-axis current integral gain", "D-axis integral gain", "value", "100"),
    ("D-axis current anti-windup gain", "D-axis current anti-windup gain", "D-axis anti-windup gain", "value", "1"),
    ("Q-axis current proportional gain", "Q-axis current proportional gain", "Q-axis proportional gain", "value", "1"),
    ("Q-axis current integral gain", "Q-axis current integral gain", "Q-axis integral gain", "value", "100"),
    ("Q-axis current anti-windup gain", "Q-axis current anti-windup gain", "Q-axis anti-windup gain", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Axis prioritization", "Axis prioritization", "Axis prioritization for voltage limiter", "choice", "q-axis"),
    ("Enable zero cancellation", "Enable zero cancellation", "Feedforward zero-cancellation", "toggle", "off"),
    ("Enable pre-control voltage", "Enable pre-control voltage", "Pre-control voltage", "toggle", "on"),
    ("D-axis current vector, id (A)", "D-axis current vector, id (A)", "D-axis current breakpoint vector", "value", "[-200,0,200] A"),
    ("Q-axis current vector, iq (A)", "Q-axis current vector, iq (A)", "Q-axis current breakpoint vector", "value", "[-200,0,200] A"),
    ("Ld matrix, Ld(id,iq) (H)", "Ld matrix, Ld(id,iq) (H)", "D-axis inductance lookup data 0.0002 * ones(3, 3)", "value", "H"),
    ("Lq matrix, Lq(id,iq) (H)", "Lq matrix, Lq(id,iq) (H)", "Q-axis inductance lookup data 0.0002 * ones(3, 3)", "value", "H"),
    ("Permanent magnet flux linkage matrix, PM(id,iq) (Wb)", "Permanent magnet flux linkage matrix, PM(id,iq) (Wb)", "Flux linkage lookup data 0.04 * ones(3, 3)", "value", "Wb"),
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
    # D-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current proportional gain")
    if _v in (None, ''):
        parts.append("D-axis proportional gain = 1")
    else:
        parts.append("D-axis proportional gain = " + _one(_v))
    # D-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current integral gain")
    if _v in (None, ''):
        parts.append("D-axis integral gain = 100")
    else:
        parts.append("D-axis integral gain = " + _one(_v))
    # D-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("D-axis anti-windup gain = 1")
    else:
        parts.append("D-axis anti-windup gain = " + _one(_v))
    # Q-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current proportional gain")
    if _v in (None, ''):
        parts.append("Q-axis proportional gain = 1")
    else:
        parts.append("Q-axis proportional gain = " + _one(_v))
    # Q-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current integral gain")
    if _v in (None, ''):
        parts.append("Q-axis integral gain = 100")
    else:
        parts.append("Q-axis integral gain = " + _one(_v))
    # Q-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("Q-axis anti-windup gain = 1")
    else:
        parts.append("Q-axis anti-windup gain = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Axis prioritization：选择量，按文档取值分支
    _v = _get(values, "Axis prioritization")
    if _v is None:
        parts.append("Axis prioritization for voltage limiter = q-axis")
    elif _same(_v, "q-axis"):
        parts.append("Axis prioritization for voltage limiter = q-axis")
    elif _same(_v, "d-axis"):
        parts.append("Axis prioritization for voltage limiter = d-axis")
    elif _same(_v, "d-q equivalence"):
        parts.append("Axis prioritization for voltage limiter = d-q equivalence")
    else:
        parts.append("Axis prioritization for voltage limiter = " + _one(_v))
    # Enable zero cancellation：开关量，if/else 分支
    _v = _get(values, "Enable zero cancellation")
    if _v is None:
        parts.append("Feedforward zero-cancellation = off")
    elif _on(_v):
        parts.append("Feedforward zero-cancellation = on")
    else:
        parts.append("Feedforward zero-cancellation = off")
    # Enable pre-control voltage：开关量，if/else 分支
    _v = _get(values, "Enable pre-control voltage")
    if _v is None:
        parts.append("Pre-control voltage = on")
    elif _on(_v):
        parts.append("Pre-control voltage = on")
    else:
        parts.append("Pre-control voltage = off")
    # D-axis current vector, id (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current vector, id (A)")
    if _v in (None, ''):
        parts.append("D-axis current breakpoint vector = [-200,0,200] A")
    else:
        parts.append("D-axis current breakpoint vector = " + _one(_v))
    # Q-axis current vector, iq (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current vector, iq (A)")
    if _v in (None, ''):
        parts.append("Q-axis current breakpoint vector = [-200,0,200] A")
    else:
        parts.append("Q-axis current breakpoint vector = " + _one(_v))
    # Ld matrix, Ld(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ld matrix, Ld(id,iq) (H)")
    if _v in (None, ''):
        parts.append("D-axis inductance lookup data 0.0002 * ones(3, 3) = H")
    else:
        parts.append("D-axis inductance lookup data 0.0002 * ones(3, 3) = " + _one(_v))
    # Lq matrix, Lq(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lq matrix, Lq(id,iq) (H)")
    if _v in (None, ''):
        parts.append("Q-axis inductance lookup data 0.0002 * ones(3, 3) = H")
    else:
        parts.append("Q-axis inductance lookup data 0.0002 * ones(3, 3) = " + _one(_v))
    # Permanent magnet flux linkage matrix, PM(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage matrix, PM(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("Flux linkage lookup data 0.04 * ones(3, 3) = Wb")
    else:
        parts.append("Flux linkage lookup data 0.04 * ones(3, 3) = " + _one(_v))

