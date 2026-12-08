# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Environment and Target/Wideband_Backscatter_Radar_Target.md
"""块描述：phased.WidebandBackscatterRadarTarget（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.WidebandBackscatterRadarTarget"
TITLE = "Wideband Backscatter Radar Target"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Environment and Target/Wideband_Backscatter_Radar_Target.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从雷达目标后向散射宽带信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Wideband Backscatter Radar Target 模块对来自雷达目标的非极化宽带电磁信号的单站反射进行建模。目标雷达截面积 (RCS) 模型包括四种 Swerling 目标起伏模型和一种非起伏模型。通过指定多个雷达截面积 RCS 矩阵，可以同时对多个目标进行建模。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "宽带入射非极化信号 N -by- 1 complex-valued vector | N -by- M complex-valued matrix"),
    ("Ang", "input", "入射信号方向 2-by-1 real-valued column vector | 2-by- M real-valued column matrix"),
    ("Update", "input", "用于更新 RCS 的开关 false | true"),
    ("Port_1", "output", "窄带反射信号 1-by- M complex-valued vector | N -by- M complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Backscatter pattern frequency vector (Hz)", "Backscatter pattern frequency vector (Hz)", "宽带后向散射方向图频率", "value", "[0,1e20]"),
    ("Azimuth angles (deg)", "Azimuth angles (deg)", "方位角", "value", "[-180:180]"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "俯仰角", "value", "[-90:90]"),
    ("RCS pattern (m^2)", "RCS pattern (m^2)", "雷达截面积方向图", "value", "ones(181,361)"),
    ("Fluctuation model", "Fluctuation model", "目标起伏模型", "choice", "Nonfluctuating"),
    ("Propagation speed (m/s)", "Propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Operating frequency (Hz)", "Operating frequency (Hz)", "信号载频", "value", "300.0e6"),
    ("Inherit sample rate", "Inherit sample rate", "从上游模块继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "信号采样率", "value", "1e6"),
    ("Number of subbands", "Number of subbands", "处理子带数", "value", "64"),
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
    # Backscatter pattern frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Backscatter pattern frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("宽带后向散射方向图频率 = [0,1e20]")
    else:
        parts.append("宽带后向散射方向图频率 = " + _one(_v))
    # Azimuth angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles (deg)")
    if _v in (None, ''):
        parts.append("方位角 = [-180:180]")
    else:
        parts.append("方位角 = " + _one(_v))
    # Elevation angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles (deg)")
    if _v in (None, ''):
        parts.append("俯仰角 = [-90:90]")
    else:
        parts.append("俯仰角 = " + _one(_v))
    # RCS pattern (m^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "RCS pattern (m^2)")
    if _v in (None, ''):
        parts.append("雷达截面积方向图 = ones(181,361)")
    else:
        parts.append("雷达截面积方向图 = " + _one(_v))
    # Fluctuation model：选择量，按文档取值分支
    _v = _get(values, "Fluctuation model")
    if _v is None:
        parts.append("目标起伏模型 = Nonfluctuating")
    elif _same(_v, "Nonfluctuating"):
        parts.append("目标起伏模型 = Nonfluctuating")
    elif _same(_v, "Swerling1"):
        parts.append("目标起伏模型 = Swerling1")
    elif _same(_v, "Swerling2"):
        parts.append("目标起伏模型 = Swerling2")
    elif _same(_v, "Swerling3"):
        parts.append("目标起伏模型 = Swerling3")
    elif _same(_v, "Swerling4"):
        parts.append("目标起伏模型 = Swerling4")
    else:
        parts.append("目标起伏模型 = " + _one(_v))
    # Propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # Operating frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency (Hz)")
    if _v in (None, ''):
        parts.append("信号载频 = 300.0e6")
    else:
        parts.append("信号载频 = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("从上游模块继承采样率 = 开")
    elif _on(_v):
        parts.append("从上游模块继承采样率 = 开")
    else:
        parts.append("从上游模块继承采样率 = 关")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("信号采样率 = 1e6")
    else:
        parts.append("信号采样率 = " + _one(_v))
    # Number of subbands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of subbands")
    if _v in (None, ''):
        parts.append("处理子带数 = 64")
    else:
        parts.append("处理子带数 = " + _one(_v))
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

