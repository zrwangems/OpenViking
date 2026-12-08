# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SoC Blockset/Hardware Logic Testbench/Video_Test_Source.md
"""块描述：Video Test Source（SoC Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Video Test Source"
TITLE = "Video Test Source"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "SoC Blockset/Hardware Logic Testbench/Video_Test_Source.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成连续视频流数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Video Test Source 模块向基于高级可扩展接口 AXI4 的视频流数据接口模块生成连续视频流数据。您可以将此模块用作测试源模块，用于仿真基于 AXI4 的视频流数据应用。 该模块接受控制总线，并输出视频流数据以及控制总线。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("wrCtrlIn", "input", "输入控制总线 bus"),
    ("wrData", "output", "输出视频流数据 vector"),
    ("wrCtrlOut", "output", "输出控制总线 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Frame size", "Frame size", "帧尺寸", "choice", "160x120p"),
    ("Video source", "Video source", "选择视频源类型", "choice", "Video file"),
    ("Input file name", "Input file name", "选择输入视频文件", "choice", "handshake_left.avi"),
    ("Color space", "Color space", "色彩空间", "choice", "YCbCr422"),
    ("Reorder output frame", "Reorder output frame", "输出帧重排序", "toggle", "off"),
    ("Frame sample time", "Frame sample time", "帧采样时间", "value", "1/60"),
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
    # Frame size：选择量，按文档取值分支
    _v = _get(values, "Frame size")
    if _v is None:
        parts.append("帧尺寸 = 160x120p")
    elif _same(_v, "160x120p"):
        parts.append("帧尺寸 = 160x120p")
    else:
        parts.append("帧尺寸 = " + _one(_v))
    # Video source：选择量，按文档取值分支
    _v = _get(values, "Video source")
    if _v is None:
        parts.append("选择视频源类型 = Video file")
    elif _same(_v, "Video file"):
        parts.append("选择视频源类型 = Video file")
    elif _same(_v, "Color bar"):
        parts.append("选择视频源类型 = Color bar")
    elif _same(_v, "Ramp"):
        parts.append("选择视频源类型 = Ramp")
    else:
        parts.append("选择视频源类型 = " + _one(_v))
    # Input file name：选择量，按文档取值分支
    _v = _get(values, "Input file name")
    if _v is None:
        parts.append("选择输入视频文件 = handshake_left.avi")
    elif _same(_v, "handshake_left.avi"):
        parts.append("选择输入视频文件 = handshake_left.avi")
    elif _same(_v, "any supported video file format"):
        parts.append("选择输入视频文件 = any supported video file format")
    else:
        parts.append("选择输入视频文件 = " + _one(_v))
    # Color space：选择量，按文档取值分支
    _v = _get(values, "Color space")
    if _v is None:
        parts.append("色彩空间 = YCbCr422")
    elif _same(_v, "YCbCr422"):
        parts.append("色彩空间 = YCbCr422")
    elif _same(_v, "RGB"):
        parts.append("色彩空间 = RGB")
    elif _same(_v, "YOnly"):
        parts.append("色彩空间 = YOnly")
    else:
        parts.append("色彩空间 = " + _one(_v))
    # Reorder output frame：开关量，if/else 分支
    _v = _get(values, "Reorder output frame")
    if _v is None:
        parts.append("输出帧重排序 = 关")
    elif _on(_v):
        parts.append("输出帧重排序 = 开")
    else:
        parts.append("输出帧重排序 = 关")
    # Frame sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Frame sample time")
    if _v in (None, ''):
        parts.append("帧采样时间 = 1/60")
    else:
        parts.append("帧采样时间 = " + _one(_v))

