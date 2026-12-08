# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Analysis & Enhancement/Deep_Learning_Object_Detector.md
"""块描述：Deep Learning Object Detector（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Deep Learning Object Detector"
TITLE = "Deep Learning Object Detector"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Deep_Learning_Object_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用经过训练的深度学习目标检测器检测目标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Deep Learning Object Detector 模块使用通过模块参数指定的经过训练的目标检测器来预测输入图像的边界框、类标签和分数。此模块允许从 MAT 文件或使用 MATLAB® 函数将预训练目标检测器加载到 Simulink® 模型中。此模块为使用 Simulink 中的检测器对象提供图形界面。要启用 Deep Learning Object Detector 模块的某些参数，您必须选择支持这些参数的目标检测器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "图像数据 数组"),
    ("Bboxes", "output", "检测到的目标的位置 矩阵"),
    ("Labels", "output", "边界框的标签 向量"),
    ("Scores", "output", "检测分数 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Detector", "检测器", "经过训练的检测器对象的源 来自", "choice", "MAT file"),
    ("File path", "文件路径", "包含检测器对象的", "choice", "untitled.mat"),
    ("MATLAB function", "MATLAB 函数", "MATLAB 函数名称", "choice", "untitled"),
    ("Region of interest", "感兴趣区域", "搜索感兴趣区域 [ x y width height ] 形式的向量", "value", None),
    ("Detection threshold", "检测阈值", "检测阈值 [0, 1] 范围内的标量", "value", None),
    ("Number of Strongest Regions", "最强区域的数量", "最强区域提议的最大数量", "value", "2000"),
    ("Maximum Region Size", "最大区域大小", "最大区域大小 [ height width ] 形式的向量", "value", None),
    ("Minimum Region Size", "最小区域大小", "最小区域大小 [ height width ] 形式的向量", "value", None),
    ("Maximum Number of Detections", "最大检测次数", "最大检测次数", "value", "500"),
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
    # 检测器：选择量，按文档取值分支
    _v = _get(values, "Detector")
    if _v is None:
        parts.append("经过训练的检测器对象的源 来自 = MAT 文件的检测器")
    elif _same(_v, "MAT file"):
        parts.append("经过训练的检测器对象的源 来自 = MAT 文件的检测器")
    elif _same(_v, "Detector from MATLAB function"):
        parts.append("经过训练的检测器对象的源 来自 = 来自 MATLAB 函数的检测器")
    else:
        parts.append("经过训练的检测器对象的源 来自 = " + _one(_v))
    # 文件路径：选择量，按文档取值分支
    _v = _get(values, "File path")
    if _v is None:
        parts.append("包含检测器对象的 = MAT 文件 untitled.mat")
    elif _same(_v, "untitled.mat"):
        parts.append("包含检测器对象的 = MAT 文件 untitled.mat")
    elif _same(_v, "MAT file name"):
        parts.append("包含检测器对象的 = MAT 文件名")
    else:
        parts.append("包含检测器对象的 = " + _one(_v))
    # MATLAB 函数：选择量，按文档取值分支
    _v = _get(values, "MATLAB function")
    if _v is None:
        parts.append("MATLAB 函数名称 = untitled")
    elif _same(_v, "untitled"):
        parts.append("MATLAB 函数名称 = untitled")
    elif _same(_v, "MATLAB function name"):
        parts.append("MATLAB 函数名称 = MATLAB 函数名称")
    else:
        parts.append("MATLAB 函数名称 = " + _one(_v))
    # 感兴趣区域：要填值或数据，取实例值或占位符
    _v = _get(values, "Region of interest")
    if _v not in (None, ''):
        parts.append("搜索感兴趣区域 [ x y width height ] 形式的向量 = " + _one(_v))
    # 检测阈值：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection threshold")
    if _v not in (None, ''):
        parts.append("检测阈值 [0, 1] 范围内的标量 = " + _one(_v))
    # 最强区域的数量：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Strongest Regions")
    if _v in (None, ''):
        parts.append("最强区域提议的最大数量 = 2000")
    else:
        parts.append("最强区域提议的最大数量 = " + _one(_v))
    # 最大区域大小：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Region Size")
    if _v not in (None, ''):
        parts.append("最大区域大小 [ height width ] 形式的向量 = " + _one(_v))
    # 最小区域大小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum Region Size")
    if _v not in (None, ''):
        parts.append("最小区域大小 [ height width ] 形式的向量 = " + _one(_v))
    # 最大检测次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Number of Detections")
    if _v in (None, ''):
        parts.append("最大检测次数 = 500")
    else:
        parts.append("最大检测次数 = " + _one(_v))

