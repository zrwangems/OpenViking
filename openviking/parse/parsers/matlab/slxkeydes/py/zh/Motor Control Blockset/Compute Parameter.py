# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Signal Management/Compute_Parameter.md
"""块描述：Compute Parameter（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Compute Parameter"
TITLE = "Compute Parameter"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Signal Management/Compute_Parameter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过启用附加输入来扩展模块的功能"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Compute Parameter 模块扩展当前模型中可用的兼容模块的功能。该模块根据兼容模块的设置进行自定义，并通过输出总线或多个输出信号提供兼容模块所需的参数。 您可以使用 Compute Parameter 模块参数对话框，通过提供兼容模块的相对路径来选择兼容模块。该对话框列出当前模型中所有可用兼容模块的相对路径，然后您可以将这些路径复制到对话框中的 需要功能扩展的兼容模块的相对路径 字段。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("N pp", "input", "电机中可用的极对数 scalar"),
    ("R", "input", "定子绕组电阻 scalar"),
    ("R s", "input", "定子绕组电阻 scalar"),
    ("L d", "input", "沿 d 轴的定子绕组电感 scalar"),
    ("L q", "input", "沿 q 轴的定子绕组电感 scalar"),
    ("L ls", "input", "感应电机的定子漏电感 scalar"),
    ("L lr", "input", "感应电机的转子漏电感 scalar"),
    ("L m", "input", "感应电机的励磁电感 scalar"),
    ("f cutoff", "input", "内部高通滤波器的截止频率 scalar"),
    ("NumSlits", "input", "每相狭缝数 scalar"),
    ("CountsPerSlit", "input", "每个狭缝生成的计数数量 scalar"),
    ("ω 1 (RPM)", "input", "电机启动后 I-F 控制停止时的速度 scalar"),
    ("ω 2 (RPM)", "input", "重新进入 I-F 控制所需的速度 scalar"),
    ("ω max", "input", "支持的最大机械转速 scalar"),
    ("Imax (A)", "input", "I-F 控制期间的最大电机电流 scalar"),
    ("Max(Δω/Δt) (RPM/s)", "input", "I-F 控制期间的最大速度变化率 scalar"),
    ("I DecayRate (A/s)", "input", "I-F 控制期间的最大电流衰减率 scalar"),
    ("ζ", "input", "速度振荡阻尼系数值 scalar"),
    ("T Idle (s)", "input", "速度和电流保持恒定的时间 scalar"),
    ("K EEMF", "input", "Extended EMF 观测器增益 scalar"),
    ("f EEMF cutoff", "input", "EEMF 滤波器截止频率 scalar"),
    ("f Spd cutoff", "input", "转速滤波器截止频率 scalar"),
    ("f cutoff", "input", "低通滤波器截止频率 scalar"),
    ("K Spd p", "input", "转速观测器的比例增益 scalar"),
    ("K Spd i", "input", "转速观测器的积分增益 scalar"),
    ("K p", "input", "比例控制器增益 scalar"),
    ("K i", "input", "控制器的积分增益 scalar"),
    ("UseInternalK p K i", "input", "使用控制器的内部增益 0 | 1"),
    ("f max", "input", "最大适用输入频率 scalar"),
    ("ParameterBus", "output", "兼容模块的计算参数 bus"),
    ("CountsPerRev", "output", "每转计数数 scalar"),
    ("1/CountsPerRev", "output", "每转计数数的倒数 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Relative path of compatible block that needs functional extension", "Relative path of compatible block that needs functional extension", "兼容模块的相对路径", "choice", "blank"),
    ("Get a list of supported block paths in the model", "Get a list of supported block paths in the model", "获取兼容模块路径列表 button", "action", None),
    ("Supported block paths", "Supported block paths", "兼容模块路径列表 display cell", "value", None),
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
    # Relative path of compatible block that needs functional extension：选择量，按文档取值分支
    _v = _get(values, "Relative path of compatible block that needs functional extension")
    if _v is None:
        parts.append("兼容模块的相对路径 = blank")
    elif _same(_v, "blank"):
        parts.append("兼容模块的相对路径 = blank")
    elif _same(_v, "string"):
        parts.append("兼容模块的相对路径 = string")
    else:
        parts.append("兼容模块的相对路径 = " + _one(_v))
    # Get a list of supported block paths in the model：按钮型，只有帮助说明
    parts.append("获取兼容模块路径列表")
    # Supported block paths：要填值或数据，取实例值或占位符
    _v = _get(values, "Supported block paths")
    if _v not in (None, ''):
        parts.append("兼容模块路径列表 display cell = " + _one(_v))

