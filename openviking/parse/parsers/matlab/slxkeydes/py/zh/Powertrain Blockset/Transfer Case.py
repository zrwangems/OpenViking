# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Drivetrain/Final Drive Unit/Transfer_Case.md
"""块描述：Transfer Case（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Transfer Case"
TITLE = "Transfer Case"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Final Drive Unit/Transfer_Case.md",
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Final Drive Unit/Transfer_Case.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "作为行星锥齿轮的差速器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "分动器模块将差速器实现为行星锥齿轮系。该模块将传动轴锥齿轮与冠（齿圈）锥齿轮匹配。您可以指定： 行星架与传动轴传动比、冠齿轮位置、车轴和行星架的黏性阻尼系数。 使用分动器模块可以： 将变速器后传动轴动态耦合到车轮车轴或万向节、当最佳牵引力控制不需要被动或主动扭矩矢量分配时，对简化或较旧的传动系统建模、在通用变速箱和传动系场景中对机械功率分流建模。 该模块适用于硬件在环 (HIL) 和优化工作流。所有参数均可调。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("DriveshftTrq", "", "转矩 scalar"),
    ("Axl1Trq", "", "转矩 scalar"),
    ("Axl2Trq", "", "转矩 scalar"),
    ("Temp", "", "温度 scalar"),
    ("TrqSplitRatioConstant", "", "前轴扭矩分配比 scalar"),
    ("SpdLockConstant", "", "车轴转速锁定 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("DriveshftSpd", "output", "角速度 scalar"),
    ("Axl1Spd", "output", "角速度 scalar"),
    ("Axl2Spd", "output", "角速度 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Efficiency factors", "Efficiency factors", "指定配置", "choice", "Constant"),
    ("Interpolation method", "Interpolation method", "方法", "choice", "Flat"),
    ("Input ambient temperature", "Input ambient temperature", "创建输入端口", "toggle", "off"),
    ("Input front axle torque split ratio, TrqSplitRatio", "Input front axle torque split ratio, TrqSplitRatio", "创建输入端口", "toggle", "off"),
    ("Input axle speed lock, SpdLock", "Input axle speed lock, SpdLock", "创建输入端口", "toggle", "off"),
    ("Crown wheel (ring gear) located", "Crown wheel (ring gear) located", "指定冠状齿轮连接", "choice", "To the left of center-line"),
    ("Carrier to drive shaft ratio, Ndiff", "Carrier to drive shaft ratio, Ndiff", "比值", "value", "4"),
    ("Carrier inertia, Jd", "Carrier inertia, Jd", "惯性", "value", ".1"),
    ("Carrier damping, bd", "Carrier damping, bd", "阻尼", "value", "1e-3"),
    ("Axle 1 inertia, Jw1", "Axle 1 inertia, Jw1", "惯性", "value", ".1"),
    ("Axle 1 damping, bw1", "Axle 1 damping, bw1", "阻尼", "value", "1e-3"),
    ("Axle 2 inertia, Jw2", "Axle 2 inertia, Jw2", "惯性", "value", ".1"),
    ("Axle 2 damping, bw2", "Axle 2 damping, bw2", "阻尼", "value", "1e-3"),
    ("Axle 1 initial velocity, omegaw1o", "Axle 1 initial velocity, omegaw1o", "角速度", "value", "0"),
    ("Axle 2 initial velocity, omegaw2o", "Axle 2 initial velocity, omegaw2o", "角速度", "value", "0"),
    ("Constant efficiency factor, eta", "Constant efficiency factor, eta", "效率", "value", "1"),
    ("Efficiency lookup table, eta_tbl", "Efficiency lookup table, eta_tbl", "查找表 M -by- N -by- L array", "value", None),
    ("Efficiency torque breakpoints, Trq_bpts", "Efficiency torque breakpoints, Trq_bpts", "扭矩断点", "value", "[25, 50, 75, 100, 150, 200, 250]"),
    ("Efficiency speed breakpoints, omega_bpts", "Efficiency speed breakpoints, omega_bpts", "速度断点", "value", "[52.4 78.5 105 131 157 183 209 262 314 419 524]"),
    ("Efficiency temperature breakpoints, Temp_bpts", "Efficiency temperature breakpoints, Temp_bpts", "温度断点", "value", "[290 358]"),
    ("Ambient temperature, Tamb", "Ambient temperature, Tamb", "环境温度", "value", "297.15"),
    ("Front axle torque split ratio, TrqSplitRatio", "Front axle torque split ratio, TrqSplitRatio", "前轴扭矩分配比", "value", "0.5"),
    ("Axle speed lock, SpdLock", "Axle speed lock, SpdLock", "车轴转速锁定", "value", "0"),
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
    # Efficiency factors：选择量，按文档取值分支
    _v = _get(values, "Efficiency factors")
    if _v is None:
        parts.append("指定配置 = Constant")
    elif _same(_v, "Constant"):
        parts.append("指定配置 = Constant")
    elif _same(_v, "Driveshaft torque, speed and temperature"):
        parts.append("指定配置 = Driveshaft torque, speed and temperature")
    else:
        parts.append("指定配置 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("方法 = Flat")
    elif _same(_v, "Flat"):
        parts.append("方法 = Flat")
    elif _same(_v, "Nearest"):
        parts.append("方法 = Nearest")
    elif _same(_v, "Linear point-slope"):
        parts.append("方法 = Linear point-slope")
    elif _same(_v, "Linear Lagrange"):
        parts.append("方法 = Linear Lagrange")
    elif _same(_v, "Cubic spline"):
        parts.append("方法 = Cubic spline")
    else:
        parts.append("方法 = " + _one(_v))
    # Input ambient temperature：开关量，if/else 分支
    _v = _get(values, "Input ambient temperature")
    if _v is None:
        parts.append("创建输入端口 = 关")
    elif _on(_v):
        parts.append("创建输入端口 = 开")
    else:
        parts.append("创建输入端口 = 关")
    # Input front axle torque split ratio, TrqSplitRatio：开关量，if/else 分支
    _v = _get(values, "Input front axle torque split ratio, TrqSplitRatio")
    if _v is None:
        parts.append("创建输入端口 = 关")
    elif _on(_v):
        parts.append("创建输入端口 = 开")
    else:
        parts.append("创建输入端口 = 关")
    # Input axle speed lock, SpdLock：开关量，if/else 分支
    _v = _get(values, "Input axle speed lock, SpdLock")
    if _v is None:
        parts.append("创建输入端口 = 关")
    elif _on(_v):
        parts.append("创建输入端口 = 开")
    else:
        parts.append("创建输入端口 = 关")
    # Crown wheel (ring gear) located：选择量，按文档取值分支
    _v = _get(values, "Crown wheel (ring gear) located")
    if _v is None:
        parts.append("指定冠状齿轮连接 = To the left of center-line")
    elif _same(_v, "To the left of center-line"):
        parts.append("指定冠状齿轮连接 = To the left of center-line")
    elif _same(_v, "To the right of center-line"):
        parts.append("指定冠状齿轮连接 = To the right of center-line")
    else:
        parts.append("指定冠状齿轮连接 = " + _one(_v))
    # Carrier to drive shaft ratio, Ndiff：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier to drive shaft ratio, Ndiff")
    if _v in (None, ''):
        parts.append("比值 = 4")
    else:
        parts.append("比值 = " + _one(_v))
    # Carrier inertia, Jd：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier inertia, Jd")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Carrier damping, bd：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier damping, bd")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-3")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Axle 1 inertia, Jw1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 inertia, Jw1")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Axle 1 damping, bw1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 damping, bw1")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-3")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Axle 2 inertia, Jw2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 inertia, Jw2")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Axle 2 damping, bw2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 damping, bw2")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-3")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Axle 1 initial velocity, omegaw1o：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 initial velocity, omegaw1o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Axle 2 initial velocity, omegaw2o：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 initial velocity, omegaw2o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Constant efficiency factor, eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant efficiency factor, eta")
    if _v in (None, ''):
        parts.append("效率 = 1")
    else:
        parts.append("效率 = " + _one(_v))
    # Efficiency lookup table, eta_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency lookup table, eta_tbl")
    if _v not in (None, ''):
        parts.append("查找表 M -by- N -by- L array = " + _one(_v))
    # Efficiency torque breakpoints, Trq_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency torque breakpoints, Trq_bpts")
    if _v in (None, ''):
        parts.append("扭矩断点 = [25, 50, 75, 100, 150, 200, 250]")
    else:
        parts.append("扭矩断点 = " + _one(_v))
    # Efficiency speed breakpoints, omega_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency speed breakpoints, omega_bpts")
    if _v in (None, ''):
        parts.append("速度断点 = [52.4 78.5 105 131 157 183 209 262 314 419 524]")
    else:
        parts.append("速度断点 = " + _one(_v))
    # Efficiency temperature breakpoints, Temp_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency temperature breakpoints, Temp_bpts")
    if _v in (None, ''):
        parts.append("温度断点 = [290 358]")
    else:
        parts.append("温度断点 = " + _one(_v))
    # Ambient temperature, Tamb：要填值或数据，取实例值或占位符
    _v = _get(values, "Ambient temperature, Tamb")
    if _v in (None, ''):
        parts.append("环境温度 = 297.15")
    else:
        parts.append("环境温度 = " + _one(_v))
    # Front axle torque split ratio, TrqSplitRatio：要填值或数据，取实例值或占位符
    _v = _get(values, "Front axle torque split ratio, TrqSplitRatio")
    if _v in (None, ''):
        parts.append("前轴扭矩分配比 = 0.5")
    else:
        parts.append("前轴扭矩分配比 = " + _one(_v))
    # Axle speed lock, SpdLock：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle speed lock, SpdLock")
    if _v in (None, ''):
        parts.append("车轴转速锁定 = 0")
    else:
        parts.append("车轴转速锁定 = " + _one(_v))

