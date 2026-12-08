# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Error Detection and Correction/Block/TPC_Decoder.md
"""块描述：TPC Decoder（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "TPC Decoder"
TITLE = "TPC Decoder"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Error Detection and Correction/Block/TPC_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Turbo product code (TPC) decoder"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The TPC Decoder block performs 2-D turbo product code (TPC) decoding of the soft input LLRs corresponding to the product code iteratively, using Chase-Pyndiah algorithm. The product code is a 2-D concatenation of linear block codes."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Log likelihood ratios column vector"),
    ("Out", "output", "TPC decoded message column vector"),
    ("Iter", "output", "Actual number of decoding iterations positive integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Extended codes", "Extended codes", "Extended codes indicator for TPC row parameters", "toggle", "on"),
    ("Number of rows in code, Nr", "Number of rows in code, Nr", "Number of rows in product code matrix", "value", "16"),
    ("Number of rows in message, Kr", "Number of rows in message, Kr", "Number of rows in message matrix", "value", "11"),
    ("Specify shortened message length", "Specify shortened message length", "Specify shortened message length for rows", "toggle", "off"),
    ("Number of rows in shortened message, Sr", "Number of rows in shortened message, Sr", "Number of rows in shortened message matrix", "value", "9"),
    ("Number of columns in code, Nc", "Number of columns in code, Nc", "Number of columns in product code matrix", "value", "32"),
    ("Number of columns in message, Kc", "Number of columns in message, Kc", "Number of columns in message matrix", "value", "26"),
    ("Number of columns in shortened message, Sc", "Number of columns in shortened message, Sc", "Number of columns in shortened message matrix", "value", "22"),
    ("Maximum number of iterations", "Maximum number of iterations", "Maximum number of decoding iterations", "value", "4"),
    ("Stop iterating when code converges", "Stop iterating when code converges", "Stop decoding based on the calculated syndrome or parity-check of the component code", "toggle", "on"),
    ("Output number of iterations executed", "Output number of iterations executed", "Output number of iterations executed", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Code generation"),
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
    # Extended codes：开关量，if/else 分支
    _v = _get(values, "Extended codes")
    if _v is None:
        parts.append("Extended codes indicator for TPC row parameters = on")
    elif _on(_v):
        parts.append("Extended codes indicator for TPC row parameters = on")
    else:
        parts.append("Extended codes indicator for TPC row parameters = off")
    # Number of rows in code, Nr：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of rows in code, Nr")
    if _v in (None, ''):
        parts.append("Number of rows in product code matrix = 16")
    else:
        parts.append("Number of rows in product code matrix = " + _one(_v))
    # Number of rows in message, Kr：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of rows in message, Kr")
    if _v in (None, ''):
        parts.append("Number of rows in message matrix = 11")
    else:
        parts.append("Number of rows in message matrix = " + _one(_v))
    # Specify shortened message length：开关量，if/else 分支
    _v = _get(values, "Specify shortened message length")
    if _v is None:
        parts.append("Specify shortened message length for rows = off")
    elif _on(_v):
        parts.append("Specify shortened message length for rows = on")
    else:
        parts.append("Specify shortened message length for rows = off")
    # Number of rows in shortened message, Sr：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of rows in shortened message, Sr")
    if _v in (None, ''):
        parts.append("Number of rows in shortened message matrix = 9")
    else:
        parts.append("Number of rows in shortened message matrix = " + _one(_v))
    # Number of columns in code, Nc：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of columns in code, Nc")
    if _v in (None, ''):
        parts.append("Number of columns in product code matrix = 32")
    else:
        parts.append("Number of columns in product code matrix = " + _one(_v))
    # Number of columns in message, Kc：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of columns in message, Kc")
    if _v in (None, ''):
        parts.append("Number of columns in message matrix = 26")
    else:
        parts.append("Number of columns in message matrix = " + _one(_v))
    # Number of columns in shortened message, Sc：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of columns in shortened message, Sc")
    if _v in (None, ''):
        parts.append("Number of columns in shortened message matrix = 22")
    else:
        parts.append("Number of columns in shortened message matrix = " + _one(_v))
    # Maximum number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of iterations")
    if _v in (None, ''):
        parts.append("Maximum number of decoding iterations = 4")
    else:
        parts.append("Maximum number of decoding iterations = " + _one(_v))
    # Stop iterating when code converges：开关量，if/else 分支
    _v = _get(values, "Stop iterating when code converges")
    if _v is None:
        parts.append("Stop decoding based on the calculated syndrome or parity-check of the component code = on")
    elif _on(_v):
        parts.append("Stop decoding based on the calculated syndrome or parity-check of the component code = on")
    else:
        parts.append("Stop decoding based on the calculated syndrome or parity-check of the component code = off")
    # Output number of iterations executed：开关量，if/else 分支
    _v = _get(values, "Output number of iterations executed")
    if _v is None:
        parts.append("Output number of iterations executed = off")
    elif _on(_v):
        parts.append("Output number of iterations executed = on")
    else:
        parts.append("Output number of iterations executed = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

