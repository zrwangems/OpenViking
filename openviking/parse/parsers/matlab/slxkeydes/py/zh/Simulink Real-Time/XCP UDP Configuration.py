# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Real-Time/XCP/UDP/XCP_UDP_Configuration.md
"""块描述：XCP UDP Configuration（Simulink Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "XCP UDP Configuration"
TITLE = "XCP UDP Configuration"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Real-Time/XCP/UDP/XCP_UDP_Configuration.md",
    "Vehicle Network Toolbox/XCP Communication/UDP/XCP_UDP_Configuration.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "配置 XCP UDP 服务器连接"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "XCP UDP Configuration 模块使用 A2L 文件和 ASAP2 数据库中指定的参数来建立 XCP 服务器连接。 在采集或激励数据之前，请在 XCP UDP Configuration 中指定要使用的 A2L 文件。使用一个 XCP UDP Configuration 模块为数据采集或激励配置一个服务器连接。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Config name", "配置名称", "指定 XCP UDP 会话名称 'UDP_Config1'", "value", None),
    ("A2L File", "A2L 文件", "选择 A2L 文件 文件名", "value", None),
    ("Enable seed/key security", "启用种子/密钥安全性", "选择建立连接所需的密钥", "toggle", "off"),
    ("File (*.DLL)", "文件(*.DLL)", "选择用于种子和密钥安全性的文件 文件名", "value", None),
    ("User-defined connect mode", "用户定义的连接模式", "允许特殊连接模式", "toggle", "off"),
    ("Output connection status", "输出连接状态", "显示连接状态", "toggle", "off"),
    ("Disable CTR error detection", "禁用 CTR 错误检测", "禁用 CTR 错误检测方案", "toggle", "on"),
    ("Error detection scheme", "错误检测方案", "选择 CTR 错误检测方案 One counter for all CTOs and", "value", "DTOs"),
    ("Sample time", "采样时间", "模块的采样时间", "choice", "-1"),
    ("Local IP Address", "本地 IP 地址", "客户端 IP 地址 x.x.x.x", "value", None),
    ("Local Port", "本地端口", "客户端 IP 端口 1–65535", "value", None),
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
    # 配置名称：要填值或数据，取实例值或占位符
    _v = _get(values, "Config name")
    if _v not in (None, ''):
        parts.append("指定 XCP UDP 会话名称 'UDP_Config1' = " + _one(_v))
    # A2L 文件：要填值或数据，取实例值或占位符
    _v = _get(values, "A2L File")
    if _v not in (None, ''):
        parts.append("选择 A2L 文件 文件名 = " + _one(_v))
    # 启用种子/密钥安全性：开关量，if/else 分支
    _v = _get(values, "Enable seed/key security")
    if _v is None:
        parts.append("选择建立连接所需的密钥 = 关")
    elif _on(_v):
        parts.append("选择建立连接所需的密钥 = 开")
    else:
        parts.append("选择建立连接所需的密钥 = 关")
    # 文件(*.DLL)：要填值或数据，取实例值或占位符
    _v = _get(values, "File (*.DLL)")
    if _v not in (None, ''):
        parts.append("选择用于种子和密钥安全性的文件 文件名 = " + _one(_v))
    # 用户定义的连接模式：开关量，if/else 分支
    _v = _get(values, "User-defined connect mode")
    if _v is None:
        parts.append("允许特殊连接模式 = 关")
    elif _on(_v):
        parts.append("允许特殊连接模式 = 开")
    else:
        parts.append("允许特殊连接模式 = 关")
    # 输出连接状态：开关量，if/else 分支
    _v = _get(values, "Output connection status")
    if _v is None:
        parts.append("显示连接状态 = 关")
    elif _on(_v):
        parts.append("显示连接状态 = 开")
    else:
        parts.append("显示连接状态 = 关")
    # 禁用 CTR 错误检测：开关量，if/else 分支
    _v = _get(values, "Disable CTR error detection")
    if _v is None:
        parts.append("禁用 CTR 错误检测方案 = 开")
    elif _on(_v):
        parts.append("禁用 CTR 错误检测方案 = 开")
    else:
        parts.append("禁用 CTR 错误检测方案 = 关")
    # 错误检测方案：要填值或数据，取实例值或占位符
    _v = _get(values, "Error detection scheme")
    if _v in (None, ''):
        parts.append("选择 CTR 错误检测方案 One counter for all CTOs and = DTOs")
    else:
        parts.append("选择 CTR 错误检测方案 One counter for all CTOs and = " + _one(_v))
    # 采样时间：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("模块的采样时间 = -1")
    elif _same(_v, "-1"):
        parts.append("模块的采样时间 = -1")
    elif _same(_v, "numeric"):
        parts.append("模块的采样时间 = 数值")
    else:
        parts.append("模块的采样时间 = " + _one(_v))
    # 本地 IP 地址：要填值或数据，取实例值或占位符
    _v = _get(values, "Local IP Address")
    if _v not in (None, ''):
        parts.append("客户端 IP 地址 x.x.x.x = " + _one(_v))
    # 本地端口：要填值或数据，取实例值或占位符
    _v = _get(values, "Local Port")
    if _v not in (None, ''):
        parts.append("客户端 IP 端口 1–65535 = " + _one(_v))

