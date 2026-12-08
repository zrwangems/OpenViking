# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Environment/Atmosphere/NRLMSISE_00_Atmosphere_Model.md
"""块描述：NRLMSISE-00 Model（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NRLMSISE-00 Model"
TITLE = "NRLMSISE-00 Atmosphere Model"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Atmosphere/NRLMSISE_00_Atmosphere_Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现 2001 年美国海军研究实验室质谱仪和非相干散射雷达外逸层的数学表示"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "NRLMSISE-00 Atmosphere Model 模块实现 MSIS® 类模型中 2001 年美国海军研究实验室质谱仪和非相干散射雷达外逸层（NRLMSISE-00）的数学表示。该模块计算从地表到低外逸层（0 至 1,000,000 米）的中性大气经验模型。为该计算配置模块时，还可以考虑异常氧，其会影响 500,000 米以上的卫星阻力。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "大地纬度、经度和高度 three-element matrix"),
    ("Port_2", "input", "年 array"),
    ("Port_3", "input", "天 array"),
    ("Port_4", "input", "秒 array"),
    ("Port_5", "input", "当地视太阳时 array"),
    ("Port_6", "input", "81 天平均 F10.7 通量 150 | array"),
    ("Port_7", "input", "日平均 F10.7 通量 150 | array"),
    ("Port_8", "input", "磁指数信息 N -by-7 array"),
    ("Port_9", "input", "标志 array of 23"),
    ("Port_1", "output", "温度 N -by-2 array"),
    ("Port_2", "output", "密度 N -by-9 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输入和输出单位 Metric", "choice", "(MKS)"),
    ("Input local apparent solar time", "Input local apparent solar time", "视太阳时", "toggle", "off"),
    ("Input flux and magnetic index information", "Input flux and magnetic index information", "前一天的每日 F10.7 通量和磁指数信息", "toggle", "off"),
    ("Source for flags", "Source for flags", "变化标志源", "choice", "Internal"),
    ("Flags", "Flags", "变化标志 ones(1,23)", "value", None),
    ("Include anomalous oxygen number density in total mass density", "Include anomalous oxygen number density in total mass density", "异常氧", "toggle", "off"),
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
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "English"):
        parts.append("输入和输出单位 Metric = English")
    else:
        parts.append("输入和输出单位 Metric = " + _one(_v))
    # Input local apparent solar time：开关量，if/else 分支
    _v = _get(values, "Input local apparent solar time")
    if _v is None:
        parts.append("视太阳时 = 关")
    elif _on(_v):
        parts.append("视太阳时 = 开")
    else:
        parts.append("视太阳时 = 关")
    # Input flux and magnetic index information：开关量，if/else 分支
    _v = _get(values, "Input flux and magnetic index information")
    if _v is None:
        parts.append("前一天的每日 F10.7 通量和磁指数信息 = 关")
    elif _on(_v):
        parts.append("前一天的每日 F10.7 通量和磁指数信息 = 开")
    else:
        parts.append("前一天的每日 F10.7 通量和磁指数信息 = 关")
    # Source for flags：选择量，按文档取值分支
    _v = _get(values, "Source for flags")
    if _v is None:
        parts.append("变化标志源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("变化标志源 = Internal")
    elif _same(_v, "External"):
        parts.append("变化标志源 = External")
    else:
        parts.append("变化标志源 = " + _one(_v))
    # Flags：要填值或数据，取实例值或占位符
    _v = _get(values, "Flags")
    if _v not in (None, ''):
        parts.append("变化标志 ones(1,23) = " + _one(_v))
    # Include anomalous oxygen number density in total mass density：开关量，if/else 分支
    _v = _get(values, "Include anomalous oxygen number density in total mass density")
    if _v is None:
        parts.append("异常氧 = 关")
    elif _on(_v):
        parts.append("异常氧 = 开")
    else:
        parts.append("异常氧 = 关")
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

