# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Logic and Bit Operations/Bit_to_Integer_Converter.md
"""块描述：Bit to Integer Converter（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Bit to Integer Converter"
TITLE = "Bit to Integer Converter"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Logic and Bit Operations/Bit_to_Integer_Converter.md",
    "Communications Toolbox/Utility Blocks/Bit_to_Integer_Converter.md",
    "HDL Coder/Logic and Bit Operations/Bit_to_Integer_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将位向量映射到对应的整数向量"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Bit to Integer Converter 模块将输入向量中的位组映射为输出向量中的整数。 如果 M 由 Number of bits per integer(M) 参数指定： 对于无符号整数，模块将每组 M 位映射为范围 [0, (2*M* – 1)] 内的整数。因此，输出向量长度是输入向量长度的 1/M、对于有符号整数，模块将每组 M 位映射为范围 [(–2*M*-1), (2*M* – 1 – 1)] 内的整数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入信号 bit scalar | column vector of bits"),
    ("Out", "output", "输出信号 integer | column vector of integers"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of bits per integer(M)", "Number of bits per integer(M)", "每个整数的位数", "value", "3"),
    ("Input bit order", "Input bit order", "输入位顺序", "choice", "MSB first"),
    ("After bit packing, treat resulting integer values as", "After bit packing, treat resulting integer values as", "位打包后有符号整数值的标志", "choice", "Unsigned"),
    ("Output data type", "Output data type", "输出数据类型", "value", "Inherit via internal rule"),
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
    # Number of bits per integer(M)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits per integer(M)")
    if _v in (None, ''):
        parts.append("每个整数的位数 = 3")
    else:
        parts.append("每个整数的位数 = " + _one(_v))
    # Input bit order：选择量，按文档取值分支
    _v = _get(values, "Input bit order")
    if _v is None:
        parts.append("输入位顺序 = MSB first")
    elif _same(_v, "MSB first"):
        parts.append("输入位顺序 = MSB first")
    elif _same(_v, "LSB first"):
        parts.append("输入位顺序 = LSB first")
    else:
        parts.append("输入位顺序 = " + _one(_v))
    # After bit packing, treat resulting integer values as：选择量，按文档取值分支
    _v = _get(values, "After bit packing, treat resulting integer values as")
    if _v is None:
        parts.append("位打包后有符号整数值的标志 = Unsigned")
    elif _same(_v, "Unsigned"):
        parts.append("位打包后有符号整数值的标志 = Unsigned")
    elif _same(_v, "Signed"):
        parts.append("位打包后有符号整数值的标志 = Signed")
    else:
        parts.append("位打包后有符号整数值的标志 = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit via internal rule")
    else:
        parts.append("输出数据类型 = " + _one(_v))

