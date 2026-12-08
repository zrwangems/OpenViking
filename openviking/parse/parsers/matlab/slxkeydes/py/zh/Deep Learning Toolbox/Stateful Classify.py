# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Deep Learning Toolbox/Deep Neural Networks/Stateful_Classify.md
"""块描述：Stateful Classify（Deep Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Stateful Classify"
TITLE = "Stateful Classify"
TOOLBOX = "Deep Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Deep Learning Toolbox/Deep Neural Networks/Stateful_Classify.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用经过训练的深度学习循环神经网络对数据进行分类"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Stateful Classify 模块使用通过模块参数指定的已训练循环神经网络来预测输入端数据的类标签。此模块允许从 MAT 文件或使用 MATLAB® 函数将预训练网络加载到 Simulink® 模型中。此模块会在每次预测后更新网络状态。 要将循环神经网络的状态重置为其初始状态，请将 Stateful Classify 模块放置在 Resettable Subsystem (Simulink) 模块内，并使用 Reset 控制信号作为触发器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("input", "input", "序列或时间序列数据 数值数组"),
    ("ypred", "output", "预测的类标签 枚举"),
    ("scores", "output", "预测的类分数 矩阵"),
    ("labels", "output", "预测的分数的类标签 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Network", "网络", "经过训练的循环神经网络的源 从", "choice", "MAT file"),
    ("File path", "文件路径", "包含经过训练的循环神经网络的", "choice", "untitled.mat"),
    ("MATLAB function", "MATLAB 函数", "MATLAB 函数名称", "choice", "untitled"),
    ("Sample time", "采样时间", "输出采样周期和可选时间偏移量", "value", "-1"),
    ("Classification", "分类", "输出具有最高分数的预测标签", "toggle", "on"),
    ("Predictions", "预测", "输出所有分数和相关联的标签", "toggle", "off"),
    ("Input data formats", "输入数据格式", "dlnetwork 的输入数据格式", "value", None),
    ("Class names workspace variable", "类名称工作区变量", "包含网络输出类名称的工作区变量", "value", "classNames"),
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
    # 网络：选择量，按文档取值分支
    _v = _get(values, "Network")
    if _v is None:
        parts.append("经过训练的循环神经网络的源 从 = MAT 文件创建网络")
    elif _same(_v, "MAT file"):
        parts.append("经过训练的循环神经网络的源 从 = MAT 文件创建网络")
    elif _same(_v, "Network from MATLAB function"):
        parts.append("经过训练的循环神经网络的源 从 = 从 MATLAB 函数创建网络")
    else:
        parts.append("经过训练的循环神经网络的源 从 = " + _one(_v))
    # 文件路径：选择量，按文档取值分支
    _v = _get(values, "File path")
    if _v is None:
        parts.append("包含经过训练的循环神经网络的 = MAT 文件 untitled.mat")
    elif _same(_v, "untitled.mat"):
        parts.append("包含经过训练的循环神经网络的 = MAT 文件 untitled.mat")
    elif _same(_v, "MAT file name"):
        parts.append("包含经过训练的循环神经网络的 = MAT 文件名")
    else:
        parts.append("包含经过训练的循环神经网络的 = " + _one(_v))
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
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出采样周期和可选时间偏移量 = -1")
    else:
        parts.append("输出采样周期和可选时间偏移量 = " + _one(_v))
    # 分类：开关量，if/else 分支
    _v = _get(values, "Classification")
    if _v is None:
        parts.append("输出具有最高分数的预测标签 = 开")
    elif _on(_v):
        parts.append("输出具有最高分数的预测标签 = 开")
    else:
        parts.append("输出具有最高分数的预测标签 = 关")
    # 预测：开关量，if/else 分支
    _v = _get(values, "Predictions")
    if _v is None:
        parts.append("输出所有分数和相关联的标签 = 关")
    elif _on(_v):
        parts.append("输出所有分数和相关联的标签 = 开")
    else:
        parts.append("输出所有分数和相关联的标签 = 关")
    # 输入数据格式：要填值或数据，取实例值或占位符
    _v = _get(values, "Input data formats")
    if _v not in (None, ''):
        parts.append("dlnetwork 的输入数据格式 = " + _one(_v))
    # 类名称工作区变量：要填值或数据，取实例值或占位符
    _v = _get(values, "Class names workspace variable")
    if _v in (None, ''):
        parts.append("包含网络输出类名称的工作区变量 = classNames")
    else:
        parts.append("包含网络输出类名称的工作区变量 = " + _one(_v))

