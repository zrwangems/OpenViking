# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Real-Time/DDS/DDS_Send.md
"""块描述：DDS Send（Simulink Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DDS Send"
TITLE = "DDS Send"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Real-Time/DDS/DDS_Send.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "发送 DDS 消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "DDS Receive 和 DDS Send 模块允许 Simulink® Real-Time™ 应用程序通过共享的 Simulink 数据字典与数据分发服务 (DDS) 中间件应用程序通信。这些模块与 DDS Blockset 兼容，DDS Blockset 包含一个 DDS 字典，可让您在 Simulink 中管理、创建和编辑 DDS 定义。您可以将 DDS 规范作为 XML 文件导入，以创建 Simulink 骨架模型，作为开发 DDS 应用程序算法的起点。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("DDS Msg", "input", "DDS 消息 simulink message of Bus type"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data Dictionary", "Data Dictionary", "关联数据字典", "choice", "string"),
    ("Topic", "Topic", "选择主题名称 string", "value", None),
    ("Writer XML Path", "Writer XML Path", "数据写入器 XML 路径 string", "value", None),
    ("Writer QoS", "Writer QoS", "服务质量 string", "value", None),
    ("Sample time", "Sample time", "采样时间", "choice", "-1"),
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
    # Data Dictionary：选择量，按文档取值分支
    _v = _get(values, "Data Dictionary")
    if _v is None:
        parts.append("关联数据字典 = string")
    elif _same(_v, "string"):
        parts.append("关联数据字典 = string")
    elif _same(_v, "char"):
        parts.append("关联数据字典 = char")
    else:
        parts.append("关联数据字典 = " + _one(_v))
    # Topic：要填值或数据，取实例值或占位符
    _v = _get(values, "Topic")
    if _v not in (None, ''):
        parts.append("选择主题名称 string = " + _one(_v))
    # Writer XML Path：要填值或数据，取实例值或占位符
    _v = _get(values, "Writer XML Path")
    if _v not in (None, ''):
        parts.append("数据写入器 XML 路径 string = " + _one(_v))
    # Writer QoS：要填值或数据，取实例值或占位符
    _v = _get(values, "Writer QoS")
    if _v not in (None, ''):
        parts.append("服务质量 string = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("采样时间 = -1")
    elif _same(_v, "-1"):
        parts.append("采样时间 = -1")
    elif _same(_v, "numeric"):
        parts.append("采样时间 = numeric")
    else:
        parts.append("采样时间 = " + _one(_v))

