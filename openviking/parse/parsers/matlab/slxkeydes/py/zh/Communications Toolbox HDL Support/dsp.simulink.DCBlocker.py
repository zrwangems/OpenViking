# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox HDL Support/Comm Filters/DC_Blocker.md
"""块描述：dsp.simulink.DCBlocker（Communications Toolbox HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.DCBlocker"
TITLE = "DC Blocker"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Filters/DC_Blocker.md",
    "Communications Toolbox/Comm Filters/DC_Blocker.md",
    "Communications Toolbox/RF Impairments Correction/DC_Blocker.md",
    "DSP System Toolbox HDL Support/Signal Operations/DC_Blocker.md",
    "DSP System Toolbox/Signal Operations/DC_Blocker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用升余弦 FIR 滤波器应用匹配滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Raised Cosine Receive Filter 模块使用升余弦有限脉冲响应 (FIR) 滤波器对输入信号进行滤波，并可选地对滤波后的信号进行抽取。该 FIR 滤波器具有 (Filter span in symbols × Input samples per symbol + 1) 个抽头系数。模块图标显示该滤波器的脉冲响应。有关详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入信号 column vector | matrix"),
    ("Out", "output", "输出信号 column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter shape", "Filter shape", "滤波器形状", "choice", "Square root"),
    ("Rolloff factor", "Rolloff factor", "滚降因子", "value", "0.2"),
    ("Filter span in symbols", "Filter span in symbols", "滤波器跨度（以符号为单位）", "value", "10"),
    ("Input samples per symbol", "Input samples per symbol", "每个符号的输入样本数", "value", "8"),
    ("Decimation factor", "Decimation factor", "输入信号的抽取因子", "value", "8"),
    ("Decimation offset", "Decimation offset", "抽取偏移（以样本为单位） 0", "value", None),
    ("Linear amplitude filter gain", "Linear amplitude filter gain", "线性滤波器增益", "value", "1"),
    ("Input processing", "Input processing", "输入处理控制 Columns as channels", "choice", "(frame based)"),
    ("Rate options", "Rate options", "模块处理速率", "choice", "Enforce single-rate processing"),
    ("Export filter coefficients to workspace", "Export filter coefficients to workspace", "导出滤波器系数", "toggle", "off"),
    ("Coefficient variable name", "Coefficient variable name", "系数变量名称 rcRxFilt", "value", None),
    ("View Filter Response", "View Filter Response", "打开滤波器可视化工具 button", "action", None),
    ("Rounding mode", "Rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "定点运算的溢出模式", "toggle", "off"),
    ("Coefficients", "Coefficients", "系数数据类型", "choice", "Inherit: Same word length as input"),
    ("Product output", "Product output", "乘积输出数据类型", "choice", "Inherit: Same as input"),
    ("Accumulator", "Accumulator", "累加器数据类型", "choice", "Inherit: Same as product output"),
    ("Output", "Output", "输出数据类型", "choice", "Inherit: Same as accumulator"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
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
    # Filter shape：选择量，按文档取值分支
    _v = _get(values, "Filter shape")
    if _v is None:
        parts.append("滤波器形状 = Square root")
    elif _same(_v, "Square root"):
        parts.append("滤波器形状 = Square root")
    elif _same(_v, "Normal"):
        parts.append("滤波器形状 = Normal")
    else:
        parts.append("滤波器形状 = " + _one(_v))
    # Rolloff factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolloff factor")
    if _v in (None, ''):
        parts.append("滚降因子 = 0.2")
    else:
        parts.append("滚降因子 = " + _one(_v))
    # Filter span in symbols：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter span in symbols")
    if _v in (None, ''):
        parts.append("滤波器跨度（以符号为单位） = 10")
    else:
        parts.append("滤波器跨度（以符号为单位） = " + _one(_v))
    # Input samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Input samples per symbol")
    if _v in (None, ''):
        parts.append("每个符号的输入样本数 = 8")
    else:
        parts.append("每个符号的输入样本数 = " + _one(_v))
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("输入信号的抽取因子 = 8")
    else:
        parts.append("输入信号的抽取因子 = " + _one(_v))
    # Decimation offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation offset")
    if _v not in (None, ''):
        parts.append("抽取偏移（以样本为单位） 0 = " + _one(_v))
    # Linear amplitude filter gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear amplitude filter gain")
    if _v in (None, ''):
        parts.append("线性滤波器增益 = 1")
    else:
        parts.append("线性滤波器增益 = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("输入处理控制 Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("输入处理控制 Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("输入处理控制 Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("输入处理控制 Columns as channels = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("模块处理速率 = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("模块处理速率 = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("模块处理速率 = Allow multirate processing")
    else:
        parts.append("模块处理速率 = " + _one(_v))
    # Export filter coefficients to workspace：开关量，if/else 分支
    _v = _get(values, "Export filter coefficients to workspace")
    if _v is None:
        parts.append("导出滤波器系数 = 关")
    elif _on(_v):
        parts.append("导出滤波器系数 = 开")
    else:
        parts.append("导出滤波器系数 = 关")
    # Coefficient variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient variable name")
    if _v not in (None, ''):
        parts.append("系数变量名称 rcRxFilt = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("打开滤波器可视化工具")
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = Floor")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("定点运算的溢出模式 = 关")
    elif _on(_v):
        parts.append("定点运算的溢出模式 = 开")
    else:
        parts.append("定点运算的溢出模式 = 关")
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("系数数据类型 = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("系数数据类型 = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("系数数据类型 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("系数数据类型 = fixdt(1,16,0)")
    else:
        parts.append("系数数据类型 = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("乘积输出数据类型 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("乘积输出数据类型 = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("乘积输出数据类型 = fixdt(1,16,0)")
    else:
        parts.append("乘积输出数据类型 = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("累加器数据类型 = Inherit: Same as product output")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("累加器数据类型 = Inherit: Same as product output")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("累加器数据类型 = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("累加器数据类型 = fixdt(1,16,0)")
    else:
        parts.append("累加器数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("输出数据类型 = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("输出数据类型 = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("输出数据类型 = fixdt(1,16,0)")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")

