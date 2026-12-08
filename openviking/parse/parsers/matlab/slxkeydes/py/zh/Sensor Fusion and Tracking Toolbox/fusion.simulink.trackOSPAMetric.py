# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Sensor Fusion and Tracking Toolbox/Track Metrics/Optimal_Subpattern_Assignment_Metric.md
"""块描述：fusion.simulink.trackOSPAMetric（Sensor Fusion and Tracking Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackOSPAMetric"
TITLE = "Optimal Subpattern Assignment Metric"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Track Metrics/Optimal_Subpattern_Assignment_Metric.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算最优子模式分配指标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Optimal Subpattern Assignment Metric 模块计算一组航迹与已知真值之间的最优子模式分配指标。您可以通过配置以下参数来启用不同类型的 OSPA 指标： 传统 OSPA — 将 Metric 参数指定为 OSPA，并在 Properties 选项卡上将 Labeling error 参数指定为 0。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tracks", "input", "航迹列表 Simulink ® bus containing MATLAB ® structure"),
    ("Truths", "input", "真值列表 Simulink bus containing MATLAB structure"),
    ("Assignments", "input", "已知分配 K -by-2 matrix of nonnegative integers"),
    ("OSPA Metric", "output", "OSPA 指标 nonnegative real scalar"),
    ("Localization Error", "output", "定位误差分量 nonnegative real scalar"),
    ("Cardinality Error", "output", "基数误差分量 nonnegative real scalar"),
    ("Labeling Error", "output", "标签误差分量 nonnegative real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Metric", "Metric", "指标选项", "choice", "OPSA"),
    ("Cutoff distance", "Cutoff distance", "航迹与真值之间截断距离的阈值", "value", "30"),
    ("Order", "Order", "OSPA 度量的阶数", "value", "OSPA metric 2"),
    ("Distance type", "Distance type", "距离类型", "choice", "posnees"),
    ("Custom distance function", "Custom distance function", "自定义距离函数 function handle", "value", None),
    ("Motion model", "Motion model", "期望的平台运动模型", "choice", "constvel"),
    ("Labeling error", "Labeling error", "错误分配的惩罚", "value", "0"),
    ("Window length", "Window length", "OSPA", "value", "(2) metric 100"),
    ("Window sum order (q)", "Window sum order (q)", "航迹和真值历史的加权和阶数", "value", "2"),
    ("Window weights", "Window weights", "窗口权重选项", "choice", "auto"),
    ("Window weight exponent (r)", "Window weight exponent (r)", "自动权重计算的指数", "value", "1"),
    ("Custom window weights", "Custom window weights", "时间窗口中的自定义权重 N -element of vector of nonnegative values", "value", None),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Assignments", "Assignments", "启用分配输入", "toggle", "off"),
    ("Localization error", "Localization error", "启用定位误差分量输出", "toggle", "off"),
    ("Cardinality error", "Cardinality error", "启用基数误差分量输出", "toggle", "off"),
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
    # Metric：选择量，按文档取值分支
    _v = _get(values, "Metric")
    if _v is None:
        parts.append("指标选项 = OPSA")
    elif _same(_v, "OPSA"):
        parts.append("指标选项 = OPSA")
    elif _same(_v, "OSPA(2)"):
        parts.append("指标选项 = OSPA(2)")
    else:
        parts.append("指标选项 = " + _one(_v))
    # Cutoff distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff distance")
    if _v in (None, ''):
        parts.append("航迹与真值之间截断距离的阈值 = 30")
    else:
        parts.append("航迹与真值之间截断距离的阈值 = " + _one(_v))
    # Order：要填值或数据，取实例值或占位符
    _v = _get(values, "Order")
    if _v in (None, ''):
        parts.append("OSPA 度量的阶数 = 2")
    else:
        parts.append("OSPA 度量的阶数 = " + _one(_v))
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
    # Labeling error：要填值或数据，取实例值或占位符
    _v = _get(values, "Labeling error")
    if _v in (None, ''):
        parts.append("错误分配的惩罚 = 0")
    else:
        parts.append("错误分配的惩罚 = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("OSPA = (2) 度量的滑动窗口长度 100")
    else:
        parts.append("OSPA = " + _one(_v))
    # Window sum order (q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window sum order (q)")
    if _v in (None, ''):
        parts.append("航迹和真值历史的加权和阶数 = 2")
    else:
        parts.append("航迹和真值历史的加权和阶数 = " + _one(_v))
    # Window weights：选择量，按文档取值分支
    _v = _get(values, "Window weights")
    if _v is None:
        parts.append("窗口权重选项 = auto")
    elif _same(_v, "auto"):
        parts.append("窗口权重选项 = auto")
    elif _same(_v, "custom"):
        parts.append("窗口权重选项 = custom")
    else:
        parts.append("窗口权重选项 = " + _one(_v))
    # Window weight exponent (r)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window weight exponent (r)")
    if _v in (None, ''):
        parts.append("自动权重计算的指数 = 1")
    else:
        parts.append("自动权重计算的指数 = " + _one(_v))
    # Custom window weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom window weights")
    if _v not in (None, ''):
        parts.append("时间窗口中的自定义权重 N -element of vector of nonnegative values = " + _one(_v))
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
    # Localization error：开关量，if/else 分支
    _v = _get(values, "Localization error")
    if _v is None:
        parts.append("启用定位误差分量输出 = 关")
    elif _on(_v):
        parts.append("启用定位误差分量输出 = 开")
    else:
        parts.append("启用定位误差分量输出 = 关")
    # Cardinality error：开关量，if/else 分支
    _v = _get(values, "Cardinality error")
    if _v is None:
        parts.append("启用基数误差分量输出 = 关")
    elif _on(_v):
        parts.append("启用基数误差分量输出 = 开")
    else:
        parts.append("启用基数误差分量输出 = 关")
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

