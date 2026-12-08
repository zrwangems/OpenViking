# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Signal Operations/Upsampler.md
"""块描述：Upsampler（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Upsampler"
TITLE = "Upsampler"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Signal Operations/Upsampler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过在输入采样之间添加零进行上采样"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Upsampler 模块通过在输入采样之间添加 L–1 个零来对输入信号进行上采样，其中 L 为上采样因子。该模块支持以下输入和输出数据组合。 标量输入和标量输出、标量输入和向量输出、向量输入和向量输出。 该模块提供适合 HDL 代码生成和硬件部署的架构。 注意 您还可以使用 DSP HDL IP Designer 应用为此硬件优化算法生成 HDL 代码，而无需创建 Simulink® 模型。该应用提供与 Simulink 模块相同的接口和配置选项。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar | column vector"),
    ("valid", "input", "输入数据有效指示 0 | 1"),
    ("reset", "input", "清除内部状态的选项 0 | 1"),
    ("data", "output", "上采样数据 scalar | column vector"),
    ("valid", "output", "输出数据有效指示 0 | 1"),
    ("ready", "output", "模块就绪指示 0 | 1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Upsample factor (L)", "Upsample factor (L)", "上采样因子", "value", "3"),
    ("Sample offset (0 to L-1)", "Sample offset (0 to L-1)", "采样偏移", "value", "0"),
    ("Minimum number of cycles between valid input samples", "Minimum number of cycles between valid input samples", "有效输入样本之间的最小周期数", "value", "1"),
    ("Enable reset input port", "Enable reset input port", "启用复位输入端口的选项", "toggle", "off"),
    ("Enable ready output port", "Enable ready output port", "用于启用 ready 输出端口的选项", "toggle", "off"),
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
    # Upsample factor (L)：要填值或数据，取实例值或占位符
    _v = _get(values, "Upsample factor (L)")
    if _v in (None, ''):
        parts.append("上采样因子 = 3")
    else:
        parts.append("上采样因子 = " + _one(_v))
    # Sample offset (0 to L-1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample offset (0 to L-1)")
    if _v in (None, ''):
        parts.append("采样偏移 = 0")
    else:
        parts.append("采样偏移 = " + _one(_v))
    # Minimum number of cycles between valid input samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum number of cycles between valid input samples")
    if _v in (None, ''):
        parts.append("有效输入样本之间的最小周期数 = 1")
    else:
        parts.append("有效输入样本之间的最小周期数 = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("启用复位输入端口的选项 = 关")
    elif _on(_v):
        parts.append("启用复位输入端口的选项 = 开")
    else:
        parts.append("启用复位输入端口的选项 = 关")
    # Enable ready output port：开关量，if/else 分支
    _v = _get(values, "Enable ready output port")
    if _v is None:
        parts.append("用于启用 ready 输出端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 ready 输出端口的选项 = 开")
    else:
        parts.append("用于启用 ready 输出端口的选项 = 关")

