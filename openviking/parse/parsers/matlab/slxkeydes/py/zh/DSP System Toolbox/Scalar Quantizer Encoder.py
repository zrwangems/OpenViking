# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Quantizers/Scalar_Quantizer_Encoder.md
"""块描述：Scalar Quantizer Encoder（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Scalar Quantizer Encoder"
TITLE = "Scalar Quantizer Encoder"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Quantizers/Scalar_Quantizer_Encoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过将每个输入值与量化区域的索引值相关联来对其进行编码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Scalar Quantizer Encoder 模块通过将输入值与 Boundary points 参数中定义的量化器边界点进行比较，将每个输入值映射到某个量化区域。该模块输出关联区域的从零开始的索引。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("U", "input", "输入数据值 vector | matrix"),
    ("B", "input", "Boundary points vector"),
    ("C", "input", "码本值 vector"),
    ("I", "output", "索引值 vector | matrix"),
    ("Q(U)", "output", "量化输出值 vector | matrix"),
    ("Err", "output", "量化误差 vector | matrix"),
    ("S", "output", "裁剪状态 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of quantizer parameters", "Source of quantizer parameters", "量化器参数来源", "choice", "Specify via dialog"),
    ("Partitioning", "Partitioning", "分区方法", "choice", "Bounded"),
    ("Boundary points", "Boundary points", "Boundary points", "value", "[1:10]"),
    ("Searching method", "Searching method", "搜索方法", "choice", "Linear"),
    ("Tie-breaking rule", "Tie-breaking rule", "输入值与边界点相同时的操作", "choice", "Choose the lower index"),
    ("Output codeword", "Output codeword", "输出码字", "toggle", "off"),
    ("Output quantization error", "Output quantization error", "输出量化误差", "toggle", "off"),
    ("Codebook", "Codebook", "量化输出值", "value", "[1.5:9.5]"),
    ("Output clipping status", "Output clipping status", "输出裁剪状态", "toggle", "off"),
    ("Action for out of range input", "Action for out of range input", "输入超出范围时的操作", "choice", "Clip"),
    ("Index output data type", "Index output data type", "索引输出数据类型", "value", "int32"),
    ("Rounding mode", "Rounding mode", "舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对整数溢出进行饱和", "toggle", "off"),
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
    # Source of quantizer parameters：选择量，按文档取值分支
    _v = _get(values, "Source of quantizer parameters")
    if _v is None:
        parts.append("量化器参数来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("量化器参数来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("量化器参数来源 = Input port")
    else:
        parts.append("量化器参数来源 = " + _one(_v))
    # Partitioning：选择量，按文档取值分支
    _v = _get(values, "Partitioning")
    if _v is None:
        parts.append("分区方法 = Bounded")
    elif _same(_v, "Bounded"):
        parts.append("分区方法 = Bounded")
    elif _same(_v, "Unbounded"):
        parts.append("分区方法 = Unbounded")
    else:
        parts.append("分区方法 = " + _one(_v))
    # Boundary points：要填值或数据，取实例值或占位符
    _v = _get(values, "Boundary points")
    if _v in (None, ''):
        parts.append("Boundary points = [1:10]")
    else:
        parts.append("Boundary points = " + _one(_v))
    # Searching method：选择量，按文档取值分支
    _v = _get(values, "Searching method")
    if _v is None:
        parts.append("搜索方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("搜索方法 = Linear")
    elif _same(_v, "Binary"):
        parts.append("搜索方法 = Binary")
    else:
        parts.append("搜索方法 = " + _one(_v))
    # Tie-breaking rule：选择量，按文档取值分支
    _v = _get(values, "Tie-breaking rule")
    if _v is None:
        parts.append("输入值与边界点相同时的操作 = Choose the lower index")
    elif _same(_v, "Choose the lower index"):
        parts.append("输入值与边界点相同时的操作 = Choose the lower index")
    elif _same(_v, "Choose the higher index"):
        parts.append("输入值与边界点相同时的操作 = Choose the higher index")
    else:
        parts.append("输入值与边界点相同时的操作 = " + _one(_v))
    # Output codeword：开关量，if/else 分支
    _v = _get(values, "Output codeword")
    if _v is None:
        parts.append("输出码字 = 关")
    elif _on(_v):
        parts.append("输出码字 = 开")
    else:
        parts.append("输出码字 = 关")
    # Output quantization error：开关量，if/else 分支
    _v = _get(values, "Output quantization error")
    if _v is None:
        parts.append("输出量化误差 = 关")
    elif _on(_v):
        parts.append("输出量化误差 = 开")
    else:
        parts.append("输出量化误差 = 关")
    # Codebook：要填值或数据，取实例值或占位符
    _v = _get(values, "Codebook")
    if _v in (None, ''):
        parts.append("量化输出值 = [1.5:9.5]")
    else:
        parts.append("量化输出值 = " + _one(_v))
    # Output clipping status：开关量，if/else 分支
    _v = _get(values, "Output clipping status")
    if _v is None:
        parts.append("输出裁剪状态 = 关")
    elif _on(_v):
        parts.append("输出裁剪状态 = 开")
    else:
        parts.append("输出裁剪状态 = 关")
    # Action for out of range input：选择量，按文档取值分支
    _v = _get(values, "Action for out of range input")
    if _v is None:
        parts.append("输入超出范围时的操作 = Clip")
    elif _same(_v, "Clip"):
        parts.append("输入超出范围时的操作 = Clip")
    elif _same(_v, "Clip and warn"):
        parts.append("输入超出范围时的操作 = Clip and warn")
    elif _same(_v, "Error"):
        parts.append("输入超出范围时的操作 = Error")
    else:
        parts.append("输入超出范围时的操作 = " + _one(_v))
    # Index output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Index output data type")
    if _v in (None, ''):
        parts.append("索引输出数据类型 = int32")
    else:
        parts.append("索引输出数据类型 = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("舍入模式 = Floor")
    else:
        parts.append("舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("对整数溢出进行饱和 = 关")
    elif _on(_v):
        parts.append("对整数溢出进行饱和 = 开")
    else:
        parts.append("对整数溢出进行饱和 = 关")

