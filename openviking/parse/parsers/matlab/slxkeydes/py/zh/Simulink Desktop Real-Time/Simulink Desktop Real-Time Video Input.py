# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Desktop Real-Time/Video_Input.md
"""块描述：Simulink Desktop Real-Time Video Input（Simulink Desktop Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulink Desktop Real-Time Video Input"
TITLE = "Video Input"
TOOLBOX = "Simulink Desktop Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Desktop Real-Time/Video_Input.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从系统视频设备获取视频数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Video Input 模块允许您从系统视频设备获取视频数据。 相机设备支持包括从标准 USB 视频类设备（网络摄像头）进行视频输入。该模块还可以输出视频帧状态为就绪或损坏，并包含帧呈现时间戳。您可以选择输出格式和感兴趣区域 (ROI)。 该模块从数据采集板的配置中获取相机分辨率，例如，使用模块选项 Install new board > Standard Devices > Camera 安装的系统相机。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("ROI Input Data", "input", "感兴趣区域原点坐标 ROI input data"),
    ("Data", "output", "视频数据输出 RGB data | Luminance data"),
    ("Frame Ready", "output", "指示视频帧已就绪 boolean"),
    ("Frame Error", "output", "指示数据采集帧错误 boolean"),
    ("Timestamp", "output", "提供视频帧时间戳 double"),
    ("Missed Ticks", "output", "错过的节拍计数（可选） double"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time", "Sample time", "模块的采样时间", "choice", "0.1"),
    ("Maximum missed ticks", "Maximum missed ticks", "模型可以落后内核的定时器节拍数", "value", "10"),
    ("Show “Missed Ticks” port", "Show “Missed Ticks” port", "将错过的节拍数发送到 Missed Ticks 端口", "choice", "'off'"),
    ("Yield CPU when waiting", "Yield CPU when waiting", "内核等待硬件时让出 CPU", "choice", "'off'"),
    ("ROI origin source", "ROI origin source", "选择感兴趣区域原点源", "choice", "Internal"),
    ("ROI origin", "ROI origin", "选择感兴趣区域原点", "value", "[X Y] values [1 1]"),
    ("ROI Dimensions", "ROI Dimensions", "选择感兴趣区域维度", "value", "[W H] values full frame width and height dimensions"),
    ("Frame format", "Frame format", "选择视频数据格式", "choice", "RGB"),
    ("Show \"Frame Ready\" port", "Show \"Frame Ready\" port", "启用", "choice", "\"Frame Ready\" output port off"),
    ("Show \"Frame Error\" port", "Show \"Frame Error\" port", "启用", "choice", "\"Frame Error\" output port off"),
    ("Show frame timestamp port", "Show frame timestamp port", "启用时间戳输出端口", "toggle", "off"),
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
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("模块的采样时间 = 0.1")
    elif _same(_v, "0.1"):
        parts.append("模块的采样时间 = 0.1")
    elif _same(_v, "double"):
        parts.append("模块的采样时间 = double")
    else:
        parts.append("模块的采样时间 = " + _one(_v))
    # Maximum missed ticks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum missed ticks")
    if _v in (None, ''):
        parts.append("模型可以落后内核的定时器节拍数 = 10")
    else:
        parts.append("模型可以落后内核的定时器节拍数 = " + _one(_v))
    # Show “Missed Ticks” port：选择量，按文档取值分支
    _v = _get(values, "Show “Missed Ticks” port")
    if _v is None:
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'on'")
    else:
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = " + _one(_v))
    # Yield CPU when waiting：选择量，按文档取值分支
    _v = _get(values, "Yield CPU when waiting")
    if _v is None:
        parts.append("内核等待硬件时让出 CPU = 'off'")
    elif _same(_v, "'off'"):
        parts.append("内核等待硬件时让出 CPU = 'off'")
    elif _same(_v, "'on'"):
        parts.append("内核等待硬件时让出 CPU = 'on'")
    else:
        parts.append("内核等待硬件时让出 CPU = " + _one(_v))
    # ROI origin source：选择量，按文档取值分支
    _v = _get(values, "ROI origin source")
    if _v is None:
        parts.append("选择感兴趣区域原点源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("选择感兴趣区域原点源 = Internal")
    elif _same(_v, "External"):
        parts.append("选择感兴趣区域原点源 = External")
    else:
        parts.append("选择感兴趣区域原点源 = " + _one(_v))
    # ROI origin：要填值或数据，取实例值或占位符
    _v = _get(values, "ROI origin")
    if _v in (None, ''):
        parts.append("选择感兴趣区域原点 = [X Y] 值 [1 1]")
    else:
        parts.append("选择感兴趣区域原点 = " + _one(_v))
    # ROI Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "ROI Dimensions")
    if _v in (None, ''):
        parts.append("选择感兴趣区域维度 = [W H] 值 full frame width and height dimensions")
    else:
        parts.append("选择感兴趣区域维度 = " + _one(_v))
    # Frame format：选择量，按文档取值分支
    _v = _get(values, "Frame format")
    if _v is None:
        parts.append("选择视频数据格式 = RGB")
    elif _same(_v, "RGB"):
        parts.append("选择视频数据格式 = RGB")
    elif _same(_v, "Luminance"):
        parts.append("选择视频数据格式 = Luminance")
    else:
        parts.append("选择视频数据格式 = " + _one(_v))
    # Show "Frame Ready" port：选择量，按文档取值分支
    _v = _get(values, "Show \"Frame Ready\" port")
    if _v is None:
        parts.append("启用 = \"Frame Ready\" 输出端口 off")
    elif _same(_v, "\"Frame Ready\" output port off"):
        parts.append("启用 = \"Frame Ready\" 输出端口 off")
    elif _same(_v, "on"):
        parts.append("启用 = on")
    else:
        parts.append("启用 = " + _one(_v))
    # Show "Frame Error" port：选择量，按文档取值分支
    _v = _get(values, "Show \"Frame Error\" port")
    if _v is None:
        parts.append("启用 = \"Frame Error\" 输出端口 off")
    elif _same(_v, "\"Frame Error\" output port off"):
        parts.append("启用 = \"Frame Error\" 输出端口 off")
    elif _same(_v, "on"):
        parts.append("启用 = on")
    else:
        parts.append("启用 = " + _one(_v))
    # Show frame timestamp port：开关量，if/else 分支
    _v = _get(values, "Show frame timestamp port")
    if _v is None:
        parts.append("启用时间戳输出端口 = 关")
    elif _on(_v):
        parts.append("启用时间戳输出端口 = 开")
    else:
        parts.append("启用时间戳输出端口 = 关")

