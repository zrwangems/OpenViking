# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Filtering/CIC_Interpolator.md
"""块描述：CIC Interpolator（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CIC Interpolator"
TITLE = "CIC Interpolator"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/CIC_Interpolator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 CIC 滤波器对信号进行插值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CIC Interpolator 模块使用级联积分梳状 (CIC) 插值滤波器对输入信号进行插值。CIC 插值滤波器是一类线性相位有限脉冲响应 (FIR) 滤波器，由梳状部分和积分部分组成。CIC 插值滤波器结构由 N 个级联梳状滤波器节、一个 R 的速率变换因子以及 N 个级联积分器节组成。有关 CIC 插值滤波器的详细信息，请参阅算法。 该模块支持以下输入和输出组合。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar | column vector"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("R", "input", "可变插值率 scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "CIC 插值输出数据 scalar | column vector"),
    ("valid", "output", "指示有效的输出数据 scalar"),
    ("ready", "output", "指示模块已准备好接收新输入数据 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Interpolation factor source", "Interpolation factor source", "插值因子来源", "choice", "Property"),
    ("Interpolation factor (R)", "Interpolation factor (R)", "插值因子", "value", "2"),
    ("Interpolation factor (Rmax)", "Interpolation factor (Rmax)", "可变插值因子的上限", "value", "2"),
    ("Differential delay (M)", "Differential delay (M)", "差分延迟", "choice", "1"),
    ("Number of sections (N)", "Number of sections (N)", "积分器和梳状器的节数", "choice", "2"),
    ("Minimum number of cycles between valid input samples", "Minimum number of cycles between valid input samples", "有效输入样本之间的最小周期数", "choice", "1"),
    ("Gain correction", "Gain correction", "输出增益补偿", "toggle", "off"),
    ("Output data type", "Output data type", "输出数据类型", "choice", "Full precision"),
    ("Output word length", "Output word length", "输出字长", "value", "16"),
    ("Enable reset input port", "Enable reset input port", "启用复位输入端口的选项", "toggle", "off"),
    ("Use HDL global reset", "Use HDL global reset", "将数据路径寄存器连接到生成的 HDL 全局复位信号的选项", "toggle", "off"),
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
    # Interpolation factor source：选择量，按文档取值分支
    _v = _get(values, "Interpolation factor source")
    if _v is None:
        parts.append("插值因子来源 = Property")
    elif _same(_v, "Property"):
        parts.append("插值因子来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("插值因子来源 = Input port")
    else:
        parts.append("插值因子来源 = " + _one(_v))
    # Interpolation factor (R)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation factor (R)")
    if _v in (None, ''):
        parts.append("插值因子 = 2")
    else:
        parts.append("插值因子 = " + _one(_v))
    # Interpolation factor (Rmax)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation factor (Rmax)")
    if _v in (None, ''):
        parts.append("可变插值因子的上限 = 2")
    else:
        parts.append("可变插值因子的上限 = " + _one(_v))
    # Differential delay (M)：选择量，按文档取值分支
    _v = _get(values, "Differential delay (M)")
    if _v is None:
        parts.append("差分延迟 = 1")
    elif _same(_v, "1"):
        parts.append("差分延迟 = 1")
    elif _same(_v, "2"):
        parts.append("差分延迟 = 2")
    else:
        parts.append("差分延迟 = " + _one(_v))
    # Number of sections (N)：选择量，按文档取值分支
    _v = _get(values, "Number of sections (N)")
    if _v is None:
        parts.append("积分器和梳状器的节数 = 2")
    elif _same(_v, "2"):
        parts.append("积分器和梳状器的节数 = 2")
    elif _same(_v, "1"):
        parts.append("积分器和梳状器的节数 = 1")
    elif _same(_v, "3"):
        parts.append("积分器和梳状器的节数 = 3")
    elif _same(_v, "4"):
        parts.append("积分器和梳状器的节数 = 4")
    elif _same(_v, "5"):
        parts.append("积分器和梳状器的节数 = 5")
    elif _same(_v, "6"):
        parts.append("积分器和梳状器的节数 = 6")
    else:
        parts.append("积分器和梳状器的节数 = " + _one(_v))
    # Minimum number of cycles between valid input samples：选择量，按文档取值分支
    _v = _get(values, "Minimum number of cycles between valid input samples")
    if _v is None:
        parts.append("有效输入样本之间的最小周期数 = 1")
    elif _same(_v, "1"):
        parts.append("有效输入样本之间的最小周期数 = 1")
    elif _same(_v, "factors or multiples of R"):
        parts.append("有效输入样本之间的最小周期数 = factors or multiples of R")
    else:
        parts.append("有效输入样本之间的最小周期数 = " + _one(_v))
    # Gain correction：开关量，if/else 分支
    _v = _get(values, "Gain correction")
    if _v is None:
        parts.append("输出增益补偿 = 关")
    elif _on(_v):
        parts.append("输出增益补偿 = 开")
    else:
        parts.append("输出增益补偿 = 关")
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("输出数据类型 = Full precision")
    elif _same(_v, "Full precision"):
        parts.append("输出数据类型 = Full precision")
    elif _same(_v, "Same word length as input"):
        parts.append("输出数据类型 = Same word length as input")
    elif _same(_v, "Minimum section word lengths"):
        parts.append("输出数据类型 = Minimum section word lengths")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Output word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output word length")
    if _v in (None, ''):
        parts.append("输出字长 = 16")
    else:
        parts.append("输出字长 = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("启用复位输入端口的选项 = 关")
    elif _on(_v):
        parts.append("启用复位输入端口的选项 = 开")
    else:
        parts.append("启用复位输入端口的选项 = 关")
    # Use HDL global reset：开关量，if/else 分支
    _v = _get(values, "Use HDL global reset")
    if _v is None:
        parts.append("将数据路径寄存器连接到生成的 HDL 全局复位信号的选项 = 关")
    elif _on(_v):
        parts.append("将数据路径寄存器连接到生成的 HDL 全局复位信号的选项 = 开")
    else:
        parts.append("将数据路径寄存器连接到生成的 HDL 全局复位信号的选项 = 关")

