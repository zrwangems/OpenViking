# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Extras/FMU Import/FMU.md
"""块描述：FMU（Simulink Extras，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FMU"
TITLE = "FMU"
TOOLBOX = "Simulink Extras"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Extras/FMU Import/FMU.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在模型中包含功能模型单元(FMU)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "FMU 模块将现有的功能模型单元 (FMU) 导入到 Simulink® 中。该模块会根据您要导入的现有 FMU 自动选择 FMU 模式： 联合仿真 - 集成实现功能模型接口 (FMI) 联合仿真接口的 FMU。这些 FMU 可能包含用于工具耦合的本地求解器、模型交换 - 集成实现 FMI 模型交换接口的 FMU。这些 FMU 不包含局部求解器，相反，它们从 Simulink 继承了求解器。 该模块支持 FMI 版本 1.0、2.0 和 3.0。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "占位符端口 无 | | 字符串大小限制为 255"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("FMU name", "FMU 名称", "FMU 名称 字符向量", "value", None),
    ("Enable FMU tolerance", "启用 FMU 容差", "启用 FMU 容差", "toggle", "off"),
    ("Relative tolerance", "相对容差", "FMU 相对容差", "value", "1E-3"),
    ("Simulate FMU using", "FMU 仿真方式", "选择二进制进行仿真", "choice", "x86_64-windows"),
    ("Enable event mode", "启用事件模式", "事件模式下的 FMU", "toggle", "on"),
    ("Communication Step Size", "通信步长", "联合仿真时间点之间的步长", "value", "-1"),
    ("Enable FMU debug logging", "启用 FMU 调试记录", "启用 FMU 记录显示以进行调试", "toggle", "off"),
    ("Filter logs by return status", "按返回状态筛选日志", "筛选调试日志", "choice", "OK"),
    ("Redirect debug logs to", "将调试日志重定向到", "直接流式传输调试日志", "choice", "File"),
    ("Call FMU functions using", "FMU 函数调用方式", "为生成的代码指定 FMI API 的来源", "choice", "auto"),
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
    # FMU 名称：要填值或数据，取实例值或占位符
    _v = _get(values, "FMU name")
    if _v not in (None, ''):
        parts.append("FMU 名称 字符向量 = " + _one(_v))
    # 启用 FMU 容差：开关量，if/else 分支
    _v = _get(values, "Enable FMU tolerance")
    if _v is None:
        parts.append("启用 FMU 容差 = 关")
    elif _on(_v):
        parts.append("启用 FMU 容差 = 开")
    else:
        parts.append("启用 FMU 容差 = 关")
    # 相对容差：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative tolerance")
    if _v in (None, ''):
        parts.append("FMU 相对容差 = 1E-3")
    else:
        parts.append("FMU 相对容差 = " + _one(_v))
    # FMU 仿真方式：选择量，按文档取值分支
    _v = _get(values, "Simulate FMU using")
    if _v is None:
        parts.append("选择二进制进行仿真 = x86_64-windows")
    elif _same(_v, "x86_64-windows"):
        parts.append("选择二进制进行仿真 = x86_64-windows")
    elif _same(_v, "x86-windows"):
        parts.append("选择二进制进行仿真 = x86-windows")
    elif _same(_v, "x86_64-linux"):
        parts.append("选择二进制进行仿真 = x86_64-linux")
    else:
        parts.append("选择二进制进行仿真 = " + _one(_v))
    # 启用事件模式：开关量，if/else 分支
    _v = _get(values, "Enable event mode")
    if _v is None:
        parts.append("事件模式下的 FMU = 开")
    elif _on(_v):
        parts.append("事件模式下的 FMU = 开")
    else:
        parts.append("事件模式下的 FMU = 关")
    # 通信步长：要填值或数据，取实例值或占位符
    _v = _get(values, "Communication Step Size")
    if _v in (None, ''):
        parts.append("联合仿真时间点之间的步长 = -1")
    else:
        parts.append("联合仿真时间点之间的步长 = " + _one(_v))
    # 启用 FMU 调试记录：开关量，if/else 分支
    _v = _get(values, "Enable FMU debug logging")
    if _v is None:
        parts.append("启用 FMU 记录显示以进行调试 = 关")
    elif _on(_v):
        parts.append("启用 FMU 记录显示以进行调试 = 开")
    else:
        parts.append("启用 FMU 记录显示以进行调试 = 关")
    # 按返回状态筛选日志：选择量，按文档取值分支
    _v = _get(values, "Filter logs by return status")
    if _v is None:
        parts.append("筛选调试日志 = 确定")
    elif _same(_v, "OK"):
        parts.append("筛选调试日志 = 确定")
    elif _same(_v, "Warning"):
        parts.append("筛选调试日志 = 警告")
    elif _same(_v, "Discard"):
        parts.append("筛选调试日志 = 丢弃")
    elif _same(_v, "Error"):
        parts.append("筛选调试日志 = 错误")
    elif _same(_v, "Fatal"):
        parts.append("筛选调试日志 = 致命")
    elif _same(_v, "Pending"):
        parts.append("筛选调试日志 = 待处理")
    else:
        parts.append("筛选调试日志 = " + _one(_v))
    # 将调试日志重定向到：选择量，按文档取值分支
    _v = _get(values, "Redirect debug logs to")
    if _v is None:
        parts.append("直接流式传输调试日志 = 文件")
    elif _same(_v, "File"):
        parts.append("直接流式传输调试日志 = 文件")
    elif _same(_v, "Display"):
        parts.append("直接流式传输调试日志 = 显示")
    else:
        parts.append("直接流式传输调试日志 = " + _one(_v))
    # FMU 函数调用方式：选择量，按文档取值分支
    _v = _get(values, "Call FMU functions using")
    if _v is None:
        parts.append("为生成的代码指定 FMI API 的来源 = 自动")
    elif _same(_v, "auto"):
        parts.append("为生成的代码指定 FMI API 的来源 = 自动")
    elif _same(_v, "source code"):
        parts.append("为生成的代码指定 FMI API 的来源 = 源代码")
    elif _same(_v, "shared library"):
        parts.append("为生成的代码指定 FMI API 的来源 = 共享库")
    else:
        parts.append("为生成的代码指定 FMI API 的来源 = " + _one(_v))

