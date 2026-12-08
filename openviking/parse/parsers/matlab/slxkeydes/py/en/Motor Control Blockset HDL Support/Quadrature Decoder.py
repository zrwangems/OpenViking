# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset HDL Support/Sensor Decoders/Quadrature_Decoder.md
"""块描述：Quadrature Decoder（Motor Control Blockset HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Quadrature Decoder"
TITLE = "Quadrature Decoder"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Sensor Decoders/Quadrature_Decoder.md",
    "Motor Control Blockset/Sensor Decoders/Quadrature_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute position of quadrature encoder"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Quadrature Decoder block computes the position of the quadrature encoder. To calculate the angular position of the quadrature encoder (and the rotor) in either degrees, radians, or per-unit, the block uses one of the following methods."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Cnt", "input", "Quadrature encoder counter value scalar"),
    ("Idx", "input", "Quadrature encoder counter value at last index pulse scalar"),
    ("CountsPerRev", "input", "Number of counts generated for every revolution scalar"),
    ("1/CountsPerRev", "input", "Inverse of the number of counts generated for every revolution scalar"),
    ("θ m", "output", "Angular position of quadrature encoder scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use input port for computed parameters (run-time motor swap)", "Use input port for computed parameters (run-time motor swap)", "Enable CountsPerRev and 1/CountsPerRev input ports", "toggle", "off"),
    ("Data type for 1/CountsPerRev input", "Data type for 1/CountsPerRev input", "Data type of 1/CountsPerRev input", "choice", "single"),
    ("Encoder slits", "Encoder slits", "Number of slits per phase", "value", "1000"),
    ("Encoder counts per slit", "Encoder counts per slit", "Number of counts generated for every slit", "choice", "4"),
    ("Counter size", "Counter size", "Size of quadrature encoder counter 16", "choice", "bits"),
    ("External index count", "External index count", "Enable Idx input port", "toggle", "on"),
    ("Position unit", "Position unit", "Unit of angular position output", "choice", "Radians"),
    ("Position data type", "Position data type", "Data type of angular position output", "choice", "single"),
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
    # Use input port for computed parameters (run-time motor swap)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("Enable CountsPerRev and 1/CountsPerRev input ports = off")
    elif _on(_v):
        parts.append("Enable CountsPerRev and 1/CountsPerRev input ports = on")
    else:
        parts.append("Enable CountsPerRev and 1/CountsPerRev input ports = off")
    # Data type for 1/CountsPerRev input：选择量，按文档取值分支
    _v = _get(values, "Data type for 1/CountsPerRev input")
    if _v is None:
        parts.append("Data type of 1/CountsPerRev input = single")
    elif _same(_v, "single"):
        parts.append("Data type of 1/CountsPerRev input = single")
    elif _same(_v, "double"):
        parts.append("Data type of 1/CountsPerRev input = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of 1/CountsPerRev input = fixed point")
    else:
        parts.append("Data type of 1/CountsPerRev input = " + _one(_v))
    # Encoder slits：要填值或数据，取实例值或占位符
    _v = _get(values, "Encoder slits")
    if _v in (None, ''):
        parts.append("Number of slits per phase = 1000")
    else:
        parts.append("Number of slits per phase = " + _one(_v))
    # Encoder counts per slit：选择量，按文档取值分支
    _v = _get(values, "Encoder counts per slit")
    if _v is None:
        parts.append("Number of counts generated for every slit = 4")
    elif _same(_v, "4"):
        parts.append("Number of counts generated for every slit = 4")
    elif _same(_v, "1"):
        parts.append("Number of counts generated for every slit = 1")
    elif _same(_v, "2"):
        parts.append("Number of counts generated for every slit = 2")
    else:
        parts.append("Number of counts generated for every slit = " + _one(_v))
    # Counter size：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("Size of quadrature encoder counter 16 = bits")
    elif _same(_v, "bits"):
        parts.append("Size of quadrature encoder counter 16 = bits")
    elif _same(_v, "8 bits"):
        parts.append("Size of quadrature encoder counter 16 = 8 bits")
    elif _same(_v, "32 bits"):
        parts.append("Size of quadrature encoder counter 16 = 32 bits")
    else:
        parts.append("Size of quadrature encoder counter 16 = " + _one(_v))
    # External index count：开关量，if/else 分支
    _v = _get(values, "External index count")
    if _v is None:
        parts.append("Enable Idx input port = on")
    elif _on(_v):
        parts.append("Enable Idx input port = on")
    else:
        parts.append("Enable Idx input port = off")
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of angular position output = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of angular position output = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of angular position output = Degrees")
    elif _same(_v, "Per unit"):
        parts.append("Unit of angular position output = Per unit")
    else:
        parts.append("Unit of angular position output = " + _one(_v))
    # Position data type：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("Data type of angular position output = single")
    elif _same(_v, "single"):
        parts.append("Data type of angular position output = single")
    elif _same(_v, "double"):
        parts.append("Data type of angular position output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of angular position output = fixed point")
    else:
        parts.append("Data type of angular position output = " + _one(_v))

