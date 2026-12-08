# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Control Reference/Six_Step_Commutation.md
"""块描述：Six-Step Commutation（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Six-Step Commutation"
TITLE = "Six Step Commutation"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Control Reference/Six_Step_Commutation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成用于无刷 DC (BLDC) 电机的六步换相的开关序列"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Six Step Commutation 模块使用 120 度导通模式来生成开关序列，以在三相 BLDC 电机上实现六步换相（或梯形换相）。您可以使用开关信号来操作开关和控制定子电流，从而控制电机转速和旋转方向。 该模块接受霍尔序列号或转子位置（来自霍尔传感器或正交编码器等位置传感器）和转矩方向作为输入。它使用霍尔序列或位置输入来确定转子所在的扇区。该模块会计算开关序列，使其激励对应的相位，以保持 90 度的转矩角（转子 d 轴和定子磁场之间的角度）（偏差为 30 度）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Hall", "input", "霍尔传感器序列 标量"),
    ("Position", "input", "转子位置 标量"),
    ("TorqueSign", "input", "旋转方向 标量"),
    ("Ctrl", "output", "电机控制开关序列 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input type", "输入类型", "模块输入类型", "choice", "Hall"),
    ("Position Unit", "位置单位", "位置输入的单位", "choice", "Per-unit"),
    ("Hall Sequence number", "霍尔序列号", "霍尔序列", "value", "[5,4,6,2,3,1]"),
    ("Enable custom commutation", "启用自定义换相", "启用 换相开关 参数", "toggle", "off"),
    ("Commutation switching", "换相开关", "换相开关序列", "value", "[0 0 1 0 0 1;0 1 1 0 0 0;0 1 0 0 1 0;0 0 0 1 1 0;1 0 0 1 0 0;1 0 0 0 0 1]"),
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
    # 输入类型：选择量，按文档取值分支
    _v = _get(values, "Input type")
    if _v is None:
        parts.append("模块输入类型 = 霍尔")
    elif _same(_v, "Hall"):
        parts.append("模块输入类型 = 霍尔")
    elif _same(_v, "Position"):
        parts.append("模块输入类型 = 位置")
    else:
        parts.append("模块输入类型 = " + _one(_v))
    # 位置单位：选择量，按文档取值分支
    _v = _get(values, "Position Unit")
    if _v is None:
        parts.append("位置输入的单位 = 标幺")
    elif _same(_v, "Per-unit"):
        parts.append("位置输入的单位 = 标幺")
    elif _same(_v, "Degrees"):
        parts.append("位置输入的单位 = 度")
    elif _same(_v, "Radians"):
        parts.append("位置输入的单位 = 弧度")
    else:
        parts.append("位置输入的单位 = " + _one(_v))
    # 霍尔序列号：要填值或数据，取实例值或占位符
    _v = _get(values, "Hall Sequence number")
    if _v in (None, ''):
        parts.append("霍尔序列 = [5,4,6,2,3,1]")
    else:
        parts.append("霍尔序列 = " + _one(_v))
    # 启用自定义换相：开关量，if/else 分支
    _v = _get(values, "Enable custom commutation")
    if _v is None:
        parts.append("启用 换相开关 参数 = 关")
    elif _on(_v):
        parts.append("启用 换相开关 参数 = 开")
    else:
        parts.append("启用 换相开关 参数 = 关")
    # 换相开关：要填值或数据，取实例值或占位符
    _v = _get(values, "Commutation switching")
    if _v in (None, ''):
        parts.append("换相开关序列 = [0 0 1 0 0 1;0 1 1 0 0 0;0 1 0 0 1 0;0 0 0 1 1 0;1 0 0 1 0 0;1 0 0 0 0 1]")
    else:
        parts.append("换相开关序列 = " + _one(_v))

