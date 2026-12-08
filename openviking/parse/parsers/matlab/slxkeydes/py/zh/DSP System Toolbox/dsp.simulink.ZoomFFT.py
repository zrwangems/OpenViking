# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Transforms/Zoom_FFT.md
"""块描述：dsp.simulink.ZoomFFT（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.ZoomFFT"
TITLE = "Zoom FFT"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Transforms/Zoom_FFT.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "频谱某一部分的高分辨率 FFT"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Zoom FFT 模块计算信号在奈奎斯特区间内一部分频率上的快速傅里叶变换（FFT）。通过设置合适的抽取因子 D 和采样率 Fs，您可以选择要分析的频率带宽 BW，其中 BW = Fs/D。您还可以通过选择所需频带的中心频率，选择在奈奎斯特区间内要分析的特定频率范围。如果将 Sample rate mode 设置为 Use normalized frequency (0 to 1)，则该模块将 BW 设置为 2/D。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入数据 vector | matrix"),
    ("Fc", "input", "中心频率输入 real scalar"),
    ("Port_1", "", "Zoom FFT 输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Decimation factor", "Decimation factor", "抽取因子", "value", "2"),
    ("Specify center frequency from input port", "Specify center frequency from input port", "用于从输入端口指定中心频率的标志", "choice", "'off'"),
    ("Center frequency", "Center frequency", "中心频率", "value", "0"),
    ("Inherit FFT Length from input dimensions", "Inherit FFT Length from input dimensions", "用于从输入维度继承 FFT 长度的标志", "choice", "'on'"),
    ("FFT length", "FFT length", "FFT 长度", "value", "64"),
    ("Sample rate mode", "Sample rate mode", "指定输入采样率的模式 Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入采样率", "value", "44100"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "允许固定大小输入信号的任意帧长度", "toggle", "off"),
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
    # Decimation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation factor")
    if _v in (None, ''):
        parts.append("抽取因子 = 2")
    else:
        parts.append("抽取因子 = " + _one(_v))
    # Specify center frequency from input port：选择量，按文档取值分支
    _v = _get(values, "Specify center frequency from input port")
    if _v is None:
        parts.append("用于从输入端口指定中心频率的标志 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("用于从输入端口指定中心频率的标志 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("用于从输入端口指定中心频率的标志 = 'on'")
    else:
        parts.append("用于从输入端口指定中心频率的标志 = " + _one(_v))
    # Center frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency")
    if _v in (None, ''):
        parts.append("中心频率 = 0")
    else:
        parts.append("中心频率 = " + _one(_v))
    # Inherit FFT Length from input dimensions：选择量，按文档取值分支
    _v = _get(values, "Inherit FFT Length from input dimensions")
    if _v is None:
        parts.append("用于从输入维度继承 FFT 长度的标志 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("用于从输入维度继承 FFT 长度的标志 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("用于从输入维度继承 FFT 长度的标志 = 'off'")
    else:
        parts.append("用于从输入维度继承 FFT 长度的标志 = " + _one(_v))
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("FFT 长度 = 64")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Sample rate mode：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("指定输入采样率的模式 Use normalized frequency = Specify on dialog")
    elif _same(_v, "Inherit from input port"):
        parts.append("指定输入采样率的模式 Use normalized frequency = Inherit from input port")
    else:
        parts.append("指定输入采样率的模式 Use normalized frequency = " + _one(_v))
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入采样率 = 44100")
    else:
        parts.append("输入采样率 = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    elif _on(_v):
        parts.append("允许固定大小输入信号的任意帧长度 = 开")
    else:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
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

