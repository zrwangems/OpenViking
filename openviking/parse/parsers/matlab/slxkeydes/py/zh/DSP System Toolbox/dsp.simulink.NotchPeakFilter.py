# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Designs/Notch_Peak_Filter.md
"""块描述：dsp.simulink.NotchPeakFilter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.NotchPeakFilter"
TITLE = "Notch-Peak Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Designs/Notch_Peak_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "设计二阶可调陷波和峰值 IIR 滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Notch-Peak Filter 模块使用指定的中心频率和 3 dB 带宽随时间对输入信号的每个通道进行滤波。此模块提供可调滤波器设计参数，使您能够在仿真运行期间调整滤波器特性。该模块根据模块对话框中设置的滤波器参数设计滤波器。输出端口属性（如数据类型、复数性和维度）与输入端口属性相同。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "输入信号 vector | matrix"),
    ("notch", "output", "陷波滤波器输出 vector | matrix"),
    ("peak", "output", "峰值滤波器输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter specification", "Filter specification", "滤波器设计规格", "choice", "Bandwidth and center frequency"),
    ("Specify bandwidth from input port", "Specify bandwidth from input port", "从输入端口指定 3 dB 带宽的选项", "toggle", "off"),
    ("3 dB bandwidth", "3 dB bandwidth", "3 dB 带宽", "value", "2205"),
    ("Specify center frequency from input port", "Specify center frequency from input port", "从输入端口指定中心频率的选项", "toggle", "off"),
    ("Center frequency of notch or peak", "Center frequency of notch or peak", "陷波或峰值中心频率", "value", "11025"),
    ("Specify bandwidth coefficient from input port", "Specify bandwidth coefficient from input port", "从输入端口指定带宽系数的选项", "toggle", "off"),
    ("Bandwidth coefficient", "Bandwidth coefficient", "带宽系数", "value", "0.72654"),
    ("Specify center frequency coefficient from input port", "Specify center frequency coefficient from input port", "用于从输入端口指定中心频率系数的选项", "toggle", "off"),
    ("Center frequency coefficient", "Center frequency coefficient", "中心频率系数", "value", "0"),
    ("Specify quality factor from input port", "Specify quality factor from input port", "用于从输入端口指定品质因数的选项", "toggle", "off"),
    ("Quality factor", "Quality factor", "陷波或峰值滤波器的品质因数", "value", "5"),
    ("Filter output", "Filter output", "滤波器输出响应 Notch and", "choice", "Peak"),
    ("Sample rate mode", "Sample rate mode", "用于指定输入采样率的模式 Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入的采样率", "value", "44100"),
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
    # Filter specification：选择量，按文档取值分支
    _v = _get(values, "Filter specification")
    if _v is None:
        parts.append("滤波器设计规格 = Bandwidth and center frequency")
    elif _same(_v, "Bandwidth and center frequency"):
        parts.append("滤波器设计规格 = Bandwidth and center frequency")
    elif _same(_v, "Coefficients"):
        parts.append("滤波器设计规格 = Coefficients")
    elif _same(_v, "Quality factor and center frequency"):
        parts.append("滤波器设计规格 = Quality factor and center frequency")
    else:
        parts.append("滤波器设计规格 = " + _one(_v))
    # Specify bandwidth from input port：开关量，if/else 分支
    _v = _get(values, "Specify bandwidth from input port")
    if _v is None:
        parts.append("从输入端口指定 3 dB 带宽的选项 = 关")
    elif _on(_v):
        parts.append("从输入端口指定 3 dB 带宽的选项 = 开")
    else:
        parts.append("从输入端口指定 3 dB 带宽的选项 = 关")
    # 3 dB bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "3 dB bandwidth")
    if _v in (None, ''):
        parts.append("3 dB 带宽 = 2205")
    else:
        parts.append("3 dB 带宽 = " + _one(_v))
    # Specify center frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify center frequency from input port")
    if _v is None:
        parts.append("从输入端口指定中心频率的选项 = 关")
    elif _on(_v):
        parts.append("从输入端口指定中心频率的选项 = 开")
    else:
        parts.append("从输入端口指定中心频率的选项 = 关")
    # Center frequency of notch or peak：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency of notch or peak")
    if _v in (None, ''):
        parts.append("陷波或峰值中心频率 = 11025")
    else:
        parts.append("陷波或峰值中心频率 = " + _one(_v))
    # Specify bandwidth coefficient from input port：开关量，if/else 分支
    _v = _get(values, "Specify bandwidth coefficient from input port")
    if _v is None:
        parts.append("从输入端口指定带宽系数的选项 = 关")
    elif _on(_v):
        parts.append("从输入端口指定带宽系数的选项 = 开")
    else:
        parts.append("从输入端口指定带宽系数的选项 = 关")
    # Bandwidth coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth coefficient")
    if _v in (None, ''):
        parts.append("带宽系数 = 0.72654")
    else:
        parts.append("带宽系数 = " + _one(_v))
    # Specify center frequency coefficient from input port：开关量，if/else 分支
    _v = _get(values, "Specify center frequency coefficient from input port")
    if _v is None:
        parts.append("用于从输入端口指定中心频率系数的选项 = 关")
    elif _on(_v):
        parts.append("用于从输入端口指定中心频率系数的选项 = 开")
    else:
        parts.append("用于从输入端口指定中心频率系数的选项 = 关")
    # Center frequency coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency coefficient")
    if _v in (None, ''):
        parts.append("中心频率系数 = 0")
    else:
        parts.append("中心频率系数 = " + _one(_v))
    # Specify quality factor from input port：开关量，if/else 分支
    _v = _get(values, "Specify quality factor from input port")
    if _v is None:
        parts.append("用于从输入端口指定品质因数的选项 = 关")
    elif _on(_v):
        parts.append("用于从输入端口指定品质因数的选项 = 开")
    else:
        parts.append("用于从输入端口指定品质因数的选项 = 关")
    # Quality factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Quality factor")
    if _v in (None, ''):
        parts.append("陷波或峰值滤波器的品质因数 = 5")
    else:
        parts.append("陷波或峰值滤波器的品质因数 = " + _one(_v))
    # Filter output：选择量，按文档取值分支
    _v = _get(values, "Filter output")
    if _v is None:
        parts.append("滤波器输出响应 Notch and = Peak")
    elif _same(_v, "Peak"):
        parts.append("滤波器输出响应 Notch and = Peak")
    elif _same(_v, "Notch"):
        parts.append("滤波器输出响应 Notch and = Notch")
    else:
        parts.append("滤波器输出响应 Notch and = " + _one(_v))
    # Sample rate mode：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Specify on dialog")
    elif _same(_v, "Inherit from input port"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Inherit from input port")
    else:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = " + _one(_v))
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入的采样率 = 44100")
    else:
        parts.append("输入的采样率 = " + _one(_v))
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

