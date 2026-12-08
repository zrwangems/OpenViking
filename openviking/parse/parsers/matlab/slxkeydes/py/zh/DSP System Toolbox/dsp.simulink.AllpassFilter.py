# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Implementations/Allpass_Filter.md
"""块描述：dsp.simulink.AllpassFilter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.AllpassFilter"
TITLE = "Allpass Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Implementations/Allpass_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "单节或多节全通滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Allpass Filter 模块使用单节或多节（级联）全通滤波器，独立对输入信号的每个通道进行滤波。您可以使用最小乘法器、波数字滤波器或格型结构来实现全通滤波器。 在最小乘法器形式中，该模块使用所需的最少乘法器数 n，以及 2*n* 个延迟单元和 2*n* 个加法器。在波数字滤波器形式中，该模块仅使用 n 个乘法器和 n 个延迟单元，代价是使用 3*n* 个加法器。格型结构使用 2*n* 个乘法器、n 个延迟单元和 2*n* 个加法器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入数据 column vector | row vector | matrix"),
    ("coeffs", "input", "全通滤波器系数 column vector | row vector | matrix"),
    ("Port_1", "output", "全通滤波器的输出 column vector | row vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Internal allpass structure", "Internal allpass structure", "滤波器结构", "choice", "Minimum multiplier"),
    ("Specify coefficients from input port", "Specify coefficients from input port", "用于指定全通多项式系数的标志", "toggle", "off"),
    ("Allpass polynomial coefficients", "Allpass polynomial coefficients", "最小乘法器形式的系数", "value", "[ -2^(-1/2), 1/2 ]"),
    ("Wave Digital Filter allpass coefficients", "Wave Digital Filter allpass coefficients", "波数字滤波器形式的系数", "value", "[ 1/2, -2^(1/2)/3 ]"),
    ("Indicate if last section is first order", "Indicate if last section is first order", "最后一节是否为一阶", "toggle", "off"),
    ("Lattice allpass coefficients", "Lattice allpass coefficients", "格型形式的系数", "value", "[-2^(1/2)/3, 1/2]"),
    ("View Filter Response", "View Filter Response", "可视化滤波器响应 button", "action", None),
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
    # Internal allpass structure：选择量，按文档取值分支
    _v = _get(values, "Internal allpass structure")
    if _v is None:
        parts.append("滤波器结构 = Minimum multiplier")
    elif _same(_v, "Minimum multiplier"):
        parts.append("滤波器结构 = Minimum multiplier")
    elif _same(_v, "Wave Digital Filter"):
        parts.append("滤波器结构 = Wave Digital Filter")
    elif _same(_v, "Lattice"):
        parts.append("滤波器结构 = Lattice")
    else:
        parts.append("滤波器结构 = " + _one(_v))
    # Specify coefficients from input port：开关量，if/else 分支
    _v = _get(values, "Specify coefficients from input port")
    if _v is None:
        parts.append("用于指定全通多项式系数的标志 = 关")
    elif _on(_v):
        parts.append("用于指定全通多项式系数的标志 = 开")
    else:
        parts.append("用于指定全通多项式系数的标志 = 关")
    # Allpass polynomial coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Allpass polynomial coefficients")
    if _v in (None, ''):
        parts.append("最小乘法器形式的系数 = [ -2^(-1/2), 1/2 ]")
    else:
        parts.append("最小乘法器形式的系数 = " + _one(_v))
    # Wave Digital Filter allpass coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Wave Digital Filter allpass coefficients")
    if _v in (None, ''):
        parts.append("波数字滤波器形式的系数 = [ 1/2, -2^(1/2)/3 ]")
    else:
        parts.append("波数字滤波器形式的系数 = " + _one(_v))
    # Indicate if last section is first order：开关量，if/else 分支
    _v = _get(values, "Indicate if last section is first order")
    if _v is None:
        parts.append("最后一节是否为一阶 = 关")
    elif _on(_v):
        parts.append("最后一节是否为一阶 = 开")
    else:
        parts.append("最后一节是否为一阶 = 关")
    # Lattice allpass coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Lattice allpass coefficients")
    if _v in (None, ''):
        parts.append("格型形式的系数 = [-2^(1/2)/3, 1/2]")
    else:
        parts.append("格型形式的系数 = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("可视化滤波器响应")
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

