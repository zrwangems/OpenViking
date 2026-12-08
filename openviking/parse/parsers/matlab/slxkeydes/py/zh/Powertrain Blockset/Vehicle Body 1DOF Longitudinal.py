# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Vehicle Dynamics/Vehicle_Body_1DOF_Longitudinal.md
"""块描述：Vehicle Body 1DOF Longitudinal（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Vehicle Body 1DOF Longitudinal"
TITLE = "Vehicle Body 1DOF Longitudinal"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Vehicle Dynamics/Vehicle_Body_1DOF_Longitudinal.md",
    "Vehicle Dynamics Blockset/Vehicle Body/Vehicle_Body_1DOF_Longitudinal.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "两轴车辆前进和倒车运动"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Vehicle Body 1DOF Longitudinal 模块实现一个具有恒定质量、进行纵向（即前进和倒车）运动的一自由度（1DOF）刚性车体。使用此模块： 在动力总成和燃油经济性研究中，当由垂向和俯仰运动引起的载荷转移可忽略时，用于表示车辆的惯性载荷和阻力载荷、用于确定车辆跟随指定驾驶循环所需的发动机转矩和功率。 您可以选择模块选项，为外部力、力矩、空气温度和风速创建输入端口。 车辆车轴平行并形成一个平面。纵向方向位于该平面内，并且垂直于车轴。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FExt", "input", "车辆质心处的外力 array"),
    ("MExt", "input", "绕车辆质心的外力矩 array"),
    ("FwF", "input", "前轴总纵向力 scalar"),
    ("FwR", "input", "后轴总纵向力 scalar"),
    ("Grade", "input", "道路坡度角 scalar"),
    ("WindX", "input", "纵向风速 scalar"),
    ("WindXYZ", "input", "风速 array"),
    ("AirTemp", "input", "环境空气温度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("xdot", "output", "车身纵向速度 scalar"),
    ("FzF", "output", "前轮法向力 scalar"),
    ("FzR", "output", "后轮法向力 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("External forces", "External forces", "FExt 输入端口", "toggle", "off"),
    ("External moments", "External moments", "MExt 输入端口", "toggle", "off"),
    ("Air temperature", "Air temperature", "AirTemp 输入端口", "toggle", "off"),
    ("Wind X,Y,Z components", "Wind X,Y,Z components", "WindXYZ 输入端口", "toggle", "off"),
    ("Number of wheels on front axle, NF", "Number of wheels on front axle, NF", "前轮数量", "value", "2"),
    ("Number of wheels on rear axle, NR", "Number of wheels on rear axle, NR", "后轮数量", "value", "2"),
    ("Mass, m", "Mass, m", "车辆质量", "value", "1500"),
    ("Horizontal distance from CG to front axle, a", "Horizontal distance from CG to front axle, a", "前轴距离", "value", "1.4"),
    ("Horizontal distance from CG to rear axle, b", "Horizontal distance from CG to rear axle, b", "后轴距离", "value", "1.8"),
    ("CG height above axles, h", "CG height above axles, h", "高度", "value", ".35"),
    ("Longitudinal drag coefficient, Cd", "Longitudinal drag coefficient, Cd", "阻力", "value", ".3"),
    ("Longitudinal lift coefficient, Cl", "Longitudinal lift coefficient, Cl", "升力", "value", "0"),
    ("Longitudinal drag pitch moment, Cpm", "Longitudinal drag pitch moment, Cpm", "俯仰阻力", "value", "0"),
    ("Frontal area, Af", "Frontal area, Af", "面积", "value", "4"),
    ("Initial position, x_o", "Initial position, x_o", "位置", "value", "0"),
    ("Initial velocity, xdot_o", "Initial velocity, xdot_o", "速度", "value", "0"),
    ("Absolute air pressure, Pabs", "Absolute air pressure, Pabs", "压力", "value", "101325"),
    ("Air temperature, T", "Air temperature, T", "环境空气温度", "value", "273"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "重力", "value", "9.81"),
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
    # External forces：开关量，if/else 分支
    _v = _get(values, "External forces")
    if _v is None:
        parts.append("FExt 输入端口 = 关")
    elif _on(_v):
        parts.append("FExt 输入端口 = 开")
    else:
        parts.append("FExt 输入端口 = 关")
    # External moments：开关量，if/else 分支
    _v = _get(values, "External moments")
    if _v is None:
        parts.append("MExt 输入端口 = 关")
    elif _on(_v):
        parts.append("MExt 输入端口 = 开")
    else:
        parts.append("MExt 输入端口 = 关")
    # Air temperature：开关量，if/else 分支
    _v = _get(values, "Air temperature")
    if _v is None:
        parts.append("AirTemp 输入端口 = 关")
    elif _on(_v):
        parts.append("AirTemp 输入端口 = 开")
    else:
        parts.append("AirTemp 输入端口 = 关")
    # Wind X,Y,Z components：开关量，if/else 分支
    _v = _get(values, "Wind X,Y,Z components")
    if _v is None:
        parts.append("WindXYZ 输入端口 = 关")
    elif _on(_v):
        parts.append("WindXYZ 输入端口 = 开")
    else:
        parts.append("WindXYZ 输入端口 = 关")
    # Number of wheels on front axle, NF：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on front axle, NF")
    if _v in (None, ''):
        parts.append("前轮数量 = 2")
    else:
        parts.append("前轮数量 = " + _one(_v))
    # Number of wheels on rear axle, NR：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheels on rear axle, NR")
    if _v in (None, ''):
        parts.append("后轮数量 = 2")
    else:
        parts.append("后轮数量 = " + _one(_v))
    # Mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass, m")
    if _v in (None, ''):
        parts.append("车辆质量 = 1500")
    else:
        parts.append("车辆质量 = " + _one(_v))
    # Horizontal distance from CG to front axle, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal distance from CG to front axle, a")
    if _v in (None, ''):
        parts.append("前轴距离 = 1.4")
    else:
        parts.append("前轴距离 = " + _one(_v))
    # Horizontal distance from CG to rear axle, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal distance from CG to rear axle, b")
    if _v in (None, ''):
        parts.append("后轴距离 = 1.8")
    else:
        parts.append("后轴距离 = " + _one(_v))
    # CG height above axles, h：要填值或数据，取实例值或占位符
    _v = _get(values, "CG height above axles, h")
    if _v in (None, ''):
        parts.append("高度 = .35")
    else:
        parts.append("高度 = " + _one(_v))
    # Longitudinal drag coefficient, Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag coefficient, Cd")
    if _v in (None, ''):
        parts.append("阻力 = .3")
    else:
        parts.append("阻力 = " + _one(_v))
    # Longitudinal lift coefficient, Cl：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal lift coefficient, Cl")
    if _v in (None, ''):
        parts.append("升力 = 0")
    else:
        parts.append("升力 = " + _one(_v))
    # Longitudinal drag pitch moment, Cpm：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal drag pitch moment, Cpm")
    if _v in (None, ''):
        parts.append("俯仰阻力 = 0")
    else:
        parts.append("俯仰阻力 = " + _one(_v))
    # Frontal area, Af：要填值或数据，取实例值或占位符
    _v = _get(values, "Frontal area, Af")
    if _v in (None, ''):
        parts.append("面积 = 4")
    else:
        parts.append("面积 = " + _one(_v))
    # Initial position, x_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position, x_o")
    if _v in (None, ''):
        parts.append("位置 = 0")
    else:
        parts.append("位置 = " + _one(_v))
    # Initial velocity, xdot_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity, xdot_o")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))
    # Absolute air pressure, Pabs：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute air pressure, Pabs")
    if _v in (None, ''):
        parts.append("压力 = 101325")
    else:
        parts.append("压力 = " + _one(_v))
    # Air temperature, T：要填值或数据，取实例值或占位符
    _v = _get(values, "Air temperature, T")
    if _v in (None, ''):
        parts.append("环境空气温度 = 273")
    else:
        parts.append("环境空气温度 = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("重力 = 9.81")
    else:
        parts.append("重力 = " + _one(_v))

