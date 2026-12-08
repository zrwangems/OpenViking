# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Combustion Engines/Mapped_CI_Engine.md
"""块描述：Mapped CI Engine（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Mapped CI Engine"
TITLE = "Mapped CI Engine"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engines/Mapped_CI_Engine.md",
    "Vehicle Dynamics Blockset/Powertrain/Propulsion/Mapped_CI_Engine.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用查找表的压燃式发动机模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "该 Mapped CI Engine 模块使用功率、空气质量流量、燃油流量、排气温度、效率和排放性能查找表来实现一个映射的压燃 (CI) 发动机模型。您可以将该模块用于： 硬件在环 (HIL) 发动机控制设计、整车级燃油经济性和性能仿真。 这些查找表使用 Model-Based Calibration Toolbox™ 开发，是喷射燃油质量 F、发动机转矩 T、发动机转速 N 和发动机温度 TempEng 的函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FuelMassCmd", "input", "喷射燃油质量指令 scalar"),
    ("TrqCmd", "input", "扭矩指令 scalar"),
    ("EngSpd", "input", "发动机转速 scalar"),
    ("EngTemp", "input", "发动机温度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("EngTrq", "output", "功率 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input command", "Input command", "表函数", "choice", "Fuel mass"),
    ("Include turbocharger lag effect", "Include turbocharger lag effect", "增大时间常数", "toggle", "off"),
    ("Input engine temperature", "Input engine temperature", "创建输入端口", "toggle", "off"),
    ("Calibrate Maps", "Calibrate Maps", "使用测量数据校准表 selection", "value", None),
    ("Breakpoints for commanded fuel mass input, f_tbrake_f_bpt", "Breakpoints for commanded fuel mass input, f_tbrake_f_bpt", "断点 1 -by- M vector", "value", None),
    ("Breakpoints for commanded torque input, f_tbrake_t_bpt", "Breakpoints for commanded torque input, f_tbrake_t_bpt", "断点 1 -by- M vector", "value", None),
    ("Breakpoints for engine speed input, f_tbrake_n_bpt", "Breakpoints for engine speed input, f_tbrake_n_bpt", "断点 1 -by- N vector", "value", None),
    ("Breakpoints for temperature input, f_tbrake_engtmp_bpt", "Breakpoints for temperature input, f_tbrake_engtmp_bpt", "断点", "value", "[233.15 273.15 373.15]"),
    ("Number of cylinders, NCyl", "Number of cylinders, NCyl", "数量", "value", "4"),
    ("Crank revolutions per power stroke, Cps", "Crank revolutions per power stroke, Cps", "曲轴转数", "value", "2"),
    ("Total displaced volume, Vd", "Total displaced volume, Vd", "体积", "value", "0.0015"),
    ("Fuel lower heating value, Lhv", "Fuel lower heating value, Lhv", "热值", "value", "45e6"),
    ("Fuel specific gravity, Sg", "Fuel specific gravity, Sg", "比重", "value", "0.832"),
    ("Ideal gas constant air, Rair", "Ideal gas constant air, Rair", "常量", "value", "287"),
    ("Air standard pressure, Pstd", "Air standard pressure, Pstd", "压力", "value", "101325"),
    ("Air standard temperature, Tstd", "Air standard temperature, Tstd", "温度", "value", "293.15"),
    ("Boost torque line, f_tbrake_bst", "Boost torque line, f_tbrake_bst", "增压迟滞", "value", "[90,95,95,95,96,100,104,104,104,100,95,85,75,67,60,55]"),
    ("Time constant below boost line, tau_nat", "Time constant below boost line, tau_nat", "下方时间常数", "value", "0.1"),
    ("Rising maximum fuel mass boost time constant, tau_bst_rising", "Rising maximum fuel mass boost time constant, tau_bst_rising", "上升时间常数", "value", "1.0"),
    ("Falling maximum fuel mass boost time constant, tau_bst_falling", "Falling maximum fuel mass boost time constant, tau_bst_falling", "下降时间常数", "value", "0.7"),
    ("Turbocharger time constant blend fuel mass fraction, f_blend_frac", "Turbocharger time constant blend fuel mass fraction, f_blend_frac", "时间常数", "value", "0.01"),
    ("Brake torque map, f_tbrake", "Brake torque map, f_tbrake", "二维查找表 M -by- N matrix", "value", None),
    ("Plot brake torque map", "Plot brake torque map", "绘制表格 button", "action", None),
    ("Brake torque map, f_tbrake_3d", "Brake torque map, f_tbrake_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("Air mass flow map, f_air", "Air mass flow map, f_air", "二维查找表 M -by- N matrix", "value", None),
    ("Plot air mass map", "Plot air mass map", "绘制表格 button", "action", None),
    ("Air mass flow map, f_air_3d", "Air mass flow map, f_air_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("Fuel flow map, f_fuel", "Fuel flow map, f_fuel", "二维查找表 M -by- N matrix", "value", None),
    ("Plot fuel flow map", "Plot fuel flow map", "绘制表格 button", "action", None),
    ("Fuel flow map, f_fuel_3d", "Fuel flow map, f_fuel_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("Exhaust temperature map, f_texh", "Exhaust temperature map, f_texh", "二维查找表 M -by- N matrix", "value", None),
    ("Plot exhaust temperature map", "Plot exhaust temperature map", "绘制表格 button", "action", None),
    ("Exhaust temperature map, f_texh_3d", "Exhaust temperature map, f_texh_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("BSFC map, f_eff", "BSFC map, f_eff", "二维查找表 M -by- N matrix", "value", None),
    ("Plot BSFC map", "Plot BSFC map", "绘制表格 button", "action", None),
    ("BSFC map, f_eff_3d", "BSFC map, f_eff_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("EO HC map, f_hc", "EO HC map, f_hc", "二维查找表 M -by- N matrix", "value", None),
    ("Plot EO HC map", "Plot EO HC map", "绘制表格 button", "action", None),
    ("EO HC map, f_hc_3d", "EO HC map, f_hc_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("EO CO map, f_co", "EO CO map, f_co", "二维查找表 M -by- N matrix", "value", None),
    ("Plot EO CO map", "Plot EO CO map", "绘制表格 button", "action", None),
    ("EO CO map, f_co_3d", "EO CO map, f_co_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("EO NOx map, f_nox", "EO NOx map, f_nox", "二维查找表 M -by- N matrix", "value", None),
    ("Plot EO NOx map", "Plot EO NOx map", "绘制表格 button", "action", None),
    ("EO NOx map, f_nox_3d", "EO NOx map, f_nox_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("EO CO2 map, f_co2", "EO CO2 map, f_co2", "二维查找表 M -by- N matrix", "value", None),
    ("Plot CO2 map", "Plot CO2 map", "绘制表格 button", "action", None),
    ("EO CO2 map, f_co2_3d", "EO CO2 map, f_co2_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("EO PM map, f_pm", "EO PM map, f_pm", "二维查找表 M -by- N matrix", "value", None),
    ("Plot EO PM map", "Plot EO PM map", "绘制表格 button", "action", None),
    ("EO PM map, f_pm_3d", "EO PM map, f_pm_3d", "三维查找表 M -by- N -by- L array", "value", None),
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
    # Input command：选择量，按文档取值分支
    _v = _get(values, "Input command")
    if _v is None:
        parts.append("表函数 = Fuel mass")
    elif _same(_v, "Fuel mass"):
        parts.append("表函数 = Fuel mass")
    elif _same(_v, "Torque"):
        parts.append("表函数 = Torque")
    else:
        parts.append("表函数 = " + _one(_v))
    # Include turbocharger lag effect：开关量，if/else 分支
    _v = _get(values, "Include turbocharger lag effect")
    if _v is None:
        parts.append("增大时间常数 = 关")
    elif _on(_v):
        parts.append("增大时间常数 = 开")
    else:
        parts.append("增大时间常数 = 关")
    # Input engine temperature：开关量，if/else 分支
    _v = _get(values, "Input engine temperature")
    if _v is None:
        parts.append("创建输入端口 = 关")
    elif _on(_v):
        parts.append("创建输入端口 = 开")
    else:
        parts.append("创建输入端口 = 关")
    # Calibrate Maps：要填值或数据，取实例值或占位符
    _v = _get(values, "Calibrate Maps")
    if _v not in (None, ''):
        parts.append("使用测量数据校准表 selection = " + _one(_v))
    # Breakpoints for commanded fuel mass input, f_tbrake_f_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for commanded fuel mass input, f_tbrake_f_bpt")
    if _v not in (None, ''):
        parts.append("断点 1 -by- M vector = " + _one(_v))
    # Breakpoints for commanded torque input, f_tbrake_t_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for commanded torque input, f_tbrake_t_bpt")
    if _v not in (None, ''):
        parts.append("断点 1 -by- M vector = " + _one(_v))
    # Breakpoints for engine speed input, f_tbrake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for engine speed input, f_tbrake_n_bpt")
    if _v not in (None, ''):
        parts.append("断点 1 -by- N vector = " + _one(_v))
    # Breakpoints for temperature input, f_tbrake_engtmp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for temperature input, f_tbrake_engtmp_bpt")
    if _v in (None, ''):
        parts.append("断点 = [233.15 273.15 373.15]")
    else:
        parts.append("断点 = " + _one(_v))
    # Number of cylinders, NCyl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cylinders, NCyl")
    if _v in (None, ''):
        parts.append("数量 = 4")
    else:
        parts.append("数量 = " + _one(_v))
    # Crank revolutions per power stroke, Cps：要填值或数据，取实例值或占位符
    _v = _get(values, "Crank revolutions per power stroke, Cps")
    if _v in (None, ''):
        parts.append("曲轴转数 = 2")
    else:
        parts.append("曲轴转数 = " + _one(_v))
    # Total displaced volume, Vd：要填值或数据，取实例值或占位符
    _v = _get(values, "Total displaced volume, Vd")
    if _v in (None, ''):
        parts.append("体积 = 0.0015")
    else:
        parts.append("体积 = " + _one(_v))
    # Fuel lower heating value, Lhv：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel lower heating value, Lhv")
    if _v in (None, ''):
        parts.append("热值 = 45e6")
    else:
        parts.append("热值 = " + _one(_v))
    # Fuel specific gravity, Sg：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel specific gravity, Sg")
    if _v in (None, ''):
        parts.append("比重 = 0.832")
    else:
        parts.append("比重 = " + _one(_v))
    # Ideal gas constant air, Rair：要填值或数据，取实例值或占位符
    _v = _get(values, "Ideal gas constant air, Rair")
    if _v in (None, ''):
        parts.append("常量 = 287")
    else:
        parts.append("常量 = " + _one(_v))
    # Air standard pressure, Pstd：要填值或数据，取实例值或占位符
    _v = _get(values, "Air standard pressure, Pstd")
    if _v in (None, ''):
        parts.append("压力 = 101325")
    else:
        parts.append("压力 = " + _one(_v))
    # Air standard temperature, Tstd：要填值或数据，取实例值或占位符
    _v = _get(values, "Air standard temperature, Tstd")
    if _v in (None, ''):
        parts.append("温度 = 293.15")
    else:
        parts.append("温度 = " + _one(_v))
    # Boost torque line, f_tbrake_bst：要填值或数据，取实例值或占位符
    _v = _get(values, "Boost torque line, f_tbrake_bst")
    if _v in (None, ''):
        parts.append("增压迟滞 = [90,95,95,95,96,100,104,104,104,100,95,85,75,67,60,55]")
    else:
        parts.append("增压迟滞 = " + _one(_v))
    # Time constant below boost line, tau_nat：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant below boost line, tau_nat")
    if _v in (None, ''):
        parts.append("下方时间常数 = 0.1")
    else:
        parts.append("下方时间常数 = " + _one(_v))
    # Rising maximum fuel mass boost time constant, tau_bst_rising：要填值或数据，取实例值或占位符
    _v = _get(values, "Rising maximum fuel mass boost time constant, tau_bst_rising")
    if _v in (None, ''):
        parts.append("上升时间常数 = 1.0")
    else:
        parts.append("上升时间常数 = " + _one(_v))
    # Falling maximum fuel mass boost time constant, tau_bst_falling：要填值或数据，取实例值或占位符
    _v = _get(values, "Falling maximum fuel mass boost time constant, tau_bst_falling")
    if _v in (None, ''):
        parts.append("下降时间常数 = 0.7")
    else:
        parts.append("下降时间常数 = " + _one(_v))
    # Turbocharger time constant blend fuel mass fraction, f_blend_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbocharger time constant blend fuel mass fraction, f_blend_frac")
    if _v in (None, ''):
        parts.append("时间常数 = 0.01")
    else:
        parts.append("时间常数 = " + _one(_v))
    # Brake torque map, f_tbrake：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_tbrake")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot brake torque map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # Brake torque map, f_tbrake_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_tbrake_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # Air mass flow map, f_air：要填值或数据，取实例值或占位符
    _v = _get(values, "Air mass flow map, f_air")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot air mass map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # Air mass flow map, f_air_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Air mass flow map, f_air_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # Fuel flow map, f_fuel：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel flow map, f_fuel")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot fuel flow map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # Fuel flow map, f_fuel_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel flow map, f_fuel_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # Exhaust temperature map, f_texh：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust temperature map, f_texh")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot exhaust temperature map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # Exhaust temperature map, f_texh_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust temperature map, f_texh_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # BSFC map, f_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "BSFC map, f_eff")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot BSFC map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # BSFC map, f_eff_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "BSFC map, f_eff_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # EO HC map, f_hc：要填值或数据，取实例值或占位符
    _v = _get(values, "EO HC map, f_hc")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot EO HC map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # EO HC map, f_hc_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "EO HC map, f_hc_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # EO CO map, f_co：要填值或数据，取实例值或占位符
    _v = _get(values, "EO CO map, f_co")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot EO CO map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # EO CO map, f_co_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "EO CO map, f_co_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # EO NOx map, f_nox：要填值或数据，取实例值或占位符
    _v = _get(values, "EO NOx map, f_nox")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot EO NOx map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # EO NOx map, f_nox_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "EO NOx map, f_nox_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # EO CO2 map, f_co2：要填值或数据，取实例值或占位符
    _v = _get(values, "EO CO2 map, f_co2")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot CO2 map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # EO CO2 map, f_co2_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "EO CO2 map, f_co2_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # EO PM map, f_pm：要填值或数据，取实例值或占位符
    _v = _get(values, "EO PM map, f_pm")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Plot EO PM map：按钮型，只有帮助说明
    parts.append("绘制表格")
    # EO PM map, f_pm_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "EO PM map, f_pm_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))

