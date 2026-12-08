# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Wireless HDL Toolbox/Modulation/DVB_S2_Symbol_Demodulator.md
"""块描述：satcomhdl.internal.DVBS2SymbolDemodulator（Wireless HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "satcomhdl.internal.DVBS2SymbolDemodulator"
TITLE = "DVB-S2 Symbol Demodulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/DVB_S2_Symbol_Demodulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Demodulate complex constellation symbol to set of LLR values or data bits according to DVB-S2 standard"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The DVB-S2 Symbol Demodulator block demodulates complex data symbol to log-likelihood ratio (LLR) values or data bits based on the modulation types supported by the Digital Video Broadcast Satellite Second Generation (DVB-S2) standard [[1]]…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "Data symbols real-valued scalar | complex-valued scalar"),
    ("ctrl", "input", "Control signals accompanying sample stream samplecontrol bus"),
    ("valid", "input", "Indication of whether input data is valid scalar"),
    ("modIdx", "input", "Modulation index 0 | 1 | 2 | 3 | 4"),
    ("codeRateIdx", "input", "Code rate index 5 | 6 | 7 | 8 | 9 | 10"),
    ("nVar", "input", "Noise variance real-valued positive scalar"),
    ("data", "output", "Demodulated LLR values or data bits scalar | eight-element real-valued column vector"),
    ("ctrl", "output", "Control signals accompanying sample stream samplecontrol bus"),
    ("valid", "output", "Valid output data indication 0 | 1"),
    ("ready", "output", "Indicates block is ready 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Modulation source", "Modulation source", "Source for modulation type", "choice", "Input port"),
    ("Modulation", "Modulation", "Modulation type", "choice", "QPSK"),
    ("Code rate", "Code rate", "Code rate", "choice", "3/4"),
    ("Decision type", "Decision type", "Type of demapping", "choice", "Approximate log-likelihood ratio"),
    ("Output type", "Output type", "Type of output", "value", None),
    ("Unit average power", "Unit average power", "Unit average power", "toggle", "off"),
    ("Enable noise variance input port", "Enable noise variance input port", "Enable noise variance port", "toggle", "off"),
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
    # Modulation source：选择量，按文档取值分支
    _v = _get(values, "Modulation source")
    if _v is None:
        parts.append("Source for modulation type = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source for modulation type = Input port")
    elif _same(_v, "Property"):
        parts.append("Source for modulation type = Property")
    else:
        parts.append("Source for modulation type = " + _one(_v))
    # Modulation：选择量，按文档取值分支
    _v = _get(values, "Modulation")
    if _v is None:
        parts.append("Modulation type = QPSK")
    elif _same(_v, "QPSK"):
        parts.append("Modulation type = QPSK")
    elif _same(_v, "8-PSK"):
        parts.append("Modulation type = 8-PSK")
    elif _same(_v, "16-APSK"):
        parts.append("Modulation type = 16-APSK")
    elif _same(_v, "32-APSK"):
        parts.append("Modulation type = 32-APSK")
    elif _same(_v, "pi/2-BPSK"):
        parts.append("Modulation type = pi/2-BPSK")
    else:
        parts.append("Modulation type = " + _one(_v))
    # Code rate：选择量，按文档取值分支
    _v = _get(values, "Code rate")
    if _v is None:
        parts.append("Code rate = 3/4")
    elif _same(_v, "3/4"):
        parts.append("Code rate = 3/4")
    elif _same(_v, "2/3"):
        parts.append("Code rate = 2/3")
    elif _same(_v, "4/5"):
        parts.append("Code rate = 4/5")
    elif _same(_v, "5/6"):
        parts.append("Code rate = 5/6")
    elif _same(_v, "8/9"):
        parts.append("Code rate = 8/9")
    elif _same(_v, "9/10"):
        parts.append("Code rate = 9/10")
    else:
        parts.append("Code rate = " + _one(_v))
    # Decision type：选择量，按文档取值分支
    _v = _get(values, "Decision type")
    if _v is None:
        parts.append("Type of demapping = Approximate log-likelihood ratio")
    elif _same(_v, "Approximate log-likelihood ratio"):
        parts.append("Type of demapping = Approximate log-likelihood ratio")
    elif _same(_v, "Hard"):
        parts.append("Type of demapping = Hard")
    else:
        parts.append("Type of demapping = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("Type of output = " + _one(_v))
    # Unit average power：开关量，if/else 分支
    _v = _get(values, "Unit average power")
    if _v is None:
        parts.append("Unit average power = off")
    elif _on(_v):
        parts.append("Unit average power = on")
    else:
        parts.append("Unit average power = off")
    # Enable noise variance input port：开关量，if/else 分支
    _v = _get(values, "Enable noise variance input port")
    if _v is None:
        parts.append("Enable noise variance port = off")
    elif _on(_v):
        parts.append("Enable noise variance port = on")
    else:
        parts.append("Enable noise variance port = off")

