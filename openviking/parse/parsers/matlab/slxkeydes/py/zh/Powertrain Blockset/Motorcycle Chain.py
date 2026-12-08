# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Drivetrain/Couplings/Motorcycle_Chain.md
"""块描述：Motorcycle Chain（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Motorcycle Chain"
TITLE = "Motorcycle Chain"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Couplings/Motorcycle_Chain.md",
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Couplings/Motorcycle_Chain.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现摩托车链条"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Motorcycle Chain 模块实现摩托车链条对 Motorcycle Body Longitudinal In-Plane 模块的动态影响，包括动态张力和力矩驱动耦合。 下图显示了链条与摩托车车架、后臂和后轮之间的几何关系。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("MDshft", "input", "前链轮上的传动轴力矩 scalar"),
    ("FCpR", "input", "后轮接地点处的纵向力和垂向力 vector"),
    ("ThetaFrm", "input", "主车架俯仰角 scalar"),
    ("ThetaArmR", "input", "后摇臂俯仰角 scalar"),
    ("MBrkR", "input", "后轮制动力矩 scalar"),
    ("AngAWhlR", "input", "后轮角加速度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("MDrvSprtR", "output", "后链轮处的车轮阻尼器力矩 scalar"),
    ("MDrvArmR", "output", "后摇臂处的驱动链力矩 scalar"),
    ("MDrvFrm", "output", "车架处的驱动链力矩 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coordinates, SprktFrPxz", "Coordinates, SprktFrPxz", "前链轮位置", "value", "[0.05 -0.05]"),
    ("Mass moment of inertia, SprktFrIyy", "Mass moment of inertia, SprktFrIyy", "前链轮惯量", "value", "0.005"),
    ("Radius, SprktFrR", "Radius, SprktFrR", "前链轮半径", "value", "0.04"),
    ("Mass moment of inertia, SprktRrIyy", "Mass moment of inertia, SprktRrIyy", "后链轮惯量", "value", "0.01"),
    ("Radius, SprktRrR", "Radius, SprktRrR", "后链轮半径", "value", "0.12"),
    ("Mass moment of inertia, WhlRrIyy", "Mass moment of inertia, WhlRrIyy", "后轮惯量", "value", "0.66"),
    ("Radius, WhlRrR", "Radius, WhlRrR", "后轮半径", "value", "0.33"),
    ("Arm length, ArmRrLen", "Arm length, ArmRrLen", "后摇臂长度", "value", "0.535"),
    ("Stiffness, WhlDmpK", "Stiffness, WhlDmpK", "车轮阻尼器刚度", "value", "1e4"),
    ("Damping, WhlDmpC", "Damping, WhlDmpC", "车轮阻尼", "value", "1e2"),
    ("Equilibrium angle", "Equilibrium angle", "车轮阻尼器平衡角", "value", "-15e-3"),
    ("Rear sprocket angular velocity, SprktRrAngV0", "Rear sprocket angular velocity, SprktRrAngV0", "角速度", "value", "0"),
    ("Rear wheel angular velocity, WhlRrAngV0", "Rear wheel angular velocity, WhlRrAngV0", "角速度", "value", "0"),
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
    # Coordinates, SprktFrPxz：要填值或数据，取实例值或占位符
    _v = _get(values, "Coordinates, SprktFrPxz")
    if _v in (None, ''):
        parts.append("前链轮位置 = [0.05 -0.05]")
    else:
        parts.append("前链轮位置 = " + _one(_v))
    # Mass moment of inertia, SprktFrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, SprktFrIyy")
    if _v in (None, ''):
        parts.append("前链轮惯量 = 0.005")
    else:
        parts.append("前链轮惯量 = " + _one(_v))
    # Radius, SprktFrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, SprktFrR")
    if _v in (None, ''):
        parts.append("前链轮半径 = 0.04")
    else:
        parts.append("前链轮半径 = " + _one(_v))
    # Mass moment of inertia, SprktRrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, SprktRrIyy")
    if _v in (None, ''):
        parts.append("后链轮惯量 = 0.01")
    else:
        parts.append("后链轮惯量 = " + _one(_v))
    # Radius, SprktRrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, SprktRrR")
    if _v in (None, ''):
        parts.append("后链轮半径 = 0.12")
    else:
        parts.append("后链轮半径 = " + _one(_v))
    # Mass moment of inertia, WhlRrIyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass moment of inertia, WhlRrIyy")
    if _v in (None, ''):
        parts.append("后轮惯量 = 0.66")
    else:
        parts.append("后轮惯量 = " + _one(_v))
    # Radius, WhlRrR：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius, WhlRrR")
    if _v in (None, ''):
        parts.append("后轮半径 = 0.33")
    else:
        parts.append("后轮半径 = " + _one(_v))
    # Arm length, ArmRrLen：要填值或数据，取实例值或占位符
    _v = _get(values, "Arm length, ArmRrLen")
    if _v in (None, ''):
        parts.append("后摇臂长度 = 0.535")
    else:
        parts.append("后摇臂长度 = " + _one(_v))
    # Stiffness, WhlDmpK：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness, WhlDmpK")
    if _v in (None, ''):
        parts.append("车轮阻尼器刚度 = 1e4")
    else:
        parts.append("车轮阻尼器刚度 = " + _one(_v))
    # Damping, WhlDmpC：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping, WhlDmpC")
    if _v in (None, ''):
        parts.append("车轮阻尼 = 1e2")
    else:
        parts.append("车轮阻尼 = " + _one(_v))
    # Equilibrium angle：要填值或数据，取实例值或占位符
    _v = _get(values, "Equilibrium angle")
    if _v in (None, ''):
        parts.append("车轮阻尼器平衡角 = -15e-3")
    else:
        parts.append("车轮阻尼器平衡角 = " + _one(_v))
    # Rear sprocket angular velocity, SprktRrAngV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear sprocket angular velocity, SprktRrAngV0")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Rear wheel angular velocity, WhlRrAngV0：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear wheel angular velocity, WhlRrAngV0")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))

