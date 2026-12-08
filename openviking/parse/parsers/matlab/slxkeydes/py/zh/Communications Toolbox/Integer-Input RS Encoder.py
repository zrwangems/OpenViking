# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Error Detection and Correction/Block/Integer_Input_RS_Encoder.md
"""块描述：Integer-Input RS Encoder（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Integer-Input RS Encoder"
TITLE = "Integer-Input RS Encoder"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Error Detection and Correction/Block/Integer_Input_RS_Encoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从整数向量数据创建 Reed-Solomon 码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Integer-Input RS Encoder 模块创建 Reed-Solomon 码。 该码的符号是介于 0 和 2*M*-1 之间的整数，这些整数表示有限域 GF(2*M*) 的元素。M 的默认值是大于或等于 log2(N+1) 的最小整数，即 ceil(log2(N+1))。您可以通过为 GF(2*M*) 指定本原多项式来更改 M 的默认值，如下文“指定本原多项式”中所述。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "消息 integer column vector"),
    ("Out", "output", "Reed-Solomon 码字 integer column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Codeword length N", "Codeword length N", "码字长度", "value", "7"),
    ("Message length K", "Message length K", "消息字长度", "value", "3"),
    ("Shortened message length S", "Shortened message length S", "缩短的消息字长度", "value", "3"),
    ("Generator polynomial", "Generator polynomial", "生成多项式 rsgenpoly(7, 3, [], []", "value", "'double')"),
    ("Primitive polynomial", "Primitive polynomial", "本原多项式", "value", "'X^3 + X + 1'"),
    ("Puncture vector", "Puncture vector", "删余向量", "value", "[ones(2,1); zeros(2,1)]"),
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
    # Codeword length N：要填值或数据，取实例值或占位符
    _v = _get(values, "Codeword length N")
    if _v in (None, ''):
        parts.append("码字长度 = 7")
    else:
        parts.append("码字长度 = " + _one(_v))
    # Message length K：要填值或数据，取实例值或占位符
    _v = _get(values, "Message length K")
    if _v in (None, ''):
        parts.append("消息字长度 = 3")
    else:
        parts.append("消息字长度 = " + _one(_v))
    # Shortened message length S：要填值或数据，取实例值或占位符
    _v = _get(values, "Shortened message length S")
    if _v in (None, ''):
        parts.append("缩短的消息字长度 = 3")
    else:
        parts.append("缩短的消息字长度 = " + _one(_v))
    # Generator polynomial：要填值或数据，取实例值或占位符
    _v = _get(values, "Generator polynomial")
    if _v in (None, ''):
        parts.append("生成多项式 rsgenpoly(7, 3, [], [] = 'double')")
    else:
        parts.append("生成多项式 rsgenpoly(7, 3, [], [] = " + _one(_v))
    # Primitive polynomial：要填值或数据，取实例值或占位符
    _v = _get(values, "Primitive polynomial")
    if _v in (None, ''):
        parts.append("本原多项式 = 'X^3 + X + 1'")
    else:
        parts.append("本原多项式 = " + _one(_v))
    # Puncture vector：要填值或数据，取实例值或占位符
    _v = _get(values, "Puncture vector")
    if _v in (None, ''):
        parts.append("删余向量 = [ones(2,1); zeros(2,1)]")
    else:
        parts.append("删余向量 = " + _one(_v))

