# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Real-Time/EtherCAT/EtherCAT_Init.md
"""块描述：ethercatinit（Simulink Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ethercatinit"
TITLE = "EtherCAT Init"
TOOLBOX = "Simulink Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Real-Time/EtherCAT/EtherCAT_Init.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 EtherCAT 网络信息 (ENI) 文件中的数据初始化 EtherCAT 主设备节点"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "EtherCAT Init 模块初始化 EtherCAT® 主设备堆栈。该模块指定了网络中的以太网接口卡。 在使用此模块之前，请创建并保存一个 EtherCAT 网络信息 (ENI) 文件。您可从 Beckhoff® TwinCAT® 或 acontis EC-Engineer 中导出 ENI 文件。请参阅使用 TwinCAT 3 配置 EtherCAT 网络。 要查找 ENI 文件，请点击 Browse。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Status", "output", "关于 EtherCAT 网络的状态信息 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Config file (ENI)", "Config file (ENI)", "来自 EtherCAT 配置器的 ENI 文件 字符向量", "value", None),
    ("Network Device Index", "Network Device Index", "EtherCAT 网络标识符 0-15", "value", None),
    ("Ethernet Port Number", "Ethernet Port Number", "目标计算机的端口号 int", "value", None),
    ("Initialization End State", "Initialization End State", "创建主分支后的最终状态", "choice", "Op"),
    ("DC Tuning", "DC Tuning", "分布式时钟初始化参数", "choice", "Large model"),
    ("Enable EtherCAT Log for Debugging", "Enable EtherCAT Log for Debugging", "调试和日志记录模块参数的访问权限", "choice", "Off"),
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
    # Config file (ENI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Config file (ENI)")
    if _v not in (None, ''):
        parts.append("来自 EtherCAT 配置器的 ENI 文件 字符向量 = " + _one(_v))
    # Network Device Index：要填值或数据，取实例值或占位符
    _v = _get(values, "Network Device Index")
    if _v not in (None, ''):
        parts.append("EtherCAT 网络标识符 0-15 = " + _one(_v))
    # Ethernet Port Number：要填值或数据，取实例值或占位符
    _v = _get(values, "Ethernet Port Number")
    if _v not in (None, ''):
        parts.append("目标计算机的端口号 int = " + _one(_v))
    # Initialization End State：选择量，按文档取值分支
    _v = _get(values, "Initialization End State")
    if _v is None:
        parts.append("创建主分支后的最终状态 = Op")
    elif _same(_v, "Op"):
        parts.append("创建主分支后的最终状态 = Op")
    elif _same(_v, "PreOp"):
        parts.append("创建主分支后的最终状态 = PreOp")
    elif _same(_v, "SafeOp"):
        parts.append("创建主分支后的最终状态 = SafeOp")
    else:
        parts.append("创建主分支后的最终状态 = " + _one(_v))
    # DC Tuning：选择量，按文档取值分支
    _v = _get(values, "DC Tuning")
    if _v is None:
        parts.append("分布式时钟初始化参数 = Large model")
    elif _same(_v, "Large model"):
        parts.append("分布式时钟初始化参数 = Large model")
    elif _same(_v, "Medium model"):
        parts.append("分布式时钟初始化参数 = Medium model")
    elif _same(_v, "Small model"):
        parts.append("分布式时钟初始化参数 = Small model")
    else:
        parts.append("分布式时钟初始化参数 = " + _one(_v))
    # Enable EtherCAT Log for Debugging：选择量，按文档取值分支
    _v = _get(values, "Enable EtherCAT Log for Debugging")
    if _v is None:
        parts.append("调试和日志记录模块参数的访问权限 = Off")
    elif _same(_v, "Off"):
        parts.append("调试和日志记录模块参数的访问权限 = Off")
    elif _same(_v, "Warning"):
        parts.append("调试和日志记录模块参数的访问权限 = Warning")
    elif _same(_v, "Info"):
        parts.append("调试和日志记录模块参数的访问权限 = Info")
    elif _same(_v, "Verbose"):
        parts.append("调试和日志记录模块参数的访问权限 = Verbose")
    elif _same(_v, "All"):
        parts.append("调试和日志记录模块参数的访问权限 = All")
    else:
        parts.append("调试和日志记录模块参数的访问权限 = " + _one(_v))

