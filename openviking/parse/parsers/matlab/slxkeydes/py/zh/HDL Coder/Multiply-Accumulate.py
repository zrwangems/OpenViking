# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Coder/HDL Operations/Multiply_Accumulate.md
"""块描述：Multiply-Accumulate（HDL Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Multiply-Accumulate"
TITLE = "Multiply-Accumulate"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Coder/HDL Operations/Multiply_Accumulate.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对输入执行乘加运算"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Multiply-Accumulate 模块对输入 a、b 和偏置 c 执行此运算，以计算结果 dataOut。 默认情况下，该模块以向量模式运行。输入 a 和 b 可以是标量、向量或二维矩阵。默认情况下，偏置值 c 等于零。该模块计算输入 a 和 b 的点积。可以通过将 Source 设置为 Dialog 或 Input port 来为 c 指定非零值。该模块将此偏置加到 a 和 b 的点积上。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("a", "input", "输入信号 vector | matrix | array | bus"),
    ("b", "input", "输入信号 scalar | vector | matrix | array | bus"),
    ("c", "input", "偏置信号 scalar | vector | matrix | array | bus"),
    ("startIn", "input", "累加开始控制信号 scalar | vector | matrix | array | bus"),
    ("validIn", "input", "有效输入控制信号 scalar | vector | matrix | array | bus"),
    ("endIn", "input", "累加结束控制信号 scalar | vector | matrix | array | bus"),
    ("dataOut", "output", "输出信号 scalar | vector | matrix | array | bus"),
    ("startOut", "output", "累加开始输出控制信号 scalar | vector | matrix | array | bus"),
    ("validOut", "output", "有效输出控制信号 scalar | vector | matrix | array | bus"),
    ("endOut", "output", "累加结束输出控制信号 scalar | vector | matrix | array | bus"),
    ("countOut", "output", "计数输出控制信号 scalar | vector | matrix | array | bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operation Mode", "Operation Mode", "输入的累加模式", "value", None),
    ("Bias", "Bias", "要加到输入点积上的偏移量 （'0.0'）", "value", None),
    ("Number of Samples", "Number of Samples", "有效累加输出信号的样本数 （'2'）", "value", None),
    ("Output data type", "Output data type", "模块输出的数据类型 Inherit: Inherit via back propagation", "value", None),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Valid output port", "Valid output port", "控制 validOut 输出端口的生成", "toggle", "off"),
    ("End input and output ports", "End input and output ports", "控制 endIn 输入端口和 endOut 输出端口的生成", "toggle", "off"),
    ("Start output port", "Start output port", "控制 startOut 输出端口的生成", "toggle", "off"),
    ("Count output port", "Count output port", "控制 countOut 输出端口的生成", "toggle", "off"),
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
    # Operation Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Operation Mode")
    if _v not in (None, ''):
        parts.append("输入的累加模式 = " + _one(_v))
    # Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v not in (None, ''):
        parts.append("要加到输入点积上的偏移量 （'0.0'） = " + _one(_v))
    # Number of Samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Samples")
    if _v not in (None, ''):
        parts.append("有效累加输出信号的样本数 （'2'） = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v not in (None, ''):
        parts.append("模块输出的数据类型 Inherit: Inherit via back propagation = " + _one(_v))
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = Floor")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # Valid output port：开关量，if/else 分支
    _v = _get(values, "Valid output port")
    if _v is None:
        parts.append("控制 validOut 输出端口的生成 = 关")
    elif _on(_v):
        parts.append("控制 validOut 输出端口的生成 = 开")
    else:
        parts.append("控制 validOut 输出端口的生成 = 关")
    # End input and output ports：开关量，if/else 分支
    _v = _get(values, "End input and output ports")
    if _v is None:
        parts.append("控制 endIn 输入端口和 endOut 输出端口的生成 = 关")
    elif _on(_v):
        parts.append("控制 endIn 输入端口和 endOut 输出端口的生成 = 开")
    else:
        parts.append("控制 endIn 输入端口和 endOut 输出端口的生成 = 关")
    # Start output port：开关量，if/else 分支
    _v = _get(values, "Start output port")
    if _v is None:
        parts.append("控制 startOut 输出端口的生成 = 关")
    elif _on(_v):
        parts.append("控制 startOut 输出端口的生成 = 开")
    else:
        parts.append("控制 startOut 输出端口的生成 = 关")
    # Count output port：开关量，if/else 分支
    _v = _get(values, "Count output port")
    if _v is None:
        parts.append("控制 countOut 输出端口的生成 = 关")
    elif _on(_v):
        parts.append("控制 countOut 输出端口的生成 = 开")
    else:
        parts.append("控制 countOut 输出端口的生成 = 关")

