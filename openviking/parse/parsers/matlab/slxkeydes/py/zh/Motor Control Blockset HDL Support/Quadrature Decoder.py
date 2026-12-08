# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Sensor Decoders/Quadrature_Decoder.md
"""块描述：Quadrature Decoder（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Quadrature Decoder"
TITLE = "Quadrature Decoder"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Sensor Decoders/Quadrature_Decoder.md",
    "Motor Control Blockset/Sensor Decoders/Quadrature_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算正交编码器的位置"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Quadrature Decoder 模块用于计算正交编码器的位置。 在计算正交编码器（和转子）的角位置（以度、弧度或标幺为单位）时，该模块会使用以下方法之一。 当前编码器计数值和前一个索引脉冲（如果索引脉冲可用）时编码器计数值之间的差值、当前编码器计数器值（索引脉冲不可用时）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Cnt", "input", "正交编码器计数器值 标量"),
    ("Idx", "input", "最后一个索引脉冲的正交编码器计数器值 标量"),
    ("CountsPerRev", "input", "为每次旋转生成的计数数量 标量"),
    ("1/CountsPerRev", "input", "为每次旋转生成的计数数量的倒数 标量"),
    ("θ m", "output", "正交编码器的角位置 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use input port for computed parameters (run-time motor swap)", "使用输入端口提供计算参数(运行时电机更换)", "启用 CountsPerRev 和 1/CountsPerRev 输入端口", "toggle", "off"),
    ("Data type for 1/CountsPerRev input", "1/CountsPerRev 输入的数据类型", "1/CountsPerRev 输入的数据类型", "choice", "single"),
    ("Encoder slits", "编码器刻线", "每个相位的刻度线数", "value", "1000"),
    ("Encoder counts per slit", "每个刻线的编码器计数", "为每个刻度线生成的计数数", "choice", "4"),
    ("Counter size", "计数器大小", "正交编码器计数器的大小 16", "choice", "bits"),
    ("External index count", "外部索引计数", "启用 Idx 输入端口", "toggle", "on"),
    ("Position unit", "位置单位", "角位置输出的单位", "choice", "Radians"),
    ("Position data type", "位置数据类型", "角位置输出的数据类型", "choice", "single"),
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
    # 使用输入端口提供计算参数(运行时电机更换)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("启用 CountsPerRev 和 1/CountsPerRev 输入端口 = 关")
    elif _on(_v):
        parts.append("启用 CountsPerRev 和 1/CountsPerRev 输入端口 = 开")
    else:
        parts.append("启用 CountsPerRev 和 1/CountsPerRev 输入端口 = 关")
    # 1/CountsPerRev 输入的数据类型：选择量，按文档取值分支
    _v = _get(values, "Data type for 1/CountsPerRev input")
    if _v is None:
        parts.append("1/CountsPerRev 输入的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("1/CountsPerRev 输入的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("1/CountsPerRev 输入的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("1/CountsPerRev 输入的数据类型 = 定点")
    else:
        parts.append("1/CountsPerRev 输入的数据类型 = " + _one(_v))
    # 编码器刻线：要填值或数据，取实例值或占位符
    _v = _get(values, "Encoder slits")
    if _v in (None, ''):
        parts.append("每个相位的刻度线数 = 1000")
    else:
        parts.append("每个相位的刻度线数 = " + _one(_v))
    # 每个刻线的编码器计数：选择量，按文档取值分支
    _v = _get(values, "Encoder counts per slit")
    if _v is None:
        parts.append("为每个刻度线生成的计数数 = 4")
    elif _same(_v, "4"):
        parts.append("为每个刻度线生成的计数数 = 4")
    elif _same(_v, "1"):
        parts.append("为每个刻度线生成的计数数 = 1")
    elif _same(_v, "2"):
        parts.append("为每个刻度线生成的计数数 = 2")
    else:
        parts.append("为每个刻度线生成的计数数 = " + _one(_v))
    # 计数器大小：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("正交编码器计数器的大小 16 = 位")
    elif _same(_v, "bits"):
        parts.append("正交编码器计数器的大小 16 = 位")
    elif _same(_v, "8 bits"):
        parts.append("正交编码器计数器的大小 16 = 8 位")
    elif _same(_v, "32 bits"):
        parts.append("正交编码器计数器的大小 16 = 32 位")
    else:
        parts.append("正交编码器计数器的大小 16 = " + _one(_v))
    # 外部索引计数：开关量，if/else 分支
    _v = _get(values, "External index count")
    if _v is None:
        parts.append("启用 Idx 输入端口 = 开")
    elif _on(_v):
        parts.append("启用 Idx 输入端口 = 开")
    else:
        parts.append("启用 Idx 输入端口 = 关")
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("角位置输出的单位 = 弧度")
    elif _same(_v, "Radians"):
        parts.append("角位置输出的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("角位置输出的单位 = 度")
    elif _same(_v, "Per unit"):
        parts.append("角位置输出的单位 = 标幺")
    else:
        parts.append("角位置输出的单位 = " + _one(_v))
    # 位置数据类型：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("角位置输出的数据类型 = 单精度")
    elif _same(_v, "single"):
        parts.append("角位置输出的数据类型 = 单精度")
    elif _same(_v, "double"):
        parts.append("角位置输出的数据类型 = 双精度")
    elif _same(_v, "fixed point"):
        parts.append("角位置输出的数据类型 = 定点")
    else:
        parts.append("角位置输出的数据类型 = " + _one(_v))

