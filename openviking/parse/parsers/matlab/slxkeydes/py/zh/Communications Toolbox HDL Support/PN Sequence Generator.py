# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox HDL Support/Comm Sources/PN_Sequence_Generator.md
"""块描述：PN Sequence Generator（Communications Toolbox HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PN Sequence Generator"
TITLE = "PN Sequence Generator"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sources/PN_Sequence_Generator.md",
    "Communications Toolbox/Comm Sources/Sequence Generators/PN_Sequence_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成伪噪声序列"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PN Sequence Generator 模块使用线性反馈移位寄存器 (LFSR) 生成伪随机二进制数序列。伪噪声序列通常用于伪随机加扰，以及直接序列扩频系统中。有关详细信息，请参阅 More About。 这些图标显示启用了所有端口的模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Mask", "input", "输出掩码 binary vector"),
    ("oSiz", "input", "输出大小 integer"),
    ("Ref", "input", "参考输入 column vector"),
    ("Rst", "input", "重置序列生成器 0 | 1"),
    ("Out", "output", "伪随机噪声序列 binary vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Generator polynomial", "Generator polynomial", "生成多项式", "value", "'z^6 + z + 1'"),
    ("Initial states", "Initial states", "初始移位寄存器状态", "value", "[0 0 0 0 0 1]"),
    ("Output mask source", "Output mask source", "输出掩码源", "choice", "Dialog parameter"),
    ("Output mask vector (or scalar shift value)", "Output mask vector (or scalar shift value)", "输出掩码向量或标量移位值", "value", "0"),
    ("Output variable-size signals", "Output variable-size signals", "输出可变长度信号的选项", "toggle", "off"),
    ("Sample time", "Sample time", "输出采样时间", "value", "1"),
    ("Samples per frame", "Samples per frame", "Samples per frame", "value", "1"),
    ("Maximum output size source", "Maximum output size source", "最大输出大小来源", "choice", "Dialog parameter"),
    ("Maximum output size", "Maximum output size", "最大输出大小", "value", "[10 1]"),
    ("Reset on nonzero input", "Reset on nonzero input", "非零输入时重置", "toggle", "off"),
    ("Enable bit-packed outputs", "Enable bit-packed outputs", "启用位打包输出", "toggle", "off"),
    ("Number of packed bits", "Number of packed bits", "打包位数", "value", "8"),
    ("Interpret bit-packed values as signed", "Interpret bit-packed values as signed", "将位打包值解释为有符号", "toggle", "off"),
    ("Output data type", "Output data type", "输出数据类型", "value", "double"),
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
    # Generator polynomial：要填值或数据，取实例值或占位符
    _v = _get(values, "Generator polynomial")
    if _v in (None, ''):
        parts.append("生成多项式 = 'z^6 + z + 1'")
    else:
        parts.append("生成多项式 = " + _one(_v))
    # Initial states：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states")
    if _v in (None, ''):
        parts.append("初始移位寄存器状态 = [0 0 0 0 0 1]")
    else:
        parts.append("初始移位寄存器状态 = " + _one(_v))
    # Output mask source：选择量，按文档取值分支
    _v = _get(values, "Output mask source")
    if _v is None:
        parts.append("输出掩码源 = Dialog parameter")
    elif _same(_v, "Dialog parameter"):
        parts.append("输出掩码源 = Dialog parameter")
    elif _same(_v, "Input port"):
        parts.append("输出掩码源 = Input port")
    else:
        parts.append("输出掩码源 = " + _one(_v))
    # Output mask vector (or scalar shift value)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output mask vector (or scalar shift value)")
    if _v in (None, ''):
        parts.append("输出掩码向量或标量移位值 = 0")
    else:
        parts.append("输出掩码向量或标量移位值 = " + _one(_v))
    # Output variable-size signals：开关量，if/else 分支
    _v = _get(values, "Output variable-size signals")
    if _v is None:
        parts.append("输出可变长度信号的选项 = 关")
    elif _on(_v):
        parts.append("输出可变长度信号的选项 = 开")
    else:
        parts.append("输出可变长度信号的选项 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出采样时间 = 1")
    else:
        parts.append("输出采样时间 = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("Samples per frame = 1")
    else:
        parts.append("Samples per frame = " + _one(_v))
    # Maximum output size source：选择量，按文档取值分支
    _v = _get(values, "Maximum output size source")
    if _v is None:
        parts.append("最大输出大小来源 = Dialog parameter")
    elif _same(_v, "Dialog parameter"):
        parts.append("最大输出大小来源 = Dialog parameter")
    elif _same(_v, "Inherit from reference port"):
        parts.append("最大输出大小来源 = Inherit from reference port")
    else:
        parts.append("最大输出大小来源 = " + _one(_v))
    # Maximum output size：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum output size")
    if _v in (None, ''):
        parts.append("最大输出大小 = [10 1]")
    else:
        parts.append("最大输出大小 = " + _one(_v))
    # Reset on nonzero input：开关量，if/else 分支
    _v = _get(values, "Reset on nonzero input")
    if _v is None:
        parts.append("非零输入时重置 = 关")
    elif _on(_v):
        parts.append("非零输入时重置 = 开")
    else:
        parts.append("非零输入时重置 = 关")
    # Enable bit-packed outputs：开关量，if/else 分支
    _v = _get(values, "Enable bit-packed outputs")
    if _v is None:
        parts.append("启用位打包输出 = 关")
    elif _on(_v):
        parts.append("启用位打包输出 = 开")
    else:
        parts.append("启用位打包输出 = 关")
    # Number of packed bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of packed bits")
    if _v in (None, ''):
        parts.append("打包位数 = 8")
    else:
        parts.append("打包位数 = " + _one(_v))
    # Interpret bit-packed values as signed：开关量，if/else 分支
    _v = _get(values, "Interpret bit-packed values as signed")
    if _v is None:
        parts.append("将位打包值解释为有符号 = 关")
    elif _on(_v):
        parts.append("将位打包值解释为有符号 = 开")
    else:
        parts.append("将位打包值解释为有符号 = 关")
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = double")
    else:
        parts.append("输出数据类型 = " + _one(_v))

