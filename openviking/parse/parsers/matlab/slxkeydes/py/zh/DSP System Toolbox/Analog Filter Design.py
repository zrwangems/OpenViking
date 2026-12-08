# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Designs/Analog_Filter_Design.md
"""块描述：Analog Filter Design（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Analog Filter Design"
TITLE = "Analog Filter Design"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Designs/Analog_Filter_Design.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "设计和实现模拟滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Analog Filter Design 模块在高通、低通、带通或带阻配置中设计并实现一个巴特沃斯、切比雪夫 I 型、切比雪夫 II 型、椭圆或贝塞尔滤波器。 您从对话框中的 Design method 和 Filter type 下拉列表中选择滤波器的设计和带配置。对于设计方法和带配置的每种组合，会显示一组适当的辅助参数。有关详细信息，请参阅设计/带组合表。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量"),
    ("Port_1", "output", "输出信号 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Design method", "设计方法", "滤波器设计", "choice", "Butterworth"),
    ("Filter type", "滤波器类型", "滤波器类型", "choice", "Lowpass"),
    ("Filter order", "滤波器阶数", "滤波器阶数", "value", "8"),
    ("Passband edge frequency (rad/s)", "通带边缘频率(弧度/秒)", "通带边缘频率", "value", "30"),
    ("Lower passband edge frequency (rad/s)", "下通带边缘频率(弧度/秒)", "下通带边缘频率", "value", "30"),
    ("Upper passband edge frequency (rad/s)", "上通带边缘频率(弧度/秒)", "上通带边缘频率", "value", "80"),
    ("Stopband edge frequency (rad/s)", "阻带边缘频率(弧度/秒)", "阻带边缘频率", "value", "30"),
    ("Lower stopband edge frequency (rad/s)", "下阻带边缘频率(弧度/秒)", "下阻带边缘频率", "value", "30"),
    ("Upper stopband edge frequency (rad/s)", "上阻带边缘频率(弧度/秒)", "上阻带边缘频率", "value", "80"),
    ("Passband ripple in dB", "通带波纹(dB)", "通带波纹", "value", "2"),
    ("Stopband attenuation in dB", "阻带衰减(dB)", "阻带衰减", "value", "40"),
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
    # 设计方法：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("滤波器设计 = 巴特沃斯")
    elif _same(_v, "Butterworth"):
        parts.append("滤波器设计 = 巴特沃斯")
    elif _same(_v, "Chebyshev I"):
        parts.append("滤波器设计 = 切比雪夫 I")
    elif _same(_v, "Chebyshev II"):
        parts.append("滤波器设计 = 切比雪夫 II")
    elif _same(_v, "Elliptic"):
        parts.append("滤波器设计 = 椭圆")
    elif _same(_v, "Bessel"):
        parts.append("滤波器设计 = 贝塞尔")
    else:
        parts.append("滤波器设计 = " + _one(_v))
    # 滤波器类型：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("滤波器类型 = 低通")
    elif _same(_v, "Lowpass"):
        parts.append("滤波器类型 = 低通")
    elif _same(_v, "Highpass"):
        parts.append("滤波器类型 = 高通")
    elif _same(_v, "Bandpass"):
        parts.append("滤波器类型 = 带通")
    elif _same(_v, "Bandstop"):
        parts.append("滤波器类型 = 带阻")
    else:
        parts.append("滤波器类型 = " + _one(_v))
    # 滤波器阶数：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("滤波器阶数 = 8")
    else:
        parts.append("滤波器阶数 = " + _one(_v))
    # 通带边缘频率(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband edge frequency (rad/s)")
    if _v in (None, ''):
        parts.append("通带边缘频率 = 30")
    else:
        parts.append("通带边缘频率 = " + _one(_v))
    # 下通带边缘频率(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower passband edge frequency (rad/s)")
    if _v in (None, ''):
        parts.append("下通带边缘频率 = 30")
    else:
        parts.append("下通带边缘频率 = " + _one(_v))
    # 上通带边缘频率(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper passband edge frequency (rad/s)")
    if _v in (None, ''):
        parts.append("上通带边缘频率 = 80")
    else:
        parts.append("上通带边缘频率 = " + _one(_v))
    # 阻带边缘频率(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband edge frequency (rad/s)")
    if _v in (None, ''):
        parts.append("阻带边缘频率 = 30")
    else:
        parts.append("阻带边缘频率 = " + _one(_v))
    # 下阻带边缘频率(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower stopband edge frequency (rad/s)")
    if _v in (None, ''):
        parts.append("下阻带边缘频率 = 30")
    else:
        parts.append("下阻带边缘频率 = " + _one(_v))
    # 上阻带边缘频率(弧度/秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper stopband edge frequency (rad/s)")
    if _v in (None, ''):
        parts.append("上阻带边缘频率 = 80")
    else:
        parts.append("上阻带边缘频率 = " + _one(_v))
    # 通带波纹(dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband ripple in dB")
    if _v in (None, ''):
        parts.append("通带波纹 = 2")
    else:
        parts.append("通带波纹 = " + _one(_v))
    # 阻带衰减(dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation in dB")
    if _v in (None, ''):
        parts.append("阻带衰减 = 40")
    else:
        parts.append("阻带衰减 = " + _one(_v))

