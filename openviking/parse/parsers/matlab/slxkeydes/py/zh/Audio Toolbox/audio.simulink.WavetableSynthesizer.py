# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Sources/Wavetable_Synthesizer.md
"""块描述：audio.simulink.WavetableSynthesizer（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.WavetableSynthesizer"
TITLE = "Wavetable Synthesizer"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Sources/Wavetable_Synthesizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从单周期波形生成周期信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Wavetable Synthesizer 模块生成具有可调参数的周期信号。该周期信号由缓存为 Wavetable Synthesizer 模块的 Single-cycle waveform 参数的单周期波形定义。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WT", "input", "单周期波形 vector of real values"),
    ("F", "input", "输出波频率 (Hz) nonnegative scalar | vector of nonnegative values"),
    ("A", "input", "输出波幅度 nonnegative scalar"),
    ("DC", "input", "输出波直流偏移 scalar"),
    ("Port_1", "output", "输出信号 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Single-cycle waveform", "Single-cycle waveform", "波表", "value", "sin(2*pi*(0:511)/512)"),
    ("Output wave frequency (Hz)", "Output wave frequency (Hz)", "生成信号的频率", "value", "100"),
    ("Output wave amplitude", "Output wave amplitude", "生成信号的幅度", "value", "1"),
    ("Output wave phase offset", "Output wave phase offset", "生成信号的归一化相位偏移", "value", "0"),
    ("Output wave DC offset", "Output wave DC offset", "添加到生成信号每个元素的值", "value", "0"),
    ("Samples per frame", "Samples per frame", "模块输出的每帧采样点数", "value", "512"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "生成信号的采样率", "value", "44100"),
    ("Output data type", "Output data type", "生成信号的数据类型", "choice", "double"),
    ("Simulate using", "Simulate using", "指定要运行的仿真类型", "choice", "Code generation"),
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
    # Single-cycle waveform：要填值或数据，取实例值或占位符
    _v = _get(values, "Single-cycle waveform")
    if _v in (None, ''):
        parts.append("波表 = sin(2*pi*(0:511)/512)")
    else:
        parts.append("波表 = " + _one(_v))
    # Output wave frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output wave frequency (Hz)")
    if _v in (None, ''):
        parts.append("生成信号的频率 = 100")
    else:
        parts.append("生成信号的频率 = " + _one(_v))
    # Output wave amplitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Output wave amplitude")
    if _v in (None, ''):
        parts.append("生成信号的幅度 = 1")
    else:
        parts.append("生成信号的幅度 = " + _one(_v))
    # Output wave phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Output wave phase offset")
    if _v in (None, ''):
        parts.append("生成信号的归一化相位偏移 = 0")
    else:
        parts.append("生成信号的归一化相位偏移 = " + _one(_v))
    # Output wave DC offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Output wave DC offset")
    if _v in (None, ''):
        parts.append("添加到生成信号每个元素的值 = 0")
    else:
        parts.append("添加到生成信号每个元素的值 = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("模块输出的每帧采样点数 = 512")
    else:
        parts.append("模块输出的每帧采样点数 = " + _one(_v))
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("生成信号的采样率 = 44100")
    else:
        parts.append("生成信号的采样率 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("生成信号的数据类型 = double")
    elif _same(_v, "double"):
        parts.append("生成信号的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("生成信号的数据类型 = single")
    else:
        parts.append("生成信号的数据类型 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("指定要运行的仿真类型 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("指定要运行的仿真类型 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("指定要运行的仿真类型 = Interpreted execution")
    else:
        parts.append("指定要运行的仿真类型 = " + _one(_v))

