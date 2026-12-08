# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sources/From_File.md
"""块描述：FromFile（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FromFile"
TITLE = "From File"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sources/From_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将 MAT 文件中的数据加载到 Simulink 模型中"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "From File 模块将数据从 MAT 文件读入 Simulink® 模型，并在模块输出端以信号或非虚拟总线形式提供数据。您可以从 MATLAB® 路径中或路径外的 MAT 文件加载数据。模型可以包含多个从同一个 MAT 文件加载数据的 From File 模块。 您可以指定模块如何从文件中的数据构造输出，包括输出的采样时间、内插和外插行为，以及是否使用过零检测。 From File 模块图标显示向模块提供数据的 MAT 文件的名称。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "使用 MAT 文件数据创建的输出 标量 | 向量 | 矩阵 | 数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "文件名", "MAT 文件名或", "choice", "MAT file untitled.mat"),
    ("Output data type", "输出数据类型", "MAT 文件中数据的数据类型", "value", "Inherit: auto"),
    ("Sample time", "采样时间", "输出采样周期和可选时间偏移量", "value", "0"),
    ("Data extrapolation before first data point", "第一个数据点之前的数据外插", "在", "choice", "Linear extrapolation"),
    ("Data interpolation within time range", "时间范围内的数据插值", "插值方法", "choice", "Linear interpolation"),
    ("Data extrapolation after last data point", "末尾数据点后的数据外插", "确定", "choice", "Linear extrapolation"),
    ("Enable zero-crossing detection", "启用过零检测", "用于对此模块启用过零检测的选项", "toggle", "off"),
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
    # 文件名：选择量，按文档取值分支
    _v = _get(values, "File name")
    if _v is None:
        parts.append("MAT 文件名或 = MAT 文件的路径 untitled.mat")
    elif _same(_v, "MAT file untitled.mat"):
        parts.append("MAT 文件名或 = MAT 文件的路径 untitled.mat")
    elif _same(_v, "MAT file name"):
        parts.append("MAT 文件名或 = MAT 文件名")
    elif _same(_v, "path to MAT file"):
        parts.append("MAT 文件名或 = MAT 文件的路径")
    else:
        parts.append("MAT 文件名或 = " + _one(_v))
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("MAT 文件中数据的数据类型 = Inherit: auto")
    else:
        parts.append("MAT 文件中数据的数据类型 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出采样周期和可选时间偏移量 = 0")
    else:
        parts.append("输出采样周期和可选时间偏移量 = " + _one(_v))
    # 第一个数据点之前的数据外插：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation before first data point")
    if _v is None:
        parts.append("在 = MAT 文件中第一个数据点之前确定模块输出的方法 线性外插")
    elif _same(_v, "Linear extrapolation"):
        parts.append("在 = MAT 文件中第一个数据点之前确定模块输出的方法 线性外插")
    elif _same(_v, "Hold first value"):
        parts.append("在 = 保持第一个值")
    elif _same(_v, "Ground value"):
        parts.append("在 = 接地值")
    else:
        parts.append("在 = " + _one(_v))
    # 时间范围内的数据插值：选择量，按文档取值分支
    _v = _get(values, "Data interpolation within time range")
    if _v is None:
        parts.append("插值方法 = 线性插值")
    elif _same(_v, "Linear interpolation"):
        parts.append("插值方法 = 线性插值")
    elif _same(_v, "Zero order hold"):
        parts.append("插值方法 = 零阶保持")
    else:
        parts.append("插值方法 = " + _one(_v))
    # 末尾数据点后的数据外插：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation after last data point")
    if _v is None:
        parts.append("确定 = MAT 文件中最后一个数据点之后的模块输出的方法 线性外插")
    elif _same(_v, "Linear extrapolation"):
        parts.append("确定 = MAT 文件中最后一个数据点之后的模块输出的方法 线性外插")
    elif _same(_v, "Hold last value"):
        parts.append("确定 = 保留最后一个值")
    elif _same(_v, "Ground value"):
        parts.append("确定 = 接地值")
    else:
        parts.append("确定 = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("用于对此模块启用过零检测的选项 = 关")
    elif _on(_v):
        parts.append("用于对此模块启用过零检测的选项 = 开")
    else:
        parts.append("用于对此模块启用过零检测的选项 = 关")

