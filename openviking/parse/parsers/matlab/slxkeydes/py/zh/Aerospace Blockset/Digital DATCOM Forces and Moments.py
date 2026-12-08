# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Aerodynamics/Digital_DATCOM_Forces_and_Moments.md
"""块描述：Digital DATCOM Forces and Moments（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Digital DATCOM Forces and Moments"
TITLE = "Digital DATCOM Forces and Moments"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Aerodynamics/Digital_DATCOM_Forces_and_Moments.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 Digital DATCOM 静态和动态稳定性导数计算气动力和气动力矩"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Digital DATCOM Forces and Moments 模块使用来自 Digital DATCOM 的气动系数，计算绕重心的气动力和气动力矩。 Digital DATCOM Forces and Moments 模块的端口标签会根据从 Units 列表中选择的输入和输出单位而变化。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "迎角 scalar"),
    ("Port_2", "input", "侧滑角 scalar"),
    ("Port_3", "input", "马赫数 scalar"),
    ("Port_4", "input", "高度 scalar"),
    ("Port_5", "input", "动压 scalar"),
    ("Port_6", "input", "速度 three-element vector"),
    ("Port_7", "input", "迎角变化率 scalar"),
    ("Port_8", "input", "机体角速度 three-element vector"),
    ("Port_9", "input", "地面高度 scalar"),
    ("Port_10", "input", "操纵面偏转 scalar"),
    ("Port_1", "output", "重心处的气动力 three-element vector"),
    ("Port_2", "output", "重心处的气动力矩 three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "单位 Metric", "choice", "(MKS)"),
    ("Digital DATCOM structure", "Digital DATCOM structure", "Digital", "value", None),
    ("Force axes", "Force axes", "气动力的坐标系", "choice", "Body"),
    ("Interpolation method", "Interpolation method", "插值方法", "choice", "None - flat"),
    ("Extrapolation method", "Extrapolation method", "外插方法", "choice", "None - clip"),
    ("Process out-of-range input", "Process out-of-range input", "处理超出范围的输入 Clip to", "choice", "Range"),
    ("Action for out-of-range input", "Action for out-of-range input", "超出范围时的模块行为", "choice", "None"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("单位 Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("单位 Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("单位 Metric = English (Velocity in kts)")
    else:
        parts.append("单位 Metric = " + _one(_v))
    # Digital DATCOM structure：要填值或数据，取实例值或占位符
    _v = _get(values, "Digital DATCOM structure")
    if _v not in (None, ''):
        parts.append("Digital = " + _one(_v))
    # Force axes：选择量，按文档取值分支
    _v = _get(values, "Force axes")
    if _v is None:
        parts.append("气动力的坐标系 = Body")
    elif _same(_v, "Body"):
        parts.append("气动力的坐标系 = Body")
    elif _same(_v, "Wind"):
        parts.append("气动力的坐标系 = Wind")
    else:
        parts.append("气动力的坐标系 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("插值方法 = None - flat")
    elif _same(_v, "None - flat"):
        parts.append("插值方法 = None - flat")
    elif _same(_v, "Linear"):
        parts.append("插值方法 = Linear")
    else:
        parts.append("插值方法 = " + _one(_v))
    # Extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("外插方法 = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("外插方法 = None - clip")
    elif _same(_v, "Linear"):
        parts.append("外插方法 = Linear")
    else:
        parts.append("外插方法 = " + _one(_v))
    # Process out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Process out-of-range input")
    if _v is None:
        parts.append("处理超出范围的输入 Clip to = Range")
    elif _same(_v, "Range"):
        parts.append("处理超出范围的输入 Clip to = Range")
    elif _same(_v, "Linear Extrapolation"):
        parts.append("处理超出范围的输入 Clip to = Linear Extrapolation")
    else:
        parts.append("处理超出范围的输入 Clip to = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("超出范围时的模块行为 = None")
    elif _same(_v, "None"):
        parts.append("超出范围时的模块行为 = None")
    elif _same(_v, "Warning"):
        parts.append("超出范围时的模块行为 = Warning")
    elif _same(_v, "Error"):
        parts.append("超出范围时的模块行为 = Error")
    else:
        parts.append("超出范围时的模块行为 = " + _one(_v))

