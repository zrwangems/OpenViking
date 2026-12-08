# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/Delay.md
"""块描述：Delay（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Delay"
TITLE = "Delay"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Delay.md",
    "Simulink/Discrete/Delay.md",
    "Simulink/Discrete/Enabled_Delay.md",
    "Simulink/Discrete/Resettable_Delay.md",
    "Simulink/Discrete/Variable_Integer_Delay.md",
    "Simulink/Quick Insert/Discrete/Delay_One_Step.md",
    "DSP System Toolbox HDL Support/Signal Operations/Delay.md",
    "DSP System Toolbox/Signal Operations/Delay.md",
    "HDL Coder/Commonly Used Blocks/Delay.md",
    "HDL Coder/Discrete/Delay.md",
    "HDL Coder/Discrete/Enabled_Delay.md",
    "HDL Coder/Discrete/Enabled_Resettable_Delay.md",
    "HDL Coder/Discrete/Resettable_Delay.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "按固定或可变采样周期延迟输入信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Delay 模块会在一段延迟之后再输出模块的输入。此模块根据延迟长度参数的值来确定延迟时间。此模块支持： 可变延迟长度、来自输入端口的初始条件的规范、状态存储、使用环形缓冲区而不是数组缓冲区来存储状态、用外部重置信号重置初始条件的状态、利用外部使能信号控制模块在每一时间步的执行。 初始模块输出取决于几个因素，例如初始条件参数和仿真开始时间等。有关详细信息，请参阅初始模块输出。外部重置参数确定模块输出是否在触发时重置为初始条件。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "数据输入信号 标量 | 向量"),
    ("d", "input", "延迟长度 标量"),
    ("Enable", "input", "外部使能信号 标量"),
    ("External reset", "input", "外部重置信号 标量"),
    ("x0", "input", "初始条件 标量 | 向量"),
    ("Port_1", "output", "输出信号 标量 | 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Delay length", "延迟长度", "延迟长度", "choice", "Dialog"),
    ("Initial condition", "初始条件", "初始条件", "choice", "Dialog"),
    ("Input processing", "输入处理", "指定基于采样或基于帧的处理", "choice", "(sample based)"),
    ("Use circular buffer for state", "使用环形缓冲区保存状态", "存储状态的环形缓冲区", "toggle", "off"),
    ("Prevent direct feedthrough", "防止直接馈通", "防止直接馈通", "toggle", "off"),
    ("Remove delay length check in generated code", "在生成代码中去除延迟长度检查", "删除延迟长度超出范围检查", "toggle", "off"),
    ("Diagnostic for delay length", "延迟长度的诊断", "延迟长度的诊断检查", "choice", "None"),
    ("Show enable port", "显示使能端口", "创建使能端口", "toggle", "off"),
    ("External reset", "外部重置", "外部状态重置", "choice", "None"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样时间命中点之间的离散间隔", "value", "-1"),
    ("State name", "状态名称", "模块状态的唯一名称", "choice", "''"),
    ("State name must resolve to Simulink signal object", "状态名称必须解析为 Simulink 信号对象", "要求将状态名称解析为信号对象", "toggle", "off"),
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
    # 延迟长度：选择量，按文档取值分支
    _v = _get(values, "Delay length")
    if _v is None:
        parts.append("延迟长度 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("延迟长度 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("延迟长度 = 输入端口")
    else:
        parts.append("延迟长度 = " + _one(_v))
    # 初始条件：选择量，按文档取值分支
    _v = _get(values, "Initial condition")
    if _v is None:
        parts.append("初始条件 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("初始条件 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("初始条件 = 输入端口")
    else:
        parts.append("初始条件 = " + _one(_v))
    # 输入处理：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("指定基于采样或基于帧的处理 = 元素作为通道(基于采样)")
    elif _same(_v, "(sample based)"):
        parts.append("指定基于采样或基于帧的处理 = 元素作为通道(基于采样)")
    elif _same(_v, "Columns as channels (frame based)"):
        parts.append("指定基于采样或基于帧的处理 = 列作为通道(基于帧)")
    else:
        parts.append("指定基于采样或基于帧的处理 = " + _one(_v))
    # 使用环形缓冲区保存状态：开关量，if/else 分支
    _v = _get(values, "Use circular buffer for state")
    if _v is None:
        parts.append("存储状态的环形缓冲区 = 关")
    elif _on(_v):
        parts.append("存储状态的环形缓冲区 = 开")
    else:
        parts.append("存储状态的环形缓冲区 = 关")
    # 防止直接馈通：开关量，if/else 分支
    _v = _get(values, "Prevent direct feedthrough")
    if _v is None:
        parts.append("防止直接馈通 = 关")
    elif _on(_v):
        parts.append("防止直接馈通 = 开")
    else:
        parts.append("防止直接馈通 = 关")
    # 在生成代码中去除延迟长度检查：开关量，if/else 分支
    _v = _get(values, "Remove delay length check in generated code")
    if _v is None:
        parts.append("删除延迟长度超出范围检查 = 关")
    elif _on(_v):
        parts.append("删除延迟长度超出范围检查 = 开")
    else:
        parts.append("删除延迟长度超出范围检查 = 关")
    # 延迟长度的诊断：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for delay length")
    if _v is None:
        parts.append("延迟长度的诊断检查 = 无")
    elif _same(_v, "None"):
        parts.append("延迟长度的诊断检查 = 无")
    elif _same(_v, "Warning"):
        parts.append("延迟长度的诊断检查 = 警告")
    elif _same(_v, "Error"):
        parts.append("延迟长度的诊断检查 = 错误")
    else:
        parts.append("延迟长度的诊断检查 = " + _one(_v))
    # 显示使能端口：开关量，if/else 分支
    _v = _get(values, "Show enable port")
    if _v is None:
        parts.append("创建使能端口 = 关")
    elif _on(_v):
        parts.append("创建使能端口 = 开")
    else:
        parts.append("创建使能端口 = 关")
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("外部状态重置 = 无")
    elif _same(_v, "None"):
        parts.append("外部状态重置 = 无")
    elif _same(_v, "Rising"):
        parts.append("外部状态重置 = 上升沿")
    elif _same(_v, "Falling"):
        parts.append("外部状态重置 = 下降沿")
    elif _same(_v, "Either"):
        parts.append("外部状态重置 = 任一沿")
    elif _same(_v, "Level"):
        parts.append("外部状态重置 = 电平")
    elif _same(_v, "Level hold"):
        parts.append("外部状态重置 = 电平保持")
    else:
        parts.append("外部状态重置 = " + _one(_v))
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样时间命中点之间的离散间隔 = -1")
    else:
        parts.append("采样时间命中点之间的离散间隔 = " + _one(_v))
    # 状态名称：选择量，按文档取值分支
    _v = _get(values, "State name")
    if _v is None:
        parts.append("模块状态的唯一名称 = ''")
    elif _same(_v, "''"):
        parts.append("模块状态的唯一名称 = ''")
    elif _same(_v, "alphanumeric string"):
        parts.append("模块状态的唯一名称 = 字母数字字符串")
    else:
        parts.append("模块状态的唯一名称 = " + _one(_v))
    # 状态名称必须解析为 Simulink 信号对象：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("要求将状态名称解析为信号对象 = 关")
    elif _on(_v):
        parts.append("要求将状态名称解析为信号对象 = 开")
    else:
        parts.append("要求将状态名称解析为信号对象 = 关")

