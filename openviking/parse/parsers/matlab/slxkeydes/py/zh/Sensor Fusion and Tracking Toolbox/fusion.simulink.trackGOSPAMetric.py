# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Sensor Fusion and Tracking Toolbox/Track Metrics/Generalized_Optimal_Subpattern_Assignment_Metric.md
"""块描述：fusion.simulink.trackGOSPAMetric（Sensor Fusion and Tracking Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackGOSPAMetric"
TITLE = "Generalized Optimal Subpattern Assignment Metric"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Track Metrics/Generalized_Optimal_Subpattern_Assignment_Metric.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算广义最优子模式分配度量"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Generalized Optimal Subpattern Assignment Metric 模块通过计算航迹与已知真值之间的广义最优子模式分配 (GOSPA) 度量来评估跟踪算法的性能。该度量由切换误差、定位误差、漏检目标误差和虚假航迹误差分量组成。您还可以选择将每个单独的误差分量作为模块输出。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tracks", "input", "航迹列表 Simulink ® bus containing MATLAB ® structure"),
    ("Truths", "input", "真值列表 Simulink bus containing MATLAB structure"),
    ("Assignments", "input", "已知分配 K -by-2 matrix of nonnegative integers"),
    ("GOSPA Metric", "output", "包含切换误差分量的 GOSPA 度量 nonnegative real scalar"),
    ("GOSPA Metric Without Switching", "output", "不包含切换误差分量的 GOSPA 度量 nonnegative real scalar"),
    ("Switching Error", "output", "切换误差分量 nonnegative real scalar"),
    ("Localization Error", "output", "定位误差分量 nonnegative real scalar"),
    ("Missed Target Error", "output", "漏检目标误差分量 nonnegative real scalar"),
    ("False Track Error", "output", "虚假航迹误差分量 nonnegative real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Cutoff distance", "Cutoff distance", "航迹与真值之间截断距离的阈值", "value", "30"),
    ("Order", "Order", "GOSPA 指标的阶数", "value", "GOSPA metric 2"),
    ("Alpha", "Alpha", "GOSPA 指标的", "value", "GOSPA metric 2"),
    ("Distance type", "Distance type", "距离类型", "choice", "posnees"),
    ("Custom distance function", "Custom distance function", "自定义距离函数 function handle", "value", None),
    ("Motion model", "Motion model", "期望的平台运动模型", "choice", "constvel"),
    ("Switching penalty", "Switching penalty", "分配切换惩罚", "value", "0"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Assignments", "Assignments", "启用分配输入", "toggle", "off"),
    ("GOSPA metric without switching error", "GOSPA metric without switching error", "启用不含切换误差输出的 GOSPA 指标", "toggle", "off"),
    ("Switching error", "Switching error", "启用切换误差分量输出", "toggle", "off"),
    ("Localization error", "Localization error", "启用定位误差分量输出", "toggle", "off"),
    ("Missed target error", "Missed target error", "启用漏检目标误差分量输出", "toggle", "off"),
    ("False track error", "False track error", "启用虚假航迹误差分量输出", "toggle", "off"),
    ("Track bus", "Track bus", "航迹总线选择", "choice", "objectTrack"),
    ("Truth bus", "Truth bus", "真值总线选择", "choice", "Platform"),
    ("Track extractor function", "Track extractor function", "航迹提取函数 function handle", "value", None),
    ("Truth extractor function", "Truth extractor function", "真值提取函数 function handle", "value", None),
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
    # Cutoff distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff distance")
    if _v in (None, ''):
        parts.append("航迹与真值之间截断距离的阈值 = 30")
    else:
        parts.append("航迹与真值之间截断距离的阈值 = " + _one(_v))
    # Order：要填值或数据，取实例值或占位符
    _v = _get(values, "Order")
    if _v in (None, ''):
        parts.append("GOSPA 指标的阶数 = 2")
    else:
        parts.append("GOSPA 指标的阶数 = " + _one(_v))
    # Alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Alpha")
    if _v in (None, ''):
        parts.append("GOSPA 指标的 = Alpha 参数 2")
    else:
        parts.append("GOSPA 指标的 = " + _one(_v))
    # Distance type：选择量，按文档取值分支
    _v = _get(values, "Distance type")
    if _v is None:
        parts.append("距离类型 = posnees")
    elif _same(_v, "posnees"):
        parts.append("距离类型 = posnees")
    elif _same(_v, "velnees"):
        parts.append("距离类型 = velnees")
    elif _same(_v, "posabserr"):
        parts.append("距离类型 = posabserr")
    elif _same(_v, "velabserr"):
        parts.append("距离类型 = velabserr")
    elif _same(_v, "custom"):
        parts.append("距离类型 = custom")
    else:
        parts.append("距离类型 = " + _one(_v))
    # Custom distance function：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom distance function")
    if _v not in (None, ''):
        parts.append("自定义距离函数 function handle = " + _one(_v))
    # Motion model：选择量，按文档取值分支
    _v = _get(values, "Motion model")
    if _v is None:
        parts.append("期望的平台运动模型 = constvel")
    elif _same(_v, "constvel"):
        parts.append("期望的平台运动模型 = constvel")
    elif _same(_v, "constacc"):
        parts.append("期望的平台运动模型 = constacc")
    elif _same(_v, "constturn"):
        parts.append("期望的平台运动模型 = constturn")
    elif _same(_v, "singer"):
        parts.append("期望的平台运动模型 = singer")
    else:
        parts.append("期望的平台运动模型 = " + _one(_v))
    # Switching penalty：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching penalty")
    if _v in (None, ''):
        parts.append("分配切换惩罚 = 0")
    else:
        parts.append("分配切换惩罚 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code Generation"):
        parts.append("要运行的仿真类型 = Code Generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))
    # Assignments：开关量，if/else 分支
    _v = _get(values, "Assignments")
    if _v is None:
        parts.append("启用分配输入 = 关")
    elif _on(_v):
        parts.append("启用分配输入 = 开")
    else:
        parts.append("启用分配输入 = 关")
    # GOSPA metric without switching error：开关量，if/else 分支
    _v = _get(values, "GOSPA metric without switching error")
    if _v is None:
        parts.append("启用不含切换误差输出的 GOSPA 指标 = 关")
    elif _on(_v):
        parts.append("启用不含切换误差输出的 GOSPA 指标 = 开")
    else:
        parts.append("启用不含切换误差输出的 GOSPA 指标 = 关")
    # Switching error：开关量，if/else 分支
    _v = _get(values, "Switching error")
    if _v is None:
        parts.append("启用切换误差分量输出 = 关")
    elif _on(_v):
        parts.append("启用切换误差分量输出 = 开")
    else:
        parts.append("启用切换误差分量输出 = 关")
    # Localization error：开关量，if/else 分支
    _v = _get(values, "Localization error")
    if _v is None:
        parts.append("启用定位误差分量输出 = 关")
    elif _on(_v):
        parts.append("启用定位误差分量输出 = 开")
    else:
        parts.append("启用定位误差分量输出 = 关")
    # Missed target error：开关量，if/else 分支
    _v = _get(values, "Missed target error")
    if _v is None:
        parts.append("启用漏检目标误差分量输出 = 关")
    elif _on(_v):
        parts.append("启用漏检目标误差分量输出 = 开")
    else:
        parts.append("启用漏检目标误差分量输出 = 关")
    # False track error：开关量，if/else 分支
    _v = _get(values, "False track error")
    if _v is None:
        parts.append("启用虚假航迹误差分量输出 = 关")
    elif _on(_v):
        parts.append("启用虚假航迹误差分量输出 = 开")
    else:
        parts.append("启用虚假航迹误差分量输出 = 关")
    # Track bus：选择量，按文档取值分支
    _v = _get(values, "Track bus")
    if _v is None:
        parts.append("航迹总线选择 = objectTrack")
    elif _same(_v, "objectTrack"):
        parts.append("航迹总线选择 = objectTrack")
    elif _same(_v, "custom"):
        parts.append("航迹总线选择 = custom")
    else:
        parts.append("航迹总线选择 = " + _one(_v))
    # Truth bus：选择量，按文档取值分支
    _v = _get(values, "Truth bus")
    if _v is None:
        parts.append("真值总线选择 = Platform")
    elif _same(_v, "Platform"):
        parts.append("真值总线选择 = Platform")
    elif _same(_v, "Actor"):
        parts.append("真值总线选择 = Actor")
    elif _same(_v, "custom"):
        parts.append("真值总线选择 = custom")
    else:
        parts.append("真值总线选择 = " + _one(_v))
    # Track extractor function：要填值或数据，取实例值或占位符
    _v = _get(values, "Track extractor function")
    if _v not in (None, ''):
        parts.append("航迹提取函数 function handle = " + _one(_v))
    # Truth extractor function：要填值或数据，取实例值或占位符
    _v = _get(values, "Truth extractor function")
    if _v not in (None, ''):
        parts.append("真值提取函数 function handle = " + _one(_v))

