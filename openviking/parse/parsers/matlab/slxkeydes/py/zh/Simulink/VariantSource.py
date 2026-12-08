# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Signal Routing/Variant_Source.md
"""块描述：VariantSource（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VariantSource"
TITLE = "Variant Source"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Signal Routing/Variant_Source.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用变体在多个输入之间进行路由"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Variant Source 模块使您能够在单层中将组件的多个实现包含在信号的源上。 例如，假设您希望仿真此模型，以使用不同的雨量传感器控制汽车挡风玻璃雨刮器的速度。Variant Source 模块会在不同的雨量传感器之间切换。控制逻辑使用此信息将结果输出到 Variant Sink 模块。随后，Variant Sink 模块会在仿真期间的 wiper motor 模型与代码生成期间发送到传感器的命令之间切换。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "与第一个变体控制关联的输入端口 scalar | vector | matrix"),
    ("Port_N", "input", "与第 N 个变体控制关联的输入端口 scalar | vector | matrix"),
    ("Port_1", "output", "活动变体的输出 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Variant control mode", "Variant control mode", "变体控制模式", "value", None),
    ("Variant activation time", "Variant activation time", "软件选择活动变体选择的时间 update", "choice", "diagram"),
    ("Port and associated conditions", "Port and associated conditions", "变体选择、变体控制和条件的表格 empty table", "value", None),
    ("Port", "Port", "已连接输入端口数 no default", "value", None),
    ("Variant control label", "Variant control label", "label 模式下的选择名称 true or", "choice", "false"),
    ("Variant control switch", "Variant control switch", "用于仿真和代码生成工作流的变体选择", "choice", "(sim)"),
    ("Variant control expression", "Variant control expression", "确定活动选择的条件表达式 true or", "value", "false"),
    ("Condition (read-only)", "Condition (read-only)", "Simulink.VariantExpression 对象中的条件表达式 Read-only: N/A", "value", None),
    ("Label mode active choice", "Label mode active choice", "标签模式下活动选择的名称 true", "choice", "(Subsystem)"),
    ("Allow zero active variant controls", "Allow zero active variant controls", "在没有活动变体选择的情况下仿真模型", "toggle", "off"),
    ("Output function call", "Output function call", "接收并输出函数调用信号", "toggle", "off"),
    ("Show variant condition on block", "Show variant condition on block", "标注模块端口", "toggle", "off"),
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
    # Variant control mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Variant control mode")
    if _v not in (None, ''):
        parts.append("变体控制模式 = " + _one(_v))
    # Variant activation time：选择量，按文档取值分支
    _v = _get(values, "Variant activation time")
    if _v is None:
        parts.append("软件选择活动变体选择的时间 update = diagram")
    elif _same(_v, "diagram"):
        parts.append("软件选择活动变体选择的时间 update = diagram")
    elif _same(_v, "update diagram analyze all choices"):
        parts.append("软件选择活动变体选择的时间 update = update diagram analyze all choices")
    elif _same(_v, "code compile"):
        parts.append("软件选择活动变体选择的时间 update = code compile")
    elif _same(_v, "startup"):
        parts.append("软件选择活动变体选择的时间 update = startup")
    elif _same(_v, "inherit from Simulink.VariantControl"):
        parts.append("软件选择活动变体选择的时间 update = inherit from Simulink.VariantControl")
    else:
        parts.append("软件选择活动变体选择的时间 update = " + _one(_v))
    # Port and associated conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Port and associated conditions")
    if _v not in (None, ''):
        parts.append("变体选择、变体控制和条件的表格 empty table = " + _one(_v))
    # Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Port")
    if _v not in (None, ''):
        parts.append("已连接输入端口数 no default = " + _one(_v))
    # Variant control label：选择量，按文档取值分支
    _v = _get(values, "Variant control label")
    if _v is None:
        parts.append("label 模式下的选择名称 true or = false")
    elif _same(_v, "false"):
        parts.append("label 模式下的选择名称 true or = false")
    elif _same(_v, "string"):
        parts.append("label 模式下的选择名称 true or = string")
    else:
        parts.append("label 模式下的选择名称 true or = " + _one(_v))
    # Variant control switch：选择量，按文档取值分支
    _v = _get(values, "Variant control switch")
    if _v is None:
        parts.append("用于仿真和代码生成工作流的变体选择 = (sim)")
    elif _same(_v, "(sim)"):
        parts.append("用于仿真和代码生成工作流的变体选择 = (sim)")
    elif _same(_v, "(codegen)"):
        parts.append("用于仿真和代码生成工作流的变体选择 = (codegen)")
    else:
        parts.append("用于仿真和代码生成工作流的变体选择 = " + _one(_v))
    # Variant control expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Variant control expression")
    if _v in (None, ''):
        parts.append("确定活动选择的条件表达式 true or = false")
    else:
        parts.append("确定活动选择的条件表达式 true or = " + _one(_v))
    # Condition (read-only)：要填值或数据，取实例值或占位符
    _v = _get(values, "Condition (read-only)")
    if _v not in (None, ''):
        parts.append("Simulink.VariantExpression 对象中的条件表达式 Read-only: N/A = " + _one(_v))
    # Label mode active choice：选择量，按文档取值分支
    _v = _get(values, "Label mode active choice")
    if _v is None:
        parts.append("标签模式下活动选择的名称 true = (Subsystem)")
    elif _same(_v, "(Subsystem)"):
        parts.append("标签模式下活动选择的名称 true = (Subsystem)")
    elif _same(_v, "false (Subsystem1)"):
        parts.append("标签模式下活动选择的名称 true = false (Subsystem1)")
    else:
        parts.append("标签模式下活动选择的名称 true = " + _one(_v))
    # Allow zero active variant controls：开关量，if/else 分支
    _v = _get(values, "Allow zero active variant controls")
    if _v is None:
        parts.append("在没有活动变体选择的情况下仿真模型 = 关")
    elif _on(_v):
        parts.append("在没有活动变体选择的情况下仿真模型 = 开")
    else:
        parts.append("在没有活动变体选择的情况下仿真模型 = 关")
    # Output function call：开关量，if/else 分支
    _v = _get(values, "Output function call")
    if _v is None:
        parts.append("接收并输出函数调用信号 = 关")
    elif _on(_v):
        parts.append("接收并输出函数调用信号 = 开")
    else:
        parts.append("接收并输出函数调用信号 = 关")
    # Show variant condition on block：开关量，if/else 分支
    _v = _get(values, "Show variant condition on block")
    if _v is None:
        parts.append("标注模块端口 = 关")
    elif _on(_v):
        parts.append("标注模块端口 = 开")
    else:
        parts.append("标注模块端口 = 关")

