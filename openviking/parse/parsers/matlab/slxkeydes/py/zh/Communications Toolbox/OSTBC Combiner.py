# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/MIMO/OSTBC_Combiner.md
"""块描述：OSTBC Combiner（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OSTBC Combiner"
TITLE = "OSTBC Combiner"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/MIMO/OSTBC_Combiner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用正交空时分组码合并输入"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "OSTBC Combiner 模块将输入信号（来自所有接收天线）和信道估计信号合并，以提取由正交空时分组码 (OSTBC) 编码的符号的软信息。输入信道估计不需要恒定，并且每次运行该模块时都可以变化。合并算法仅使用每个码字块第一个符号周期的估计。多输入多输出 (MIMO) 通信系统在 OSTBC 合并过程之后应用符号解调或解码。 该模块独立地对每个符号执行合并操作。合并算法取决于 OSTBC 的结构。有关详细信息，请参阅 OSTBC 合并算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Rx", "input", "接收信号 column vector | matrix | 3-D array"),
    ("cEst", "input", "信道估计 matrix | 3-D array | 4-D array"),
    ("Out", "output", "输出数据 matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of transmit antennas", "Number of transmit antennas", "发射天线数量", "choice", "2"),
    ("Rate", "Rate", "符号率", "choice", "3/4"),
    ("Number of receive antennas", "Number of receive antennas", "接收天线数量", "value", "1"),
    ("Rounding mode", "Rounding mode", "定点计算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对整数溢出进行饱和的选项", "toggle", "off"),
    ("Product Output", "Product Output", "分集合并中分子的复数乘积", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "分集合并中分子的求和", "choice", "Inherit: Inherit via internal rule"),
    ("Energy product output", "Energy product output", "分母中的复数乘积", "choice", "Inherit: Inherit via internal rule"),
    ("Energy accumulator", "Energy accumulator", "用于计算 MIMO 信道总能量的分母求和", "choice", "Inherit: Inherit via internal rule"),
    ("Division output", "Division output", "按 MIMO 信道总能量进行归一化的分集合并", "choice", "Inherit: Same as accumulator"),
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
    # Number of transmit antennas：选择量，按文档取值分支
    _v = _get(values, "Number of transmit antennas")
    if _v is None:
        parts.append("发射天线数量 = 2")
    elif _same(_v, "2"):
        parts.append("发射天线数量 = 2")
    elif _same(_v, "3"):
        parts.append("发射天线数量 = 3")
    elif _same(_v, "4"):
        parts.append("发射天线数量 = 4")
    else:
        parts.append("发射天线数量 = " + _one(_v))
    # Rate：选择量，按文档取值分支
    _v = _get(values, "Rate")
    if _v is None:
        parts.append("符号率 = 3/4")
    elif _same(_v, "3/4"):
        parts.append("符号率 = 3/4")
    elif _same(_v, "1/2"):
        parts.append("符号率 = 1/2")
    else:
        parts.append("符号率 = " + _one(_v))
    # Number of receive antennas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of receive antennas")
    if _v in (None, ''):
        parts.append("接收天线数量 = 1")
    else:
        parts.append("接收天线数量 = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("定点计算的舍入模式 = Floor")
    else:
        parts.append("定点计算的舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("对整数溢出进行饱和的选项 = 关")
    elif _on(_v):
        parts.append("对整数溢出进行饱和的选项 = 开")
    else:
        parts.append("对整数溢出进行饱和的选项 = 关")
    # Product Output：选择量，按文档取值分支
    _v = _get(values, "Product Output")
    if _v is None:
        parts.append("分集合并中分子的复数乘积 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("分集合并中分子的复数乘积 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("分集合并中分子的复数乘积 = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("分集合并中分子的复数乘积 = fixdt(1,16,0)")
    else:
        parts.append("分集合并中分子的复数乘积 = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("分集合并中分子的求和 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("分集合并中分子的求和 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("分集合并中分子的求和 = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("分集合并中分子的求和 = fixdt(1,16,0)")
    else:
        parts.append("分集合并中分子的求和 = " + _one(_v))
    # Energy product output：选择量，按文档取值分支
    _v = _get(values, "Energy product output")
    if _v is None:
        parts.append("分母中的复数乘积 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("分母中的复数乘积 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("分母中的复数乘积 = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("分母中的复数乘积 = fixdt(1,16,0)")
    else:
        parts.append("分母中的复数乘积 = " + _one(_v))
    # Energy accumulator：选择量，按文档取值分支
    _v = _get(values, "Energy accumulator")
    if _v is None:
        parts.append("用于计算 MIMO 信道总能量的分母求和 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("用于计算 MIMO 信道总能量的分母求和 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("用于计算 MIMO 信道总能量的分母求和 = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as energy product output"):
        parts.append("用于计算 MIMO 信道总能量的分母求和 = Inherit: Same as energy product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("用于计算 MIMO 信道总能量的分母求和 = fixdt(1,16,0)")
    else:
        parts.append("用于计算 MIMO 信道总能量的分母求和 = " + _one(_v))
    # Division output：选择量，按文档取值分支
    _v = _get(values, "Division output")
    if _v is None:
        parts.append("按 MIMO 信道总能量进行归一化的分集合并 = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("按 MIMO 信道总能量进行归一化的分集合并 = Inherit: Same as accumulator")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("按 MIMO 信道总能量进行归一化的分集合并 = fixdt(1,16,0)")
    else:
        parts.append("按 MIMO 信道总能量进行归一化的分集合并 = " + _one(_v))

