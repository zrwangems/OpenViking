# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Sinks/Audio_Device_Writer.md
"""块描述：Audio Device Writer（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Audio Device Writer"
TITLE = "Audio Device Writer"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Sinks/Audio_Device_Writer.md",
    "DSP System Toolbox/Sinks/Audio_Device_Writer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "播放到声卡"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Audio Device Writer 模块将音频采样写入音频输出设备。 Audio Device Writer 模块的参数用于指定驱动程序、设备以及设备属性（如采样率和位深）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 scalar | vector | matrix"),
    ("Port_1", "output", "样本欠载数 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Driver", "Driver", "用于访问音频设备的驱动程序", "choice", "DirectSound"),
    ("Device", "Device", "用于播放音频采样的设备 default audio device", "value", None),
    ("Info", "Info", "查看有关音频输出配置的信息 button", "action", None),
    ("Inherit sample rate from input", "Inherit sample rate from input", "指定输入采样率的来源", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "设备用于播放音频数据的采样率", "value", "44100"),
    ("Device bit depth", "Device bit depth", "设备用于执行数模转换的数据类型 16-bit", "value", None),
    ("Use default channel mapping", "Use default channel mapping", "切换通道映射源", "toggle", "on"),
    ("Device output channels", "Device output channels", "指定非默认通道映射", "value", "[1:MaximumOutputChannels]"),
    ("Output number of samples underrun", "Output number of samples underrun", "指定用于输出欠载样本数的输出端口", "toggle", "off"),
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
    # Driver：选择量，按文档取值分支
    _v = _get(values, "Driver")
    if _v is None:
        parts.append("用于访问音频设备的驱动程序 = DirectSound")
    elif _same(_v, "DirectSound"):
        parts.append("用于访问音频设备的驱动程序 = DirectSound")
    elif _same(_v, "ASIO"):
        parts.append("用于访问音频设备的驱动程序 = ASIO")
    elif _same(_v, "WASAPI"):
        parts.append("用于访问音频设备的驱动程序 = WASAPI")
    else:
        parts.append("用于访问音频设备的驱动程序 = " + _one(_v))
    # Device：要填值或数据，取实例值或占位符
    _v = _get(values, "Device")
    if _v not in (None, ''):
        parts.append("用于播放音频采样的设备 default audio device = " + _one(_v))
    # Info：按钮型，只有帮助说明
    parts.append("查看有关音频输出配置的信息")
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("指定输入采样率的来源 = 开")
    elif _on(_v):
        parts.append("指定输入采样率的来源 = 开")
    else:
        parts.append("指定输入采样率的来源 = 关")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("设备用于播放音频数据的采样率 = 44100")
    else:
        parts.append("设备用于播放音频数据的采样率 = " + _one(_v))
    # Device bit depth：要填值或数据，取实例值或占位符
    _v = _get(values, "Device bit depth")
    if _v not in (None, ''):
        parts.append("设备用于执行数模转换的数据类型 16-bit = " + _one(_v))
    # Use default channel mapping：开关量，if/else 分支
    _v = _get(values, "Use default channel mapping")
    if _v is None:
        parts.append("切换通道映射源 = 开")
    elif _on(_v):
        parts.append("切换通道映射源 = 开")
    else:
        parts.append("切换通道映射源 = 关")
    # Device output channels：要填值或数据，取实例值或占位符
    _v = _get(values, "Device output channels")
    if _v in (None, ''):
        parts.append("指定非默认通道映射 = [1:MaximumOutputChannels]")
    else:
        parts.append("指定非默认通道映射 = " + _one(_v))
    # Output number of samples underrun：开关量，if/else 分支
    _v = _get(values, "Output number of samples underrun")
    if _v is None:
        parts.append("指定用于输出欠载样本数的输出端口 = 关")
    elif _on(_v):
        parts.append("指定用于输出欠载样本数的输出端口 = 开")
    else:
        parts.append("指定用于输出欠载样本数的输出端口 = 关")

