# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Sources/From_File.md
"""块描述：FromFile（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FromFile"
TITLE = "From File"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Sources/From_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Load data from MAT file into Simulink model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The From File block reads data into a Simulink® model from a MAT file and provides the data as a signal or nonvirtual bus at the block output. You can load data from a MAT file that is on or off the MATLAB® path."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "Output created using MAT file data scalar | vector | matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Zero-Crossing Detection")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "MAT file name or path to", "choice", "MAT file untitled.mat"),
    ("Output data type", "Output data type", "Data type of data in MAT file", "value", "Inherit: auto"),
    ("Sample time", "Sample time", "Output sample period and optional time offset", "value", "0"),
    ("Data extrapolation before first data point", "Data extrapolation before first data point", "Method to determine block output before first data point in MAT file", "choice", "Linear extrapolation"),
    ("Data interpolation within time range", "Data interpolation within time range", "Interpolation method", "choice", "Linear interpolation"),
    ("Data extrapolation after last data point", "Data extrapolation after last data point", "Method to determine block output after final data point in MAT file", "choice", "Linear extrapolation"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Option to enable zero-crossing detection for this block", "toggle", "off"),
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
    # File name：选择量，按文档取值分支
    _v = _get(values, "File name")
    if _v is None:
        parts.append("MAT file name or path to = MAT file untitled.mat")
    elif _same(_v, "MAT file untitled.mat"):
        parts.append("MAT file name or path to = MAT file untitled.mat")
    elif _same(_v, "MAT file name"):
        parts.append("MAT file name or path to = MAT file name")
    elif _same(_v, "path to MAT file"):
        parts.append("MAT file name or path to = path to MAT file")
    else:
        parts.append("MAT file name or path to = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Data type of data in MAT file = Inherit: auto")
    else:
        parts.append("Data type of data in MAT file = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Output sample period and optional time offset = 0")
    else:
        parts.append("Output sample period and optional time offset = " + _one(_v))
    # Data extrapolation before first data point：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation before first data point")
    if _v is None:
        parts.append("Method to determine block output before first data point in MAT file = Linear extrapolation")
    elif _same(_v, "Linear extrapolation"):
        parts.append("Method to determine block output before first data point in MAT file = Linear extrapolation")
    elif _same(_v, "Hold first value"):
        parts.append("Method to determine block output before first data point in MAT file = Hold first value")
    elif _same(_v, "Ground value"):
        parts.append("Method to determine block output before first data point in MAT file = Ground value")
    else:
        parts.append("Method to determine block output before first data point in MAT file = " + _one(_v))
    # Data interpolation within time range：选择量，按文档取值分支
    _v = _get(values, "Data interpolation within time range")
    if _v is None:
        parts.append("Interpolation method = Linear interpolation")
    elif _same(_v, "Linear interpolation"):
        parts.append("Interpolation method = Linear interpolation")
    elif _same(_v, "Zero order hold"):
        parts.append("Interpolation method = Zero order hold")
    else:
        parts.append("Interpolation method = " + _one(_v))
    # Data extrapolation after last data point：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation after last data point")
    if _v is None:
        parts.append("Method to determine block output after final data point in MAT file = Linear extrapolation")
    elif _same(_v, "Linear extrapolation"):
        parts.append("Method to determine block output after final data point in MAT file = Linear extrapolation")
    elif _same(_v, "Hold last value"):
        parts.append("Method to determine block output after final data point in MAT file = Hold last value")
    elif _same(_v, "Ground value"):
        parts.append("Method to determine block output after final data point in MAT file = Ground value")
    else:
        parts.append("Method to determine block output after final data point in MAT file = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Option to enable zero-crossing detection for this block = off")
    elif _on(_v):
        parts.append("Option to enable zero-crossing detection for this block = on")
    else:
        parts.append("Option to enable zero-crossing detection for this block = off")

