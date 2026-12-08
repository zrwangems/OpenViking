# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Filtering/Biquad_Filter.md
"""块描述：Biquad Filter（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Biquad Filter"
TITLE = "Biquad Filter"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/Biquad_Filter.md",
    "DSP System Toolbox HDL Support/Filtering/Biquad_Filter.md",
    "DSP System Toolbox/Filtering/Filter Implementations/Biquad_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对双二次 IIR (SOS) 滤波器进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Biquad Filter 模块使用指定的双二次无限冲激响应 (IIR) 滤波器独立地对输入信号的每个通道进行滤波。当您在对话框中指定滤波器系数时，该模块实现具有固定系数的静态滤波器。当您通过输入端口提供滤波器系数时，可以在仿真期间调整系数。 Biquad Filter 模块支持 Simulink® 状态记录功能。有关详细信息，请参阅 State (Simulink)。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "数据输入 vector | matrix"),
    ("Num", "input", "分子系数 matrix"),
    ("Den", "input", "分母系数 matrix"),
    ("g", "input", "缩放值 row vector"),
    ("Out", "output", "滤波后输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "操作模式", "choice", "Dialog parameters"),
    ("Filter", "Filter", "滤波器对象的名称", "choice", "BQF"),
    ("Filter structure", "Filter structure", "滤波器结构 Direct form", "choice", "II transposed"),
    ("SOS Matrix (Mx6)", "SOS Matrix (Mx6)", "SOS 矩阵", "value", "[1 0.3 0.4 1 0.1 0.2]"),
    ("Scale values", "Scale values", "缩放值", "value", "1"),
    ("Initial conditions", "Initial conditions", "初始条件", "value", "0"),
    ("Initial conditions on zeros side", "Initial conditions on zeros side", "零点侧的初始条件", "value", "0"),
    ("Initial conditions on poles side", "Initial conditions on poles side", "极点侧的初始条件", "value", "0"),
    ("Scale values mode", "Scale values mode", "指定缩放值的模式 Specify via input port", "choice", "(g)"),
    ("Action when the a0 values of the SOS matrix are not one", "Action when the a0 values of the SOS matrix are not one", "SOS 矩阵的 a0 值不为 1 时的操作", "choice", "Warning"),
    ("Optimize unity scale values", "Optimize unity scale values", "优化单位缩放值", "toggle", "on"),
    ("Input processing", "Input processing", "输入处理 Columns as channels", "choice", "(frame based)"),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
    ("Rounding mode", "Rounding mode", "舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Section input", "Section input", "节输入数据类型", "choice", "Same as input"),
    ("Section output", "Section output", "节输出数据类型", "choice", "Same as section input"),
    ("Multiplicand", "Multiplicand", "被乘数数据类型", "choice", "Same as output"),
    ("Coefficients", "Coefficients", "系数数据类型", "choice", "Same word length as input"),
    ("Product output", "Product output", "乘积输出数据类型", "choice", "Same as input"),
    ("Accumulator", "Accumulator", "累加器数据类型", "choice", "Same as product output"),
    ("States", "States", "状态数据类型", "choice", "Same as accumulator"),
    ("Output", "Output", "输出数据类型", "choice", "Same as accumulator"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置", "toggle", "off"),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("操作模式 = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("操作模式 = Dialog parameters")
    elif _same(_v, "Input port(s)"):
        parts.append("操作模式 = Input port(s)")
    elif _same(_v, "Filter object"):
        parts.append("操作模式 = Filter object")
    else:
        parts.append("操作模式 = " + _one(_v))
    # Filter：选择量，按文档取值分支
    _v = _get(values, "Filter")
    if _v is None:
        parts.append("滤波器对象的名称 = BQF")
    elif _same(_v, "BQF"):
        parts.append("滤波器对象的名称 = BQF")
    elif _same(_v, "dsp.BiquadFilter System object name"):
        parts.append("滤波器对象的名称 = dsp.BiquadFilter System object name")
    else:
        parts.append("滤波器对象的名称 = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("滤波器结构 Direct form = II transposed")
    elif _same(_v, "II transposed"):
        parts.append("滤波器结构 Direct form = II transposed")
    elif _same(_v, "Direct form I"):
        parts.append("滤波器结构 Direct form = Direct form I")
    elif _same(_v, "Direct form I transposed"):
        parts.append("滤波器结构 Direct form = Direct form I transposed")
    elif _same(_v, "Direct form II"):
        parts.append("滤波器结构 Direct form = Direct form II")
    else:
        parts.append("滤波器结构 Direct form = " + _one(_v))
    # SOS Matrix (Mx6)：要填值或数据，取实例值或占位符
    _v = _get(values, "SOS Matrix (Mx6)")
    if _v in (None, ''):
        parts.append("SOS 矩阵 = [1 0.3 0.4 1 0.1 0.2]")
    else:
        parts.append("SOS 矩阵 = " + _one(_v))
    # Scale values：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale values")
    if _v in (None, ''):
        parts.append("缩放值 = 1")
    else:
        parts.append("缩放值 = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("初始条件 = 0")
    else:
        parts.append("初始条件 = " + _one(_v))
    # Initial conditions on zeros side：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions on zeros side")
    if _v in (None, ''):
        parts.append("零点侧的初始条件 = 0")
    else:
        parts.append("零点侧的初始条件 = " + _one(_v))
    # Initial conditions on poles side：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions on poles side")
    if _v in (None, ''):
        parts.append("极点侧的初始条件 = 0")
    else:
        parts.append("极点侧的初始条件 = " + _one(_v))
    # Scale values mode：选择量，按文档取值分支
    _v = _get(values, "Scale values mode")
    if _v is None:
        parts.append("指定缩放值的模式 Specify via input port = (g)")
    elif _same(_v, "(g)"):
        parts.append("指定缩放值的模式 Specify via input port = (g)")
    elif _same(_v, "Assume all are unity and optimize"):
        parts.append("指定缩放值的模式 Specify via input port = Assume all are unity and optimize")
    else:
        parts.append("指定缩放值的模式 Specify via input port = " + _one(_v))
    # Action when the a0 values of the SOS matrix are not one：选择量，按文档取值分支
    _v = _get(values, "Action when the a0 values of the SOS matrix are not one")
    if _v is None:
        parts.append("SOS 矩阵的 a0 值不为 1 时的操作 = Warning")
    elif _same(_v, "Warning"):
        parts.append("SOS 矩阵的 a0 值不为 1 时的操作 = Warning")
    elif _same(_v, "None"):
        parts.append("SOS 矩阵的 a0 值不为 1 时的操作 = None")
    elif _same(_v, "Error"):
        parts.append("SOS 矩阵的 a0 值不为 1 时的操作 = Error")
    else:
        parts.append("SOS 矩阵的 a0 值不为 1 时的操作 = " + _one(_v))
    # Optimize unity scale values：开关量，if/else 分支
    _v = _get(values, "Optimize unity scale values")
    if _v is None:
        parts.append("优化单位缩放值 = 开")
    elif _on(_v):
        parts.append("优化单位缩放值 = 开")
    else:
        parts.append("优化单位缩放值 = 关")
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("输入处理 Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("输入处理 Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("输入处理 Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("输入处理 Columns as channels = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("舍入模式 = Floor")
    else:
        parts.append("舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Section input：选择量，按文档取值分支
    _v = _get(values, "Section input")
    if _v is None:
        parts.append("节输入数据类型 = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("节输入数据类型 = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("节输入数据类型 = Binary point scaling")
    else:
        parts.append("节输入数据类型 = " + _one(_v))
    # Section output：选择量，按文档取值分支
    _v = _get(values, "Section output")
    if _v is None:
        parts.append("节输出数据类型 = Same as section input")
    elif _same(_v, "Same as section input"):
        parts.append("节输出数据类型 = Same as section input")
    elif _same(_v, "Binary point scaling"):
        parts.append("节输出数据类型 = Binary point scaling")
    else:
        parts.append("节输出数据类型 = " + _one(_v))
    # Multiplicand：选择量，按文档取值分支
    _v = _get(values, "Multiplicand")
    if _v is None:
        parts.append("被乘数数据类型 = Same as output")
    elif _same(_v, "Same as output"):
        parts.append("被乘数数据类型 = Same as output")
    elif _same(_v, "Binary point scaling"):
        parts.append("被乘数数据类型 = Binary point scaling")
    else:
        parts.append("被乘数数据类型 = " + _one(_v))
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("系数数据类型 = Same word length as input")
    elif _same(_v, "Same word length as input"):
        parts.append("系数数据类型 = Same word length as input")
    elif _same(_v, "Specify word length"):
        parts.append("系数数据类型 = Specify word length")
    elif _same(_v, "Binary point scaling"):
        parts.append("系数数据类型 = Binary point scaling")
    else:
        parts.append("系数数据类型 = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("乘积输出数据类型 = Same as input")
    elif _same(_v, "Same as input"):
        parts.append("乘积输出数据类型 = Same as input")
    elif _same(_v, "Inherit via internal rule"):
        parts.append("乘积输出数据类型 = Inherit via internal rule")
    elif _same(_v, "Binary point scaling"):
        parts.append("乘积输出数据类型 = Binary point scaling")
    else:
        parts.append("乘积输出数据类型 = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("累加器数据类型 = Same as product output")
    elif _same(_v, "Same as product output"):
        parts.append("累加器数据类型 = Same as product output")
    elif _same(_v, "Same as input"):
        parts.append("累加器数据类型 = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("累加器数据类型 = Binary point scaling")
    else:
        parts.append("累加器数据类型 = " + _one(_v))
    # States：选择量，按文档取值分支
    _v = _get(values, "States")
    if _v is None:
        parts.append("状态数据类型 = Same as accumulator")
    elif _same(_v, "Same as accumulator"):
        parts.append("状态数据类型 = Same as accumulator")
    elif _same(_v, "Same as input"):
        parts.append("状态数据类型 = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("状态数据类型 = Binary point scaling")
    else:
        parts.append("状态数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 = Same as accumulator")
    elif _same(_v, "Same as accumulator"):
        parts.append("输出数据类型 = Same as accumulator")
    elif _same(_v, "Same as input"):
        parts.append("输出数据类型 = Same as input")
    elif _same(_v, "Binary point scaling"):
        parts.append("输出数据类型 = Binary point scaling")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("锁定数据类型设置 = 关")
    elif _on(_v):
        parts.append("锁定数据类型设置 = 开")
    else:
        parts.append("锁定数据类型设置 = 关")

