# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Combustion Engine Components/Fundamental Flow/Control_Volume_System.md
"""块描述：Control Volume System（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Control Volume System"
TITLE = "Control Volume System"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Fundamental Flow/Control_Volume_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "带传热的定容开放热力学系统"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Control Volume System 模块用于建模具有传热的定容开放热力学系统。该模块假设为理想气体，利用质量和能量守恒来确定压力和温度。该模块实现了一个汽车专用的 Constant Volume Pneumatic Chamber 模块，其中包含与乘用车发动机舱相关的热效应。您可以指定传热模型： 恒定、外部输入、外壁对流。 您可以使用 Control Volume System 模块来表示包含体积的发动机部件，包括管道和歧管。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("C", "input", "入口质量流量、热流率、质量分数 two-way connector port"),
    ("HeatTrnsfrRate", "input", "传热 scalar"),
    ("ExtnlFlwVel", "input", "外部流速 scalar"),
    ("ExtnlTemp", "input", "环境温度，单位为 K scalar"),
    ("Info", "output", "总线信号 bus"),
    ("C", "output", "出口压力、温度、焓、质量分数 two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of inlet ports", "Number of inlet ports", "端口数", "choice", "1"),
    ("Number of outlet ports", "Number of outlet ports", "端口数", "choice", "1"),
    ("Heat transfer model", "Heat transfer model", "选择模型", "choice", "Constant"),
    ("Image type", "Image type", "图标颜色", "choice", "Cold"),
    ("Chamber volume, Vch", "Chamber volume, Vch", "体积", "value", "0.0029"),
    ("Initial chamber pressure, Pinit", "Initial chamber pressure, Pinit", "压力", "value", "101325"),
    ("Initial chamber temperature, Tinit", "Initial chamber temperature, Tinit", "温度", "value", "298"),
    ("Ideal gas constant, R", "Ideal gas constant, R", "理想气体常数", "value", "287"),
    ("Specific heat capacity, cp", "Specific heat capacity, cp", "比热", "value", "1005"),
    ("Heat transfer rate, q_he", "Heat transfer rate, q_he", "速率", "value", "0"),
    ("External convection heat transfer coefficient, ext_tbl", "External convection heat transfer coefficient, ext_tbl", "歧管外部空气", "value", "[40 160 740 2000]"),
    ("External velocity breakpoints, ext_bpts", "External velocity breakpoints, ext_bpts", "歧管外部空气", "value", "linspace(0,180,4)"),
    ("External convection area, Aext_conv", "External convection area, Aext_conv", "歧管外部空气", "value", "0.125"),
    ("Thermal mass, m_wall", "Thermal mass, m_wall", "歧管壁面通用", "value", "7"),
    ("Wall heat capacity, cp_wall", "Wall heat capacity, cp_wall", "歧管壁面通用", "value", "900"),
    ("Initial mass temperature, Tmass", "Initial mass temperature, Tmass", "歧管壁面通用", "value", "293.15"),
    ("External wall thickness, Dext_cond", "External wall thickness, Dext_cond", "歧管壁面外部", "value", "0.004"),
    ("External conduction area, Aext_cond", "External conduction area, Aext_cond", "歧管壁面外部", "value", "0.003"),
    ("External wall thermal conductivity, kext", "External wall thermal conductivity, kext", "歧管壁面外部", "value", "25"),
    ("Internal wall thickness, Dint_cond", "Internal wall thickness, Dint_cond", "歧管壁内部", "value", "0.004"),
    ("Internal conduction area, Aint_cond", "Internal conduction area, Aint_cond", "歧管壁内部", "value", "0.003"),
    ("Internal wall thermal conductivity, kint", "Internal wall thermal conductivity, kint", "歧管壁内部", "value", "25"),
    ("Internal convection heat transfer coefficient, int_tbl", "Internal convection heat transfer coefficient, int_tbl", "歧管内空气", "value", "[40 160 740 2000]"),
    ("Internal mass flow rate breakpoints, int_bpts", "Internal mass flow rate breakpoints, int_bpts", "歧管内空气", "value", "linspace(0.0020,0.1100,4)"),
    ("Internal flow convection area, Aint_conv", "Internal flow convection area, Aint_conv", "歧管内空气", "value", "0.125"),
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
    # Number of inlet ports：选择量，按文档取值分支
    _v = _get(values, "Number of inlet ports")
    if _v is None:
        parts.append("端口数 = 1")
    elif _same(_v, "1"):
        parts.append("端口数 = 1")
    elif _same(_v, "0"):
        parts.append("端口数 = 0")
    elif _same(_v, "2"):
        parts.append("端口数 = 2")
    elif _same(_v, "3"):
        parts.append("端口数 = 3")
    elif _same(_v, "4"):
        parts.append("端口数 = 4")
    else:
        parts.append("端口数 = " + _one(_v))
    # Number of outlet ports：选择量，按文档取值分支
    _v = _get(values, "Number of outlet ports")
    if _v is None:
        parts.append("端口数 = 1")
    elif _same(_v, "1"):
        parts.append("端口数 = 1")
    elif _same(_v, "0"):
        parts.append("端口数 = 0")
    elif _same(_v, "2"):
        parts.append("端口数 = 2")
    elif _same(_v, "3"):
        parts.append("端口数 = 3")
    elif _same(_v, "4"):
        parts.append("端口数 = 4")
    else:
        parts.append("端口数 = " + _one(_v))
    # Heat transfer model：选择量，按文档取值分支
    _v = _get(values, "Heat transfer model")
    if _v is None:
        parts.append("选择模型 = Constant")
    elif _same(_v, "Constant"):
        parts.append("选择模型 = Constant")
    elif _same(_v, "External input"):
        parts.append("选择模型 = External input")
    elif _same(_v, "External wall convection"):
        parts.append("选择模型 = External wall convection")
    else:
        parts.append("选择模型 = " + _one(_v))
    # Image type：选择量，按文档取值分支
    _v = _get(values, "Image type")
    if _v is None:
        parts.append("图标颜色 = Cold")
    elif _same(_v, "Cold"):
        parts.append("图标颜色 = Cold")
    elif _same(_v, "Hot"):
        parts.append("图标颜色 = Hot")
    else:
        parts.append("图标颜色 = " + _one(_v))
    # Chamber volume, Vch：要填值或数据，取实例值或占位符
    _v = _get(values, "Chamber volume, Vch")
    if _v in (None, ''):
        parts.append("体积 = 0.0029")
    else:
        parts.append("体积 = " + _one(_v))
    # Initial chamber pressure, Pinit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial chamber pressure, Pinit")
    if _v in (None, ''):
        parts.append("压力 = 101325")
    else:
        parts.append("压力 = " + _one(_v))
    # Initial chamber temperature, Tinit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial chamber temperature, Tinit")
    if _v in (None, ''):
        parts.append("温度 = 298")
    else:
        parts.append("温度 = " + _one(_v))
    # Ideal gas constant, R：要填值或数据，取实例值或占位符
    _v = _get(values, "Ideal gas constant, R")
    if _v in (None, ''):
        parts.append("理想气体常数 = 287")
    else:
        parts.append("理想气体常数 = " + _one(_v))
    # Specific heat capacity, cp：要填值或数据，取实例值或占位符
    _v = _get(values, "Specific heat capacity, cp")
    if _v in (None, ''):
        parts.append("比热 = 1005")
    else:
        parts.append("比热 = " + _one(_v))
    # Heat transfer rate, q_he：要填值或数据，取实例值或占位符
    _v = _get(values, "Heat transfer rate, q_he")
    if _v in (None, ''):
        parts.append("速率 = 0")
    else:
        parts.append("速率 = " + _one(_v))
    # External convection heat transfer coefficient, ext_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "External convection heat transfer coefficient, ext_tbl")
    if _v in (None, ''):
        parts.append("歧管外部空气 = [40 160 740 2000]")
    else:
        parts.append("歧管外部空气 = " + _one(_v))
    # External velocity breakpoints, ext_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "External velocity breakpoints, ext_bpts")
    if _v in (None, ''):
        parts.append("歧管外部空气 = linspace(0,180,4)")
    else:
        parts.append("歧管外部空气 = " + _one(_v))
    # External convection area, Aext_conv：要填值或数据，取实例值或占位符
    _v = _get(values, "External convection area, Aext_conv")
    if _v in (None, ''):
        parts.append("歧管外部空气 = 0.125")
    else:
        parts.append("歧管外部空气 = " + _one(_v))
    # Thermal mass, m_wall：要填值或数据，取实例值或占位符
    _v = _get(values, "Thermal mass, m_wall")
    if _v in (None, ''):
        parts.append("歧管壁面通用 = 7")
    else:
        parts.append("歧管壁面通用 = " + _one(_v))
    # Wall heat capacity, cp_wall：要填值或数据，取实例值或占位符
    _v = _get(values, "Wall heat capacity, cp_wall")
    if _v in (None, ''):
        parts.append("歧管壁面通用 = 900")
    else:
        parts.append("歧管壁面通用 = " + _one(_v))
    # Initial mass temperature, Tmass：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mass temperature, Tmass")
    if _v in (None, ''):
        parts.append("歧管壁面通用 = 293.15")
    else:
        parts.append("歧管壁面通用 = " + _one(_v))
    # External wall thickness, Dext_cond：要填值或数据，取实例值或占位符
    _v = _get(values, "External wall thickness, Dext_cond")
    if _v in (None, ''):
        parts.append("歧管壁面外部 = 0.004")
    else:
        parts.append("歧管壁面外部 = " + _one(_v))
    # External conduction area, Aext_cond：要填值或数据，取实例值或占位符
    _v = _get(values, "External conduction area, Aext_cond")
    if _v in (None, ''):
        parts.append("歧管壁面外部 = 0.003")
    else:
        parts.append("歧管壁面外部 = " + _one(_v))
    # External wall thermal conductivity, kext：要填值或数据，取实例值或占位符
    _v = _get(values, "External wall thermal conductivity, kext")
    if _v in (None, ''):
        parts.append("歧管壁面外部 = 25")
    else:
        parts.append("歧管壁面外部 = " + _one(_v))
    # Internal wall thickness, Dint_cond：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal wall thickness, Dint_cond")
    if _v in (None, ''):
        parts.append("歧管壁内部 = 0.004")
    else:
        parts.append("歧管壁内部 = " + _one(_v))
    # Internal conduction area, Aint_cond：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal conduction area, Aint_cond")
    if _v in (None, ''):
        parts.append("歧管壁内部 = 0.003")
    else:
        parts.append("歧管壁内部 = " + _one(_v))
    # Internal wall thermal conductivity, kint：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal wall thermal conductivity, kint")
    if _v in (None, ''):
        parts.append("歧管壁内部 = 25")
    else:
        parts.append("歧管壁内部 = " + _one(_v))
    # Internal convection heat transfer coefficient, int_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal convection heat transfer coefficient, int_tbl")
    if _v in (None, ''):
        parts.append("歧管内空气 = [40 160 740 2000]")
    else:
        parts.append("歧管内空气 = " + _one(_v))
    # Internal mass flow rate breakpoints, int_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal mass flow rate breakpoints, int_bpts")
    if _v in (None, ''):
        parts.append("歧管内空气 = linspace(0.0020,0.1100,4)")
    else:
        parts.append("歧管内空气 = " + _one(_v))
    # Internal flow convection area, Aint_conv：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal flow convection area, Aint_conv")
    if _v in (None, ''):
        parts.append("歧管内空气 = 0.125")
    else:
        parts.append("歧管内空气 = " + _one(_v))

