# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/Memory Operations/Register_ReadWrite.md
"""块描述：codertarget.tic2000.blocks.RegisterRWBlock（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.tic2000.blocks.RegisterRWBlock"
TITLE = "Register ReadWrite"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Memory Operations/Register_ReadWrite.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read from or write to various bit fields of TI C2000 Registers"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "You can use the Register Read/Write block in C2000 Microcontroller Blockset to read data from and write data to various bit fields of TI C2000 registers."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("All", "output", "Bit fields selected scalar"),
    ("All", "input", "Number bit field selected scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Device family", "Device family", "Select TI C2000 device family", "value", "None"),
    ("Register group", "Register group", "Select required register groups Unspecified", "value", None),
    ("Register name", "Register name", "Select register name Unspecified", "value", None),
    ("Register field", "Register field", "Select register filed Unspecified", "value", None),
    ("Access register using", "Access register using", "Select register access", "choice", "Specified bits"),
    ("Operation", "Operation", "Select read or write operation", "choice", "Read"),
    ("Insert code before/after", "Insert code before/after", "Insert code before or after", "choice", "None"),
    ("Bit to process", "Bit to process", "Specify custom bits", "choice", "（[15,0]）"),
    ("Register bit fields", "Register bit fields", "Select bit field to access All", "value", None),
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
    # Device family：要填值或数据，取实例值或占位符
    _v = _get(values, "Device family")
    if _v in (None, ''):
        parts.append("Select TI C2000 device family = None")
    else:
        parts.append("Select TI C2000 device family = " + _one(_v))
    # Register group：要填值或数据，取实例值或占位符
    _v = _get(values, "Register group")
    if _v not in (None, ''):
        parts.append("Select required register groups Unspecified = " + _one(_v))
    # Register name：要填值或数据，取实例值或占位符
    _v = _get(values, "Register name")
    if _v not in (None, ''):
        parts.append("Select register name Unspecified = " + _one(_v))
    # Register field：要填值或数据，取实例值或占位符
    _v = _get(values, "Register field")
    if _v not in (None, ''):
        parts.append("Select register filed Unspecified = " + _one(_v))
    # Access register using：选择量，按文档取值分支
    _v = _get(values, "Access register using")
    if _v is None:
        parts.append("Select register access = Specified bits")
    elif _same(_v, "Specified bits"):
        parts.append("Select register access = Specified bits")
    elif _same(_v, "Custom bits"):
        parts.append("Select register access = Custom bits")
    else:
        parts.append("Select register access = " + _one(_v))
    # Operation：选择量，按文档取值分支
    _v = _get(values, "Operation")
    if _v is None:
        parts.append("Select read or write operation = Read")
    elif _same(_v, "Read"):
        parts.append("Select read or write operation = Read")
    elif _same(_v, "Write"):
        parts.append("Select read or write operation = Write")
    else:
        parts.append("Select read or write operation = " + _one(_v))
    # Insert code before/after：选择量，按文档取值分支
    _v = _get(values, "Insert code before/after")
    if _v is None:
        parts.append("Insert code before or after = None")
    elif _same(_v, "None"):
        parts.append("Insert code before or after = None")
    elif _same(_v, "EALLOW/EDIS"):
        parts.append("Insert code before or after = EALLOW/EDIS")
    else:
        parts.append("Insert code before or after = " + _one(_v))
    # Bit to process：选择量，按文档取值分支
    _v = _get(values, "Bit to process")
    if _v is None:
        parts.append("Specify custom bits = （[15,0]）")
    elif _same(_v, "（[15,0]）"):
        parts.append("Specify custom bits = （[15,0]）")
    else:
        parts.append("Specify custom bits = " + _one(_v))
    # Register bit fields：要填值或数据，取实例值或占位符
    _v = _get(values, "Register bit fields")
    if _v not in (None, ''):
        parts.append("Select bit field to access All = " + _one(_v))

