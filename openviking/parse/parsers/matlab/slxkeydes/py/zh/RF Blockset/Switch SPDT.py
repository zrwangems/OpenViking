# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Junctions/SPDT.md
"""块描述：Switch SPDT（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Switch SPDT"
TITLE = "SPDT"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Junctions/SPDT.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "单刀双掷开关"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SPDT 模块用于对单刀双掷开关建模。此模块同时支持反射式和吸收式开关。控制信号是连接到模块 Vctl 端口的 Simulink® 信号。控制信号指定哪个输出端口传输输入信号 In。 如果控制电压小于阈值电压，则模块将输入信号传输到第一个输出端口 Out1、如果控制电压大于或等于阈值电压，则模块将输入信号传输到第二个输出端口 Out2。 两个不同的电阻器调节用于将输入信号从输入端口传输到任一输出端口的导通路径。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Vctl", "input", "Simulink 控制信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Threshold voltage", "Threshold voltage", "阈值电压", "value", "0"),
    ("Characterization", "Characterization", "特性", "choice", "Resistance"),
    ("On resistance", "On resistance", "导通电阻", "value", "10"),
    ("Off resistance", "Off resistance", "关断电阻", "value", "1e-6"),
    ("Insertion loss (dB)", "Insertion loss (dB)", "插入损耗", "value", "1"),
    ("Isolation (dB)", "Isolation (dB)", "隔离值", "value", "70"),
    ("Loading type", "Loading type", "负载类型", "choice", "Reflective"),
    ("Port terminations (Ohm)", "Port terminations (Ohm)", "端口端接", "value", "50"),
    ("Ground and hide reference terminals", "Ground and hide reference terminals", "RF 电路端子接地", "toggle", "on"),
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
    # Threshold voltage：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold voltage")
    if _v in (None, ''):
        parts.append("阈值电压 = 0")
    else:
        parts.append("阈值电压 = " + _one(_v))
    # Characterization：选择量，按文档取值分支
    _v = _get(values, "Characterization")
    if _v is None:
        parts.append("特性 = Resistance")
    elif _same(_v, "Resistance"):
        parts.append("特性 = Resistance")
    elif _same(_v, "Insertion loss"):
        parts.append("特性 = Insertion loss")
    else:
        parts.append("特性 = " + _one(_v))
    # On resistance：要填值或数据，取实例值或占位符
    _v = _get(values, "On resistance")
    if _v in (None, ''):
        parts.append("导通电阻 = 10")
    else:
        parts.append("导通电阻 = " + _one(_v))
    # Off resistance：要填值或数据，取实例值或占位符
    _v = _get(values, "Off resistance")
    if _v in (None, ''):
        parts.append("关断电阻 = 1e-6")
    else:
        parts.append("关断电阻 = " + _one(_v))
    # Insertion loss (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Insertion loss (dB)")
    if _v in (None, ''):
        parts.append("插入损耗 = 1")
    else:
        parts.append("插入损耗 = " + _one(_v))
    # Isolation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Isolation (dB)")
    if _v in (None, ''):
        parts.append("隔离值 = 70")
    else:
        parts.append("隔离值 = " + _one(_v))
    # Loading type：选择量，按文档取值分支
    _v = _get(values, "Loading type")
    if _v is None:
        parts.append("负载类型 = Reflective")
    elif _same(_v, "Reflective"):
        parts.append("负载类型 = Reflective")
    elif _same(_v, "Absorptive"):
        parts.append("负载类型 = Absorptive")
    else:
        parts.append("负载类型 = " + _one(_v))
    # Port terminations (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Port terminations (Ohm)")
    if _v in (None, ''):
        parts.append("端口端接 = 50")
    else:
        parts.append("端口端接 = " + _one(_v))
    # Ground and hide reference terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide reference terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 开")
    elif _on(_v):
        parts.append("RF 电路端子接地 = 开")
    else:
        parts.append("RF 电路端子接地 = 关")

