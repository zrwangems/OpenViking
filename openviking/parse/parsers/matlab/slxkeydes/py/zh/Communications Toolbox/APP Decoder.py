# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Error Detection and Correction/Convolutional/APP_Decoder.md
"""块描述：APP Decoder（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "APP Decoder"
TITLE = "APP Decoder"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Error Detection and Correction/Convolutional/APP_Decoder.md",
    "Wireless HDL Toolbox/Error Detection and Correction/APP_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用并行级联解码方案解码输入信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Turbo Decoder 模块使用并行级联解码方案解码输入信号。该迭代解码方案使用 后验 概率 (APP) 解码器作为分量解码器、交织器和解交织器。两个分量解码器使用相同的网格结构和解码算法。有关详细信息，请参阅并行级联卷积解码方案和 APP Decoder。 此图标显示启用了所有端口的模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "并行级联码字 column vector"),
    ("IntrInd", "input", "交织器索引 column vector of integers"),
    ("InInd", "input", "输入索引 column vector of integers"),
    ("Out", "output", "解码消息 binary column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Trellis structure", "Trellis structure", "分量卷积码的网格描述", "value", "poly2trellis(4,[13 15],13)"),
    ("numInputSymbols", "numInputSymbols", "输入到编码器的符号数 2 K", "value", None),
    ("numOutputSymbols", "numOutputSymbols", "从编码器输出的符号数 2 N", "value", None),
    ("numStates", "numStates", "编码器中的状态数 power of 2", "value", None),
    ("nextStates", "nextStates", "下一状态 matrix of integers", "value", None),
    ("outputs", "outputs", "输出 matrix of octal numbers", "value", None),
    ("Source of interleaver indices", "Source of interleaver indices", "交织器索引的来源", "choice", "Property"),
    ("Interleaver indices", "Interleaver indices", "交织器索引", "value", "(64:-1:1).'"),
    ("Source of input indices", "Source of input indices", "输入索引的来源", "choice", "Auto"),
    ("Input indices", "Input indices", "输入索引", "value", "getTurboIOIndices(64,2,3)"),
    ("Decoding algorithm", "Decoding algorithm", "解码算法 True", "choice", "APP"),
    ("Number of scaling bits", "Number of scaling bits", "缩放比特数", "value", "3"),
    ("Number of decoding iterations", "Number of decoding iterations", "解码迭代次数", "value", "6"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Trellis structure：要填值或数据，取实例值或占位符
    _v = _get(values, "Trellis structure")
    if _v in (None, ''):
        parts.append("分量卷积码的网格描述 = poly2trellis(4,[13 15],13)")
    else:
        parts.append("分量卷积码的网格描述 = " + _one(_v))
    # numInputSymbols：要填值或数据，取实例值或占位符
    _v = _get(values, "numInputSymbols")
    if _v not in (None, ''):
        parts.append("输入到编码器的符号数 2 K = " + _one(_v))
    # numOutputSymbols：要填值或数据，取实例值或占位符
    _v = _get(values, "numOutputSymbols")
    if _v not in (None, ''):
        parts.append("从编码器输出的符号数 2 N = " + _one(_v))
    # numStates：要填值或数据，取实例值或占位符
    _v = _get(values, "numStates")
    if _v not in (None, ''):
        parts.append("编码器中的状态数 power of 2 = " + _one(_v))
    # nextStates：要填值或数据，取实例值或占位符
    _v = _get(values, "nextStates")
    if _v not in (None, ''):
        parts.append("下一状态 matrix of integers = " + _one(_v))
    # outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "outputs")
    if _v not in (None, ''):
        parts.append("输出 matrix of octal numbers = " + _one(_v))
    # Source of interleaver indices：选择量，按文档取值分支
    _v = _get(values, "Source of interleaver indices")
    if _v is None:
        parts.append("交织器索引的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("交织器索引的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("交织器索引的来源 = Input port")
    else:
        parts.append("交织器索引的来源 = " + _one(_v))
    # Interleaver indices：要填值或数据，取实例值或占位符
    _v = _get(values, "Interleaver indices")
    if _v in (None, ''):
        parts.append("交织器索引 = (64:-1:1).'")
    else:
        parts.append("交织器索引 = " + _one(_v))
    # Source of input indices：选择量，按文档取值分支
    _v = _get(values, "Source of input indices")
    if _v is None:
        parts.append("输入索引的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输入索引的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输入索引的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("输入索引的来源 = Input port")
    else:
        parts.append("输入索引的来源 = " + _one(_v))
    # Input indices：要填值或数据，取实例值或占位符
    _v = _get(values, "Input indices")
    if _v in (None, ''):
        parts.append("输入索引 = getTurboIOIndices(64,2,3)")
    else:
        parts.append("输入索引 = " + _one(_v))
    # Decoding algorithm：选择量，按文档取值分支
    _v = _get(values, "Decoding algorithm")
    if _v is None:
        parts.append("解码算法 True = APP")
    elif _same(_v, "APP"):
        parts.append("解码算法 True = APP")
    elif _same(_v, "Max*"):
        parts.append("解码算法 True = Max*")
    elif _same(_v, "Max"):
        parts.append("解码算法 True = Max")
    else:
        parts.append("解码算法 True = " + _one(_v))
    # Number of scaling bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of scaling bits")
    if _v in (None, ''):
        parts.append("缩放比特数 = 3")
    else:
        parts.append("缩放比特数 = " + _one(_v))
    # Number of decoding iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of decoding iterations")
    if _v in (None, ''):
        parts.append("解码迭代次数 = 6")
    else:
        parts.append("解码迭代次数 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

