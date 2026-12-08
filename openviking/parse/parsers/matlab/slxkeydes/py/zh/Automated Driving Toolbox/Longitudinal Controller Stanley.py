# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Vehicle Control/Longitudinal_Controller_Stanley.md
"""块描述：Longitudinal Controller Stanley（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Longitudinal Controller Stanley"
TITLE = "Longitudinal Controller Stanley"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Vehicle Control/Longitudinal_Controller_Stanley.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 Stanley 方法控制车辆的纵向速度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Longitudinal Controller Stanley 模块计算加速度和减速度命令（以米/秒为单位），这些命令用于控制车辆速度。指定参考速度、当前速度和当前行驶方向。控制器使用 Stanley 方法 [[1]](lateralcontrollerstanley.html#mw_160e9ca0-d791-4542-8685-77b52dbb6161) 计算这些命令，该模块将其实现为带积分抗饱和的离散比例积分 (PI) 控制器。有关详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("RefVelocity", "input", "参考速度 real scalar"),
    ("CurrVelocity", "input", "当前速度 real scalar"),
    ("Direction", "input", "行驶方向 1 (forward motion) | -1 (reverse motion)"),
    ("Reset", "input", "用于重置速度误差积分的触发 0 (hold steady) | nonzero scalar (reset)"),
    ("AccelCmd", "output", "加速度命令 real scalar in the range [0, M A ]"),
    ("DecelCmd", "output", "减速度命令 real scalar in the range [0, M D ]"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Proportional gain, Kp", "Proportional gain, Kp", "比例增益", "value", "2.5"),
    ("Integral gain, Ki", "Integral gain, Ki", "积分增益", "value", "1"),
    ("Sample time (s)", "Sample time (s)", "采样时间", "value", "0.05"),
    ("Maximum longitudinal acceleration (m/s^2)", "Maximum longitudinal acceleration (m/s^2)", "最大纵向加速度", "value", "3"),
    ("Maximum longitudinal deceleration (m/s^2)", "Maximum longitudinal deceleration (m/s^2)", "最大纵向减速度", "value", "6"),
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
    # Proportional gain, Kp：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, Kp")
    if _v in (None, ''):
        parts.append("比例增益 = 2.5")
    else:
        parts.append("比例增益 = " + _one(_v))
    # Integral gain, Ki：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, Ki")
    if _v in (None, ''):
        parts.append("积分增益 = 1")
    else:
        parts.append("积分增益 = " + _one(_v))
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("采样时间 = 0.05")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Maximum longitudinal acceleration (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal acceleration (m/s^2)")
    if _v in (None, ''):
        parts.append("最大纵向加速度 = 3")
    else:
        parts.append("最大纵向加速度 = " + _one(_v))
    # Maximum longitudinal deceleration (m/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum longitudinal deceleration (m/s^2)")
    if _v in (None, ''):
        parts.append("最大纵向减速度 = 6")
    else:
        parts.append("最大纵向减速度 = " + _one(_v))

