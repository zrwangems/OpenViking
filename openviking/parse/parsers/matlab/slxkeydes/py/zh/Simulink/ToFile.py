# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sinks/To_File.md
"""块描述：ToFile（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ToFile"
TITLE = "To File"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sinks/To_File.md",
    "HDL Coder/Sinks/To_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将数据写入到文件"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "To File 模块将输入信号数据写入 MAT 文件。此模块以增量方式写入到输出文件中，在仿真期间的内存开销极少。如果仿真开始时已经存在输出文件，模块将覆盖该文件。暂停仿真或仿真完成时，文件会自动关闭。如果仿真异常终止，To File 模块将保存它在异常终止时间点之前记录的数据。 To File 模块图标会显示输出文件的名称。 如果使用配置参数 > 数据导入/导出 > 记录间隔参数指定数据记录间隔，则 To File 模块仅记录时间间隔内的数据。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵 | 数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "文件名", "路径或文件名", "choice", "untitled.mat"),
    ("Variable name", "变量名称", "矩阵名称", "value", "ans"),
    ("Save format", "保存格式", "数据格式", "value", "Timeseries"),
    ("Decimation", "抽取", "确定数据写入时间的抽取因子", "value", "1"),
    ("Sample time", "采样时间", "采样周期和偏移量", "value", "-1"),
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
        parts.append("路径或文件名 = untitled.mat")
    elif _same(_v, "untitled.mat"):
        parts.append("路径或文件名 = untitled.mat")
    elif _same(_v, "MAT file path or name"):
        parts.append("路径或文件名 = MAT 文件路径或名称")
    else:
        parts.append("路径或文件名 = " + _one(_v))
    # 变量名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("矩阵名称 = ans")
    else:
        parts.append("矩阵名称 = " + _one(_v))
    # 保存格式：要填值或数据，取实例值或占位符
    _v = _get(values, "Save format")
    if _v in (None, ''):
        parts.append("数据格式 = 时间序列")
    else:
        parts.append("数据格式 = " + _one(_v))
    # 抽取：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation")
    if _v in (None, ''):
        parts.append("确定数据写入时间的抽取因子 = 1")
    else:
        parts.append("确定数据写入时间的抽取因子 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样周期和偏移量 = -1")
    else:
        parts.append("采样周期和偏移量 = " + _one(_v))

