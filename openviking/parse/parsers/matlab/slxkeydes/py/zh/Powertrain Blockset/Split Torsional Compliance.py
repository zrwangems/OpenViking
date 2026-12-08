# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Drivetrain/Couplings/Split_Torsional_Compliance.md
"""块描述：Split Torsional Compliance（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Split Torsional Compliance"
TITLE = "Split Torsional Compliance"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Couplings/Split_Torsional_Compliance.md",
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Couplings/Split_Torsional_Compliance.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "分流扭转联轴器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Split Torsional Compliance 模块实现轴之间的并联弹簧-阻尼器耦合。通过选择以下 Coupling Configuration 参数之一，可以指定耦合类型： Shaft split — 单个输入轴与两个输出轴耦合、Shaft merge — 两个输入轴与单个输出轴耦合。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("RSpd", "input", "输入轴速度 scalar"),
    ("C1Spd", "input", "第一输出轴速度 scalar"),
    ("C2Spd", "input", "第二输出轴速度 scalar"),
    ("CSpd", "input", "输入速度 scalar"),
    ("R1Spd", "input", "第一输入轴速度 scalar"),
    ("R2Spd", "input", "第二输入轴速度 scalar"),
    ("R", "input", "输入轴角速度和扭矩 two-way connector port"),
    ("R1", "input", "第一输入轴角速度和扭矩 two-way connector port"),
    ("R2", "input", "第二输入轴角速度和力矩 two-way connector port"),
    ("Info", "output", "总线信号 bus"),
    ("RTrq", "output", "输入轴力矩 scalar"),
    ("C1Trq", "output", "第一输出轴力矩 scalar"),
    ("C2Trq", "output", "第二输出轴力矩 scalar"),
    ("CTrq", "output", "输出轴力矩 scalar"),
    ("R1Trq", "output", "第一输入轴力矩 scalar"),
    ("R2Trq", "output", "第二输入轴力矩 scalar"),
    ("C1", "output", "第一输出轴角速度和力矩 two-way connector port"),
    ("C2", "output", "第二输出轴角速度和力矩 two-way connector port"),
    ("C", "output", "输出轴角速度和力矩 two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port Configuration", "Port Configuration", "指定配置", "choice", "Simulink"),
    ("Coupling Configuration", "Coupling Configuration", "指定配置", "choice", "Shaft split"),
    ("Output Info bus", "Output Info bus", "选择", "toggle", "off"),
    ("Torsional stiffness, k1", "Torsional stiffness, k1", "刚度", "value", "5e4"),
    ("Torsional damping, b1", "Torsional damping, b1", "阻尼", "value", "1e2"),
    ("Damping cutoff frequency, omega1_c", "Damping cutoff frequency, omega1_c", "频率", "value", "3000"),
    ("Torsional stiffness, k2", "Torsional stiffness, k2", "刚度", "value", "5e4"),
    ("Torsional damping, b2", "Torsional damping, b2", "阻尼", "value", "1e2"),
    ("Damping cutoff frequency, omega2_c", "Damping cutoff frequency, omega2_c", "频率", "value", "3000"),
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
    # Port Configuration：选择量，按文档取值分支
    _v = _get(values, "Port Configuration")
    if _v is None:
        parts.append("指定配置 = Simulink")
    elif _same(_v, "Simulink"):
        parts.append("指定配置 = Simulink")
    elif _same(_v, "Two-way connection"):
        parts.append("指定配置 = Two-way connection")
    else:
        parts.append("指定配置 = " + _one(_v))
    # Coupling Configuration：选择量，按文档取值分支
    _v = _get(values, "Coupling Configuration")
    if _v is None:
        parts.append("指定配置 = Shaft split")
    elif _same(_v, "Shaft split"):
        parts.append("指定配置 = Shaft split")
    elif _same(_v, "Shaft merge"):
        parts.append("指定配置 = Shaft merge")
    else:
        parts.append("指定配置 = " + _one(_v))
    # Output Info bus：开关量，if/else 分支
    _v = _get(values, "Output Info bus")
    if _v is None:
        parts.append("选择 = 关")
    elif _on(_v):
        parts.append("选择 = 开")
    else:
        parts.append("选择 = 关")
    # Torsional stiffness, k1：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional stiffness, k1")
    if _v in (None, ''):
        parts.append("刚度 = 5e4")
    else:
        parts.append("刚度 = " + _one(_v))
    # Torsional damping, b1：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional damping, b1")
    if _v in (None, ''):
        parts.append("阻尼 = 1e2")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Damping cutoff frequency, omega1_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping cutoff frequency, omega1_c")
    if _v in (None, ''):
        parts.append("频率 = 3000")
    else:
        parts.append("频率 = " + _one(_v))
    # Torsional stiffness, k2：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional stiffness, k2")
    if _v in (None, ''):
        parts.append("刚度 = 5e4")
    else:
        parts.append("刚度 = " + _one(_v))
    # Torsional damping, b2：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional damping, b2")
    if _v in (None, ''):
        parts.append("阻尼 = 1e2")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Damping cutoff frequency, omega2_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping cutoff frequency, omega2_c")
    if _v in (None, ''):
        parts.append("频率 = 3000")
    else:
        parts.append("频率 = " + _one(_v))

