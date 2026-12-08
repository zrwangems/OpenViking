# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Radar Toolbox/Wideband_Two_Ray_Channel.md
"""块描述：widebandTwoRayChannel（Radar Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "widebandTwoRayChannel"
TITLE = "Wideband Two-Ray Channel"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Radar Toolbox/Wideband_Two_Ray_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "宽带两射线信道环境"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Wideband Two-Ray Channel 模块通过直达路径和地面反射路径，将宽带信号从空间中的一个点传播到多个点，或从多个点传播回一个点。该模块通过以下方式传播宽带信号：(1) 将其分解为子带，(2) 独立传播各子带，(3) 重新组合传播后的子带。该模块对传播时间、传播损耗和多普勒频移进行建模。该模块假设传播速度远大于物体速度，在这种情况下 stop-and-hop 模型有效。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "宽带输入信号 M -by- N complex-valued matrix | M -by- 2N complex-valued matrix"),
    ("Pos1", "input", "信号源位置 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Pos2", "input", "信号目的地的位置 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Vel1", "input", "信号原点的速度 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Vel2", "input", "信号目的地的速度 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Out", "output", "传播信号 M -by- N complex-valued matrix | M -by- 2N complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Signal carrier frequency (Hz)", "Signal carrier frequency (Hz)", "信号载频", "value", "300e6"),
    ("Number of subbands", "Number of subbands", "处理子带数", "value", "64"),
    ("Specify atmospheric parameters", "Specify atmospheric parameters", "启用大气衰减模型", "toggle", "off"),
    ("Temperature (degrees Celsius)", "Temperature (degrees Celsius)", "环境温度", "value", "15"),
    ("Dry air pressure (Pa)", "Dry air pressure (Pa)", "大气干空气压力", "value", "101.325e3"),
    ("Water vapour density (g/m^3)", "Water vapour density (g/m^3)", "大气水蒸气密度", "value", "7.5"),
    ("Liquid water density (g/m^3)", "Liquid water density (g/m^3)", "液态水密度", "value", "0.0"),
    ("Rain rate (mm/hr)", "Rain rate (mm/hr)", "降雨率", "value", "0.0"),
    ("Inherit sample rate", "Inherit sample rate", "从上游模块继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "信号采样率", "value", "1e6"),
    ("Ground reflection coefficient", "Ground reflection coefficient", "地面反射系数", "value", "-1"),
    ("Combine two rays at output", "Combine two rays at output", "在输出中组合两条射线的选项", "toggle", "on"),
    ("Maximum one-way propagation distance (m)", "Maximum one-way propagation distance (m)", "最大单向传播距离", "value", "10.0e3"),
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
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # Signal carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("信号载频 = 300e6")
    else:
        parts.append("信号载频 = " + _one(_v))
    # Number of subbands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of subbands")
    if _v in (None, ''):
        parts.append("处理子带数 = 64")
    else:
        parts.append("处理子带数 = " + _one(_v))
    # Specify atmospheric parameters：开关量，if/else 分支
    _v = _get(values, "Specify atmospheric parameters")
    if _v is None:
        parts.append("启用大气衰减模型 = 关")
    elif _on(_v):
        parts.append("启用大气衰减模型 = 开")
    else:
        parts.append("启用大气衰减模型 = 关")
    # Temperature (degrees Celsius)：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature (degrees Celsius)")
    if _v in (None, ''):
        parts.append("环境温度 = 15")
    else:
        parts.append("环境温度 = " + _one(_v))
    # Dry air pressure (Pa)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dry air pressure (Pa)")
    if _v in (None, ''):
        parts.append("大气干空气压力 = 101.325e3")
    else:
        parts.append("大气干空气压力 = " + _one(_v))
    # Water vapour density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Water vapour density (g/m^3)")
    if _v in (None, ''):
        parts.append("大气水蒸气密度 = 7.5")
    else:
        parts.append("大气水蒸气密度 = " + _one(_v))
    # Liquid water density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Liquid water density (g/m^3)")
    if _v in (None, ''):
        parts.append("液态水密度 = 0.0")
    else:
        parts.append("液态水密度 = " + _one(_v))
    # Rain rate (mm/hr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rain rate (mm/hr)")
    if _v in (None, ''):
        parts.append("降雨率 = 0.0")
    else:
        parts.append("降雨率 = " + _one(_v))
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
    # Ground reflection coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground reflection coefficient")
    if _v in (None, ''):
        parts.append("地面反射系数 = -1")
    else:
        parts.append("地面反射系数 = " + _one(_v))
    # Combine two rays at output：开关量，if/else 分支
    _v = _get(values, "Combine two rays at output")
    if _v is None:
        parts.append("在输出中组合两条射线的选项 = 开")
    elif _on(_v):
        parts.append("在输出中组合两条射线的选项 = 开")
    else:
        parts.append("在输出中组合两条射线的选项 = 关")
    # Maximum one-way propagation distance (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum one-way propagation distance (m)")
    if _v in (None, ''):
        parts.append("最大单向传播距离 = 10.0e3")
    else:
        parts.append("最大单向传播距离 = " + _one(_v))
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

