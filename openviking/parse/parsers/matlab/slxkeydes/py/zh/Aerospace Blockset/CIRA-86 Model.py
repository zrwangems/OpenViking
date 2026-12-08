# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Environment/Atmosphere/CIRA_86_Atmosphere_Model.md
"""块描述：CIRA-86 Model（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CIRA-86 Model"
TITLE = "CIRA-86 Atmosphere Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Atmosphere/CIRA_86_Atmosphere_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现 1986 CIRA 大气的数学表示"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CIRA-86 Atmosphere Model 模块实现 1986 年空间研究委员会 (COSPAR) 国际参考大气 (CIRA) 的数学表示。该模块为输入位势高度提供平均温度、压力和纬向风速的值。 CIRA-86 Atmosphere Model 模块的端口标签会根据从 Units 列表中选择的输入和输出单位而变化。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "纬度 array"),
    ("Port_2", "input", "位势高度或压力 array"),
    ("Port_1", "output", "平均温度 array"),
    ("Port_2", "output", "压力或位势高度 array"),
    ("Port_3", "output", "平均纬向风 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "单位 Metric", "choice", "(MKS)"),
    ("Coordinate type", "Coordinate type", "坐标类型表示", "choice", "Pressure"),
    ("Mean value type", "Mean value type", "平均值类型", "choice", "Monthly"),
    ("Month", "Month", "平均值的月份", "value", "January"),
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
    # Coordinate type：选择量，按文档取值分支
    _v = _get(values, "Coordinate type")
    if _v is None:
        parts.append("坐标类型表示 = Pressure")
    elif _same(_v, "Pressure"):
        parts.append("坐标类型表示 = Pressure")
    elif _same(_v, "GPHeight"):
        parts.append("坐标类型表示 = GPHeight")
    else:
        parts.append("坐标类型表示 = " + _one(_v))
    # Mean value type：选择量，按文档取值分支
    _v = _get(values, "Mean value type")
    if _v is None:
        parts.append("平均值类型 = Monthly")
    elif _same(_v, "Monthly"):
        parts.append("平均值类型 = Monthly")
    elif _same(_v, "Annual"):
        parts.append("平均值类型 = Annual")
    else:
        parts.append("平均值类型 = " + _one(_v))
    # Month：要填值或数据，取实例值或占位符
    _v = _get(values, "Month")
    if _v in (None, ''):
        parts.append("平均值的月份 = January")
    else:
        parts.append("平均值的月份 = " + _one(_v))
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

