# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Implementations/MIMO_FIR_Filter.md
"""块描述：dsp.simulink.MIMOFIRFilter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.MIMOFIRFilter"
TITLE = "MIMO FIR Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Implementations/MIMO_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过多径 MIMO FIR 滤波器对输入信号进行滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MIMO FIR Filter 模块对包含多个时域 FIR 滤波器的多输入多输出（MIMO）系统进行建模。该模块执行时域滤波，其中滤波操作涉及输入通道与该特定路径上的 FIR 滤波器之间的卷积。您可以使用 Numerator 参数，或通过 Num 输入端口直接指定多个滤波器的系数。 使用 Number of propagation paths 参数，您可以指定每对输入和输出通道之间的路径数。每条路径包含一个长度相同的时域 FIR 滤波器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "数据输入 vector | matrix"),
    ("Num", "input", "时域 FIR 滤波器系数 row vector | matrix"),
    ("y", "output", "滤波后输出 vector | matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Numerator source", "Numerator source", "FIR 滤波器系数的来源", "choice", "Property"),
    ("Numerator", "Numerator", "时域 FIR 滤波器系数", "value", "[ 0.5 0.5; 0.75 0.25 ]"),
    ("Number of propagation paths", "Number of propagation paths", "每对输入和输出通道之间的传播路径数", "value", "1"),
    ("Sum filtered output contributions from all input channels", "Sum filtered output contributions from all input channels", "用于对所有输入通道的滤波输出贡献求和的选项", "toggle", "on"),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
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
    # Numerator source：选择量，按文档取值分支
    _v = _get(values, "Numerator source")
    if _v is None:
        parts.append("FIR 滤波器系数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("FIR 滤波器系数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("FIR 滤波器系数的来源 = Input port")
    else:
        parts.append("FIR 滤波器系数的来源 = " + _one(_v))
    # Numerator：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator")
    if _v in (None, ''):
        parts.append("时域 FIR 滤波器系数 = [ 0.5 0.5; 0.75 0.25 ]")
    else:
        parts.append("时域 FIR 滤波器系数 = " + _one(_v))
    # Number of propagation paths：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of propagation paths")
    if _v in (None, ''):
        parts.append("每对输入和输出通道之间的传播路径数 = 1")
    else:
        parts.append("每对输入和输出通道之间的传播路径数 = " + _one(_v))
    # Sum filtered output contributions from all input channels：开关量，if/else 分支
    _v = _get(values, "Sum filtered output contributions from all input channels")
    if _v is None:
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = 开")
    elif _on(_v):
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = 开")
    else:
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = 关")
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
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

