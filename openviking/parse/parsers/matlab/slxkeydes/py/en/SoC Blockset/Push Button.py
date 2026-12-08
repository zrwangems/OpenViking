# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SoC Blockset/Hardware Logic I_O/Push_Button.md
"""块描述：Push Button（SoC Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Push Button"
TITLE = "Push Button"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SoC Blockset/Hardware Logic I_O/Push_Button.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Connect signals attached to push buttons on hardware board"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Push Button block controls the hardware mechanism. The hardware logic signals connected to a Push Button block are equivalent to the signals connected to the push buttons on the hardware board."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PBIn x", "input", "Input signal Boolean scalar"),
    ("PB x", "output", "Output signal Boolean scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Hardware board", "Hardware board", "View selected hardware", "choice", "None"),
    ("View push buttons location", "View push buttons location", "View push buttons button", "action", None),
    ("IO logic", "IO logic", "IO logic indicator", "choice", "None"),
    ("Specify push buttons via", "Specify push buttons via", "Push-button source", "choice", "Dialog"),
    ("Number of push buttons", "Number of push buttons", "Push-button selection", "value", "1"),
    ("PB n", "PB n", "Selected push buttons", "toggle", "Off"),
    ("Sample time", "Sample time", "Sampling interval", "value", "-1"),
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
    # Hardware board：选择量，按文档取值分支
    _v = _get(values, "Hardware board")
    if _v is None:
        parts.append("View selected hardware = None")
    elif _same(_v, "None"):
        parts.append("View selected hardware = None")
    elif _same(_v, "Supported Xilinx ® or Intel ® boards"):
        parts.append("View selected hardware = Supported Xilinx ® or Intel ® boards")
    elif _same(_v, "Custom boards"):
        parts.append("View selected hardware = Custom boards")
    else:
        parts.append("View selected hardware = " + _one(_v))
    # View push buttons location：按钮型，只有帮助说明
    parts.append("View push buttons")
    # IO logic：选择量，按文档取值分支
    _v = _get(values, "IO logic")
    if _v is None:
        parts.append("IO logic indicator = None")
    elif _same(_v, "None"):
        parts.append("IO logic indicator = None")
    elif _same(_v, "Active High"):
        parts.append("IO logic indicator = Active High")
    elif _same(_v, "Active Low"):
        parts.append("IO logic indicator = Active Low")
    else:
        parts.append("IO logic indicator = " + _one(_v))
    # Specify push buttons via：选择量，按文档取值分支
    _v = _get(values, "Specify push buttons via")
    if _v is None:
        parts.append("Push-button source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Push-button source = Dialog")
    elif _same(_v, "InputPort"):
        parts.append("Push-button source = InputPort")
    else:
        parts.append("Push-button source = " + _one(_v))
    # Number of push buttons：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of push buttons")
    if _v in (None, ''):
        parts.append("Push-button selection = 1")
    else:
        parts.append("Push-button selection = " + _one(_v))
    # PB n：开关量，if/else 分支
    _v = _get(values, "PB n")
    if _v is None:
        parts.append("Selected push buttons = off")
    elif _on(_v):
        parts.append("Selected push buttons = on")
    else:
        parts.append("Selected push buttons = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sampling interval = -1")
    else:
        parts.append("Sampling interval = " + _one(_v))

