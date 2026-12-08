# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Error Detection and Correction/DVB_S2_BCH_Decoder.md
"""块描述：DVB-S2 BCH Decoder（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DVB-S2 BCH Decoder"
TITLE = "DVB-S2 BCH Decoder"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Error Detection and Correction/DVB_S2_BCH_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据 DVB-S2 标准从 BCH 码字解码并恢复消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "DVB-S2 BCH Decoder 模块根据数字视频广播卫星第二代 (DVB-S2) 标准 [[1]](dvbs2bchdecoder.html#mw_16676b84-6869-478c-814b-feef8b757aa7)，从 Bose-Chaudhuri-Hocquenghem (BCH) 码字中解码并恢复消息。该模块接受低密度奇偶校验 (LDPC) 解码后的码字数据位和控制信号流。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "码字数据位 scalar | vector"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("frameType", "input", "帧类型 scalar"),
    ("codeRateIdx", "input", "码率索引 integer"),
    ("data", "output", "解码后的消息位 scalar | vector"),
    ("ctrl", "output", "伴随样本流的控制信号 samplecontrol bus"),
    ("numCorrErr", "output", "已纠正错误数 scalar"),
    ("nextFrame", "output", "模块就绪指示 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("FEC frame type source", "FEC frame type source", "FEC 帧类型来源", "choice", "Property"),
    ("FEC frame type", "FEC frame type", "FEC 帧类型", "choice", "Normal"),
    ("Code rate source", "Code rate source", "码率来源", "choice", "Property"),
    ("Code rate", "Code rate", "码率", "value", "1/4"),
    ("Output number of corrected errors", "Output number of corrected errors", "已纠正错误数", "toggle", "off"),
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
    # FEC frame type source：选择量，按文档取值分支
    _v = _get(values, "FEC frame type source")
    if _v is None:
        parts.append("FEC 帧类型来源 = Property")
    elif _same(_v, "Property"):
        parts.append("FEC 帧类型来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("FEC 帧类型来源 = Input port")
    else:
        parts.append("FEC 帧类型来源 = " + _one(_v))
    # FEC frame type：选择量，按文档取值分支
    _v = _get(values, "FEC frame type")
    if _v is None:
        parts.append("FEC 帧类型 = Normal")
    elif _same(_v, "Normal"):
        parts.append("FEC 帧类型 = Normal")
    elif _same(_v, "Short"):
        parts.append("FEC 帧类型 = Short")
    else:
        parts.append("FEC 帧类型 = " + _one(_v))
    # Code rate source：选择量，按文档取值分支
    _v = _get(values, "Code rate source")
    if _v is None:
        parts.append("码率来源 = Property")
    elif _same(_v, "Property"):
        parts.append("码率来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("码率来源 = Input port")
    else:
        parts.append("码率来源 = " + _one(_v))
    # Code rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Code rate")
    if _v in (None, ''):
        parts.append("码率 = 1/4")
    else:
        parts.append("码率 = " + _one(_v))
    # Output number of corrected errors：开关量，if/else 分支
    _v = _get(values, "Output number of corrected errors")
    if _v is None:
        parts.append("已纠正错误数 = 关")
    elif _on(_v):
        parts.append("已纠正错误数 = 开")
    else:
        parts.append("已纠正错误数 = 关")

