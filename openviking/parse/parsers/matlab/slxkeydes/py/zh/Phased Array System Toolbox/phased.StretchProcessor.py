# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Detection/Stretch_Processor.md
"""块描述：phased.StretchProcessor（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.StretchProcessor"
TITLE = "Stretch Processor"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/Stretch_Processor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于线性 FM 波形的 Stretch Processor"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Stretch Processor 模块对线性 FM 波形应用 stretch 处理。stretch 处理也称为去斜，是线性 FM 波形匹配滤波的一种替代方法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "输入信号 M -by- P complex-valued matrix"),
    ("PRF", "input", "脉冲重复频率 positive scalar"),
    ("Y", "output", "Stretch 处理后的信号 M -by- P complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Pulse width (s)", "Pulse width (s)", "脉冲持续时间", "value", "50e-6"),
    ("Specify PRF as", "Specify PRF as", "PRF 值的来源", "choice", "Property"),
    ("Pulse repetition frequency (Hz)", "Pulse repetition frequency (Hz)", "脉冲重复频率", "value", "1e4"),
    ("FM sweep slope (Hz/s)", "FM sweep slope (Hz/s)", "线性", "value", "FM sweep 2e9"),
    ("FM sweep interval", "FM sweep interval", "FM 扫频方向", "value", None),
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Reference range (m)", "Reference range (m)", "感兴趣距离的中心", "value", "5000"),
    ("Reference span (m)", "Reference span (m)", "感兴趣范围的跨度", "value", "500"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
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
    # Pulse width (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse width (s)")
    if _v in (None, ''):
        parts.append("脉冲持续时间 = 50e-6")
    else:
        parts.append("脉冲持续时间 = " + _one(_v))
    # Specify PRF as：选择量，按文档取值分支
    _v = _get(values, "Specify PRF as")
    if _v is None:
        parts.append("PRF 值的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("PRF 值的来源 = Property")
    elif _same(_v, "Auto"):
        parts.append("PRF 值的来源 = Auto")
    elif _same(_v, "Input port"):
        parts.append("PRF 值的来源 = Input port")
    else:
        parts.append("PRF 值的来源 = " + _one(_v))
    # Pulse repetition frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse repetition frequency (Hz)")
    if _v in (None, ''):
        parts.append("脉冲重复频率 = 1e4")
    else:
        parts.append("脉冲重复频率 = " + _one(_v))
    # FM sweep slope (Hz/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "FM sweep slope (Hz/s)")
    if _v in (None, ''):
        parts.append("线性 = FM 扫频的斜率 2e9")
    else:
        parts.append("线性 = " + _one(_v))
    # FM sweep interval：要填值或数据，取实例值或占位符
    _v = _get(values, "FM sweep interval")
    if _v not in (None, ''):
        parts.append("FM 扫频方向 = " + _one(_v))
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # Reference range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference range (m)")
    if _v in (None, ''):
        parts.append("感兴趣距离的中心 = 5000")
    else:
        parts.append("感兴趣距离的中心 = " + _one(_v))
    # Reference span (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference span (m)")
    if _v in (None, ''):
        parts.append("感兴趣范围的跨度 = 500")
    else:
        parts.append("感兴趣范围的跨度 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))

