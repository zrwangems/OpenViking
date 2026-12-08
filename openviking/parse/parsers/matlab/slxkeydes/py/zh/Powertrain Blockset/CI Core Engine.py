# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Combustion Engine Components/Core Engine/CI_Core_Engine.md
"""块描述：CI Core Engine（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CI Core Engine"
TITLE = "CI Core Engine"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Core Engine/CI_Core_Engine.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从进气端口到排气端口的压燃式发动机"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CI Core Engine 模块实现从进气口到排气端口的压缩点火 (CI) 发动机。您可以将该模块用于硬件在环 (HIL) 发动机控制设计，或用于车辆级燃油经济性和性能仿真。 CI Core Engine 模块计算： 制动扭矩、排气温度、空燃比 (AFR)、燃油轨压力、发动机出口 (EO) 排气排放：、碳氢化合物 (HC)、一氧化碳 (CO)、一氧化氮和二氧化氮 (NOx)、二氧化碳 (CO2)、颗粒物 (PM)。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FuelMass", "input", "喷油器脉宽 vector"),
    ("Soi", "input", "燃油喷射开始正时 vector"),
    ("EngSpd", "input", "发动机转速 scalar"),
    ("FuelPrs", "input", "燃油轨压力 scalar"),
    ("Ect", "input", "发动机冷却温度 scalar"),
    ("Intk", "input", "进气端口压力、温度、焓、质量分数 two-way connector port"),
    ("Exh", "input", "排气端口压力、温度、焓、质量分数 two-way connector port"),
    ("Info", "output", "总线信号 bus"),
    ("EngTrq", "output", "发动机制动转矩 scalar"),
    ("Intk", "output", "进气端口质量流量、热流量、温度、质量分数 two-way connector port"),
    ("Exh", "output", "排气端口质量流量、热流量、温度、质量分数 two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Torque model", "Torque model", "选择转矩模型 Torque", "value", None),
    ("Number of cylinders, NCyl", "Number of cylinders, NCyl", "发动机气缸数", "value", "4"),
    ("Air standard temperature, Pstd", "Air standard temperature, Pstd", "温度", "value", "293.15"),
    ("Crank revolutions per power stroke, Cps", "Crank revolutions per power stroke, Cps", "每冲程转数", "value", "2"),
    ("Total displaced volume, Vd", "Total displaced volume, Vd", "体积", "value", "0.0015"),
    ("Ideal gas constant air, Rair", "Ideal gas constant air, Rair", "常量", "value", "287.05"),
    ("Air standard pressure, Pstd", "Air standard pressure, Pstd", "压力", "value", "101325"),
    ("Speed-density volumetric efficiency, f_nv", "Speed-density volumetric efficiency, f_nv", "查找表 array", "value", None),
    ("Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt", "Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt", "断点 vector", "value", None),
    ("Speed-density engine speed breakpoints, f_nv_n_bpt", "Speed-density engine speed breakpoints, f_nv_n_bpt", "断点 vector", "value", None),
    ("Torque table, f_tq_nf", "Torque table, f_tq_nf", "查找表 array", "value", None),
    ("Torque table fuel mass per injection breakpoints, f_tq_nf_f_bpt", "Torque table fuel mass per injection breakpoints, f_tq_nf_f_bpt", "断点", "value", "[0 3.5714 7.1429 10.7143 14.2857 17.8571 21.4286 25 28.5714 32.1429 35.7143 39.2857 42.8571 46.4286 50]"),
    ("Torque table speed breakpoints, f_tq_nf_n_bpt", "Torque table speed breakpoints, f_tq_nf_n_bpt", "断点", "value", "[1000 1410.7143 1821.4286 2232.1429 2642.8571 3053.5714 3464.2857 3875 4285.7143 4696.4286 5107.1429 5517.8571 5928.5714 6339.2857 6750]"),
    ("Fuel mass per injection breakpoints, f_tqs_f_bpt", "Fuel mass per injection breakpoints, f_tqs_f_bpt", "断点 vector", "value", None),
    ("Engine speed breakpoints, f_tqs_n_bpt", "Engine speed breakpoints, f_tqs_n_bpt", "断点", "value", "[500 750 1000 1250 1500 1750 2000 2250 2500 2750 3000 3250 3500 3750 4000]"),
    ("Optimal main start of injection timing, f_tqs_mainsoi", "Optimal main start of injection timing, f_tqs_mainsoi", "最佳 MAINSOI array", "value", None),
    ("Optimal intake manifold gas pressure, f_tqs_map", "Optimal intake manifold gas pressure, f_tqs_map", "最佳进气 MAP array", "value", None),
    ("Optimal exhaust manifold gas pressure, f_tqs_emap", "Optimal exhaust manifold gas pressure, f_tqs_emap", "最佳排气 MAP array", "value", None),
    ("Optimal intake manifold gas temperature, f_tqs_mat", "Optimal intake manifold gas temperature, f_tqs_mat", "最佳进气 MAT array", "value", None),
    ("Optimal intake gas oxygen percent, f_tqs_o2pct", "Optimal intake gas oxygen percent, f_tqs_o2pct", "最佳进气气体氧含量 array", "value", None),
    ("Optimal fuel rail pressure, f_tqs_fuelpress", "Optimal fuel rail pressure, f_tqs_fuelpress", "最佳燃油轨压力 array", "value", None),
    ("Optimal gross indicated mean effective pressure, f_tqs_imepg", "Optimal gross indicated mean effective pressure, f_tqs_imepg", "最佳平均有效压力 array", "value", None),
    ("Optimal friction mean effective pressure, f_tqs_fmep", "Optimal friction mean effective pressure, f_tqs_fmep", "最佳摩擦平均有效压力 array", "value", None),
    ("Optimal pumping mean effective pressure, f_tqs_pmep", "Optimal pumping mean effective pressure, f_tqs_pmep", "最佳泵气平均有效压力 array", "value", None),
    ("Friction multiplier as a function of temperature, f_tqs_fric_temp_mod", "Friction multiplier as a function of temperature, f_tqs_fric_temp_mod", "摩擦乘数 array", "value", None),
    ("Friction multiplier temperature breakpoints, f_tqs_fric_temp_bpt", "Friction multiplier temperature breakpoints, f_tqs_fric_temp_bpt", "断点 vector", "value", None),
    ("Main start of injection timing efficiency multiplier, f_tqs_mainsoi_eff", "Main start of injection timing efficiency multiplier, f_tqs_mainsoi_eff", "MAINSOI 效率乘数 array", "value", None),
    ("Main start of injection timing relative to optimal timing breakpoints, f_tqs_mainsoi_delta_bpt", "Main start of injection timing relative to optimal timing breakpoints, f_tqs_mainsoi_delta_bpt", "断点 vector", "value", None),
    ("Intake manifold gas pressure efficiency multiplier, f_tqs_map_eff", "Intake manifold gas pressure efficiency multiplier, f_tqs_map_eff", "进气压力效率乘数 array", "value", None),
    ("Intake manifold gas pressure ratio relative to optimal pressure ratio breakpoints, f_tqs_map_ratio_bpt", "Intake manifold gas pressure ratio relative to optimal pressure ratio breakpoints, f_tqs_map_ratio_bpt", "断点", "value", "[0.8;0.85;0.9;0.95;1;1.05;1.1;1.15;1.2;1.25;1.3;1.35;1.4;1.45;1.5]"),
    ("Intake manifold gas lambda breakpoints, f_tqs_lambda_bpt", "Intake manifold gas lambda breakpoints, f_tqs_lambda_bpt", "断点", "value", "[1.5 1.678571428571429 1.857142857142857 2.035714285714286 2.214285714285714 2.392857142857143 2.571428571428571 2.75 2.928571428571429 3.107142857142857 3.285714285714286 3.464285714285714 3.642857142857143 3.821428571428572 4]"),
    ("Intake manifold gas temperature efficiency multiplier, f_tqs_mat_eff", "Intake manifold gas temperature efficiency multiplier, f_tqs_mat_eff", "进气温度效率乘数 array", "value", None),
    ("Intake manifold gas temperature relative to optimal gas temperature breakpoints, f_tqs_mat_delta_bpt", "Intake manifold gas temperature relative to optimal gas temperature breakpoints, f_tqs_mat_delta_bpt", "断点", "value", "[-55;-50;-45;-40;-35;-30;-25;-20;-15;-10;-5;0;5;10;15]"),
    ("Intake manifold gas oxygen efficiency multiplier, f_tqs_o2pct_eff", "Intake manifold gas oxygen efficiency multiplier, f_tqs_o2pct_eff", "进气氧效率乘数 array", "value", None),
    ("Intake gas oxygen percent relative to optimal breakpoints, f_tqs_o2pct_delta_bpt", "Intake gas oxygen percent relative to optimal breakpoints, f_tqs_o2pct_delta_bpt", "断点 vector", "value", None),
    ("Fuel rail pressure efficiency multiplier, f_tqs_fuelpress_eff", "Fuel rail pressure efficiency multiplier, f_tqs_fuelpress_eff", "效率乘数 array", "value", None),
    ("Fuel rail pressure relative to optimal breakpoints, f_tqs_fuelpress_delta_bpt", "Fuel rail pressure relative to optimal breakpoints, f_tqs_fuelpress_delta_bpt", "断点 vector", "value", None),
    ("Fuel mass injection type identifier, f_tqs_f_inj_type", "Fuel mass injection type identifier, f_tqs_f_inj_type", "类型标识符", "value", "0"),
    ("Indicated mean effective pressure post inject correction, f_tqs_imep_post_corr", "Indicated mean effective pressure post inject correction, f_tqs_imep_post_corr", "后喷射修正 array", "value", None),
    ("Indicated mean effective pressure post inject mass sum breakpoints, f_tqs_f_post_sum_bpt", "Indicated mean effective pressure post inject mass sum breakpoints, f_tqs_f_post_sum_bpt", "断点", "value", "[0 3.571428571428572 7.142857142857143 10.71428571428571 14.28571428571429 17.85714285714286 21.42857142857143 25 28.57142857142857 32.14285714285715 35.71428571428572 39.28571428571428 42.85714285714285 46.42857142857143 50]"),
    ("Indicated mean effective pressure post inject start of inject timing centroid breakpoints, f_tqs_soi_post_cent_bpt", "Indicated mean effective pressure post inject start of inject timing centroid breakpoints, f_tqs_soi_post_cent_bpt", "断点", "value", "[150 160.7142857142857 171.4285714285714 182.1428571428571 192.8571428571429 203.5714285714286 214.2857142857143 225 235.7142857142857 246.4285714285714 257.1428571428571 267.8571428571429 278.5714285714286 289.2857142857143 300]"),
    ("Maximum start of injection angle for burned fuel, f_tqs_f_burned_soi_limit", "Maximum start of injection angle for burned fuel, f_tqs_f_burned_soi_limit", "已燃燃料的最大", "value", "SOI angle for burned fuel 500"),
    ("Exhaust temperature table, f_t_exh", "Exhaust temperature table, f_t_exh", "查找表 array", "value", None),
    ("Fuel mass per injection breakpoints, f_t_exh_f_bpt", "Fuel mass per injection breakpoints, f_t_exh_f_bpt", "断点", "value", "[0 3.5714 7.1429 10.7143 14.2857 17.8571 21.4286 25 28.5714 32.1429 35.7143 39.2857 42.8571 46.4286 50]"),
    ("Speed breakpoints, f_t_exh_n_bpt", "Speed breakpoints, f_t_exh_n_bpt", "断点", "value", "[1000 1410.7143 1821.4286 2232.1429 2642.8571 3053.5714 3464.2857 3875 4285.7143 4696.4286 5107.1429 5517.8571 5928.5714 6339.2857 6750]"),
    ("Optimal exhaust manifold gas temperature, f_tqs_exht", "Optimal exhaust manifold gas temperature, f_tqs_exht", "最优排气歧管气体温度 array", "value", None),
    ("Main start of injection timing exhaust temperature efficiency multiplier, f_tqs_exht_mainsoi_eff", "Main start of injection timing exhaust temperature efficiency multiplier, f_tqs_exht_mainsoi_eff", "主 SOI 正时效率乘数 array", "value", None),
    ("Intake manifold gas pressure exhaust temperature efficiency multiplier, f_tqs_exht_map_eff", "Intake manifold gas pressure exhaust temperature efficiency multiplier, f_tqs_exht_map_eff", "进气歧管效率乘数 array", "value", None),
    ("Intake manifold gas temperature exhaust temperature efficiency multiplier, f_tqs_exht_mat_eff", "Intake manifold gas temperature exhaust temperature efficiency multiplier, f_tqs_exht_mat_eff", "进气歧管效率乘数 array", "value", None),
    ("Intake manifold gas oxygen exhaust temperature efficiency multiplier, f_tqs_exht_o2pct_eff", "Intake manifold gas oxygen exhaust temperature efficiency multiplier, f_tqs_exht_o2pct_eff", "进气歧管效率乘数 array", "value", None),
    ("Fuel rail pressure exhaust temperature efficiency multiplier, f_tqs_exht_fuelpress_eff", "Fuel rail pressure exhaust temperature efficiency multiplier, f_tqs_exht_fuelpress_eff", "燃油轨压力排气温度效率乘数 array", "value", None),
    ("Post-injection cylinder wall heat loss transfer coefficient, f_tqs_exht_post_inj_wall_htc", "Post-injection cylinder wall heat loss transfer coefficient, f_tqs_exht_post_inj_wall_htc", "后喷射偏移", "value", "0"),
    ("CO2 mass fraction table, f_CO2_frac", "CO2 mass fraction table, f_CO2_frac", "二氧化碳 (CO 2 ) 排放查找表 array", "value", None),
    ("CO mass fraction table, f_CO_frac", "CO mass fraction table, f_CO_frac", "一氧化碳 (CO) 排放查找表 array", "value", None),
    ("HC mass fraction table, f_HC_frac", "HC mass fraction table, f_HC_frac", "碳氢化合物 (HC) 排放查找表 array", "value", None),
    ("NOx mass fraction table, f_NOx_frac", "NOx mass fraction table, f_NOx_frac", "一氧化氮和二氧化氮 (NOx) 排放查找表 array", "value", None),
    ("PM mass fraction table, f_PM_frac", "PM mass fraction table, f_PM_frac", "颗粒物 (PM) 排放查找表 array", "value", None),
    ("Engine speed breakpoints, f_exhfrac_n_bpt", "Engine speed breakpoints, f_exhfrac_n_bpt", "断点", "value", "[750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Engine torque breakpoints, f_exhfrac_trq_bpt", "Engine torque breakpoints, f_exhfrac_trq_bpt", "断点", "value", "[0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]"),
    ("Exhaust gas specific heat at constant pressure, cp_exh", "Exhaust gas specific heat at constant pressure, cp_exh", "比热", "value", "1005"),
    ("Stoichiometric air-fuel ratio, afr_stoich", "Stoichiometric air-fuel ratio, afr_stoich", "空燃比", "value", "14.6"),
    ("Fuel lower heating value, fuel_lhv", "Fuel lower heating value, fuel_lhv", "热值", "value", "42e6"),
    ("Fuel specific gravity, fuel_sg", "Fuel specific gravity, fuel_sg", "比重", "value", "0.832"),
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
    # Torque model：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque model")
    if _v not in (None, ''):
        parts.append("选择转矩模型 Torque = " + _one(_v))
    # Number of cylinders, NCyl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cylinders, NCyl")
    if _v in (None, ''):
        parts.append("发动机气缸数 = 4")
    else:
        parts.append("发动机气缸数 = " + _one(_v))
    # Air standard temperature, Pstd：要填值或数据，取实例值或占位符
    _v = _get(values, "Air standard temperature, Pstd")
    if _v in (None, ''):
        parts.append("温度 = 293.15")
    else:
        parts.append("温度 = " + _one(_v))
    # Crank revolutions per power stroke, Cps：要填值或数据，取实例值或占位符
    _v = _get(values, "Crank revolutions per power stroke, Cps")
    if _v in (None, ''):
        parts.append("每冲程转数 = 2")
    else:
        parts.append("每冲程转数 = " + _one(_v))
    # Total displaced volume, Vd：要填值或数据，取实例值或占位符
    _v = _get(values, "Total displaced volume, Vd")
    if _v in (None, ''):
        parts.append("体积 = 0.0015")
    else:
        parts.append("体积 = " + _one(_v))
    # Ideal gas constant air, Rair：要填值或数据，取实例值或占位符
    _v = _get(values, "Ideal gas constant air, Rair")
    if _v in (None, ''):
        parts.append("常量 = 287.05")
    else:
        parts.append("常量 = " + _one(_v))
    # Air standard pressure, Pstd：要填值或数据，取实例值或占位符
    _v = _get(values, "Air standard pressure, Pstd")
    if _v in (None, ''):
        parts.append("压力 = 101325")
    else:
        parts.append("压力 = " + _one(_v))
    # Speed-density volumetric efficiency, f_nv：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density volumetric efficiency, f_nv")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Speed-density engine speed breakpoints, f_nv_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density engine speed breakpoints, f_nv_n_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Torque table, f_tq_nf：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque table, f_tq_nf")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Torque table fuel mass per injection breakpoints, f_tq_nf_f_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque table fuel mass per injection breakpoints, f_tq_nf_f_bpt")
    if _v in (None, ''):
        parts.append("断点 = [0 3.5714 7.1429 10.7143 14.2857 17.8571 21.4286 25 28.5714 32.1429 35.7143 39.2857 42.8571 46.4286 50]")
    else:
        parts.append("断点 = " + _one(_v))
    # Torque table speed breakpoints, f_tq_nf_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque table speed breakpoints, f_tq_nf_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1000 1410.7143 1821.4286 2232.1429 2642.8571 3053.5714 3464.2857 3875 4285.7143 4696.4286 5107.1429 5517.8571 5928.5714 6339.2857 6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # Fuel mass per injection breakpoints, f_tqs_f_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel mass per injection breakpoints, f_tqs_f_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Engine speed breakpoints, f_tqs_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine speed breakpoints, f_tqs_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [500 750 1000 1250 1500 1750 2000 2250 2500 2750 3000 3250 3500 3750 4000]")
    else:
        parts.append("断点 = " + _one(_v))
    # Optimal main start of injection timing, f_tqs_mainsoi：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal main start of injection timing, f_tqs_mainsoi")
    if _v not in (None, ''):
        parts.append("最佳 MAINSOI array = " + _one(_v))
    # Optimal intake manifold gas pressure, f_tqs_map：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal intake manifold gas pressure, f_tqs_map")
    if _v not in (None, ''):
        parts.append("最佳进气 MAP array = " + _one(_v))
    # Optimal exhaust manifold gas pressure, f_tqs_emap：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal exhaust manifold gas pressure, f_tqs_emap")
    if _v not in (None, ''):
        parts.append("最佳排气 MAP array = " + _one(_v))
    # Optimal intake manifold gas temperature, f_tqs_mat：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal intake manifold gas temperature, f_tqs_mat")
    if _v not in (None, ''):
        parts.append("最佳进气 MAT array = " + _one(_v))
    # Optimal intake gas oxygen percent, f_tqs_o2pct：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal intake gas oxygen percent, f_tqs_o2pct")
    if _v not in (None, ''):
        parts.append("最佳进气气体氧含量 array = " + _one(_v))
    # Optimal fuel rail pressure, f_tqs_fuelpress：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal fuel rail pressure, f_tqs_fuelpress")
    if _v not in (None, ''):
        parts.append("最佳燃油轨压力 array = " + _one(_v))
    # Optimal gross indicated mean effective pressure, f_tqs_imepg：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal gross indicated mean effective pressure, f_tqs_imepg")
    if _v not in (None, ''):
        parts.append("最佳平均有效压力 array = " + _one(_v))
    # Optimal friction mean effective pressure, f_tqs_fmep：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal friction mean effective pressure, f_tqs_fmep")
    if _v not in (None, ''):
        parts.append("最佳摩擦平均有效压力 array = " + _one(_v))
    # Optimal pumping mean effective pressure, f_tqs_pmep：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal pumping mean effective pressure, f_tqs_pmep")
    if _v not in (None, ''):
        parts.append("最佳泵气平均有效压力 array = " + _one(_v))
    # Friction multiplier as a function of temperature, f_tqs_fric_temp_mod：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction multiplier as a function of temperature, f_tqs_fric_temp_mod")
    if _v not in (None, ''):
        parts.append("摩擦乘数 array = " + _one(_v))
    # Friction multiplier temperature breakpoints, f_tqs_fric_temp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction multiplier temperature breakpoints, f_tqs_fric_temp_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Main start of injection timing efficiency multiplier, f_tqs_mainsoi_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Main start of injection timing efficiency multiplier, f_tqs_mainsoi_eff")
    if _v not in (None, ''):
        parts.append("MAINSOI 效率乘数 array = " + _one(_v))
    # Main start of injection timing relative to optimal timing breakpoints, f_tqs_mainsoi_delta_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Main start of injection timing relative to optimal timing breakpoints, f_tqs_mainsoi_delta_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Intake manifold gas pressure efficiency multiplier, f_tqs_map_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas pressure efficiency multiplier, f_tqs_map_eff")
    if _v not in (None, ''):
        parts.append("进气压力效率乘数 array = " + _one(_v))
    # Intake manifold gas pressure ratio relative to optimal pressure ratio breakpoints, f_tqs_map_ratio_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas pressure ratio relative to optimal pressure ratio breakpoints, f_tqs_map_ratio_bpt")
    if _v in (None, ''):
        parts.append("断点 = [0.8;0.85;0.9;0.95;1;1.05;1.1;1.15;1.2;1.25;1.3;1.35;1.4;1.45;1.5]")
    else:
        parts.append("断点 = " + _one(_v))
    # Intake manifold gas lambda breakpoints, f_tqs_lambda_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas lambda breakpoints, f_tqs_lambda_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1.5 1.678571428571429 1.857142857142857 2.035714285714286 2.214285714285714 2.392857142857143 2.571428571428571 2.75 2.928571428571429 3.107142857142857 3.285714285714286 3.464285714285714 3.642857142857143 3.821428571428572 4]")
    else:
        parts.append("断点 = " + _one(_v))
    # Intake manifold gas temperature efficiency multiplier, f_tqs_mat_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas temperature efficiency multiplier, f_tqs_mat_eff")
    if _v not in (None, ''):
        parts.append("进气温度效率乘数 array = " + _one(_v))
    # Intake manifold gas temperature relative to optimal gas temperature breakpoints, f_tqs_mat_delta_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas temperature relative to optimal gas temperature breakpoints, f_tqs_mat_delta_bpt")
    if _v in (None, ''):
        parts.append("断点 = [-55;-50;-45;-40;-35;-30;-25;-20;-15;-10;-5;0;5;10;15]")
    else:
        parts.append("断点 = " + _one(_v))
    # Intake manifold gas oxygen efficiency multiplier, f_tqs_o2pct_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas oxygen efficiency multiplier, f_tqs_o2pct_eff")
    if _v not in (None, ''):
        parts.append("进气氧效率乘数 array = " + _one(_v))
    # Intake gas oxygen percent relative to optimal breakpoints, f_tqs_o2pct_delta_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake gas oxygen percent relative to optimal breakpoints, f_tqs_o2pct_delta_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Fuel rail pressure efficiency multiplier, f_tqs_fuelpress_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel rail pressure efficiency multiplier, f_tqs_fuelpress_eff")
    if _v not in (None, ''):
        parts.append("效率乘数 array = " + _one(_v))
    # Fuel rail pressure relative to optimal breakpoints, f_tqs_fuelpress_delta_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel rail pressure relative to optimal breakpoints, f_tqs_fuelpress_delta_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Fuel mass injection type identifier, f_tqs_f_inj_type：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel mass injection type identifier, f_tqs_f_inj_type")
    if _v in (None, ''):
        parts.append("类型标识符 = 0")
    else:
        parts.append("类型标识符 = " + _one(_v))
    # Indicated mean effective pressure post inject correction, f_tqs_imep_post_corr：要填值或数据，取实例值或占位符
    _v = _get(values, "Indicated mean effective pressure post inject correction, f_tqs_imep_post_corr")
    if _v not in (None, ''):
        parts.append("后喷射修正 array = " + _one(_v))
    # Indicated mean effective pressure post inject mass sum breakpoints, f_tqs_f_post_sum_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Indicated mean effective pressure post inject mass sum breakpoints, f_tqs_f_post_sum_bpt")
    if _v in (None, ''):
        parts.append("断点 = [0 3.571428571428572 7.142857142857143 10.71428571428571 14.28571428571429 17.85714285714286 21.42857142857143 25 28.57142857142857 32.14285714285715 35.71428571428572 39.28571428571428 42.85714285714285 46.42857142857143 50]")
    else:
        parts.append("断点 = " + _one(_v))
    # Indicated mean effective pressure post inject start of inject timing centroid breakpoints, f_tqs_soi_post_cent_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Indicated mean effective pressure post inject start of inject timing centroid breakpoints, f_tqs_soi_post_cent_bpt")
    if _v in (None, ''):
        parts.append("断点 = [150 160.7142857142857 171.4285714285714 182.1428571428571 192.8571428571429 203.5714285714286 214.2857142857143 225 235.7142857142857 246.4285714285714 257.1428571428571 267.8571428571429 278.5714285714286 289.2857142857143 300]")
    else:
        parts.append("断点 = " + _one(_v))
    # Maximum start of injection angle for burned fuel, f_tqs_f_burned_soi_limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum start of injection angle for burned fuel, f_tqs_f_burned_soi_limit")
    if _v in (None, ''):
        parts.append("已燃燃料的最大 = SOI 角 500")
    else:
        parts.append("已燃燃料的最大 = " + _one(_v))
    # Exhaust temperature table, f_t_exh：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust temperature table, f_t_exh")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Fuel mass per injection breakpoints, f_t_exh_f_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel mass per injection breakpoints, f_t_exh_f_bpt")
    if _v in (None, ''):
        parts.append("断点 = [0 3.5714 7.1429 10.7143 14.2857 17.8571 21.4286 25 28.5714 32.1429 35.7143 39.2857 42.8571 46.4286 50]")
    else:
        parts.append("断点 = " + _one(_v))
    # Speed breakpoints, f_t_exh_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_t_exh_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1000 1410.7143 1821.4286 2232.1429 2642.8571 3053.5714 3464.2857 3875 4285.7143 4696.4286 5107.1429 5517.8571 5928.5714 6339.2857 6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # Optimal exhaust manifold gas temperature, f_tqs_exht：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal exhaust manifold gas temperature, f_tqs_exht")
    if _v not in (None, ''):
        parts.append("最优排气歧管气体温度 array = " + _one(_v))
    # Main start of injection timing exhaust temperature efficiency multiplier, f_tqs_exht_mainsoi_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Main start of injection timing exhaust temperature efficiency multiplier, f_tqs_exht_mainsoi_eff")
    if _v not in (None, ''):
        parts.append("主 SOI 正时效率乘数 array = " + _one(_v))
    # Intake manifold gas pressure exhaust temperature efficiency multiplier, f_tqs_exht_map_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas pressure exhaust temperature efficiency multiplier, f_tqs_exht_map_eff")
    if _v not in (None, ''):
        parts.append("进气歧管效率乘数 array = " + _one(_v))
    # Intake manifold gas temperature exhaust temperature efficiency multiplier, f_tqs_exht_mat_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas temperature exhaust temperature efficiency multiplier, f_tqs_exht_mat_eff")
    if _v not in (None, ''):
        parts.append("进气歧管效率乘数 array = " + _one(_v))
    # Intake manifold gas oxygen exhaust temperature efficiency multiplier, f_tqs_exht_o2pct_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake manifold gas oxygen exhaust temperature efficiency multiplier, f_tqs_exht_o2pct_eff")
    if _v not in (None, ''):
        parts.append("进气歧管效率乘数 array = " + _one(_v))
    # Fuel rail pressure exhaust temperature efficiency multiplier, f_tqs_exht_fuelpress_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel rail pressure exhaust temperature efficiency multiplier, f_tqs_exht_fuelpress_eff")
    if _v not in (None, ''):
        parts.append("燃油轨压力排气温度效率乘数 array = " + _one(_v))
    # Post-injection cylinder wall heat loss transfer coefficient, f_tqs_exht_post_inj_wall_htc：要填值或数据，取实例值或占位符
    _v = _get(values, "Post-injection cylinder wall heat loss transfer coefficient, f_tqs_exht_post_inj_wall_htc")
    if _v in (None, ''):
        parts.append("后喷射偏移 = 0")
    else:
        parts.append("后喷射偏移 = " + _one(_v))
    # CO2 mass fraction table, f_CO2_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "CO2 mass fraction table, f_CO2_frac")
    if _v not in (None, ''):
        parts.append("二氧化碳 (CO 2 ) 排放查找表 array = " + _one(_v))
    # CO mass fraction table, f_CO_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "CO mass fraction table, f_CO_frac")
    if _v not in (None, ''):
        parts.append("一氧化碳 (CO) 排放查找表 array = " + _one(_v))
    # HC mass fraction table, f_HC_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "HC mass fraction table, f_HC_frac")
    if _v not in (None, ''):
        parts.append("碳氢化合物 (HC) 排放查找表 array = " + _one(_v))
    # NOx mass fraction table, f_NOx_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "NOx mass fraction table, f_NOx_frac")
    if _v not in (None, ''):
        parts.append("一氧化氮和二氧化氮 (NOx) 排放查找表 array = " + _one(_v))
    # PM mass fraction table, f_PM_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "PM mass fraction table, f_PM_frac")
    if _v not in (None, ''):
        parts.append("颗粒物 (PM) 排放查找表 array = " + _one(_v))
    # Engine speed breakpoints, f_exhfrac_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine speed breakpoints, f_exhfrac_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("断点 = " + _one(_v))
    # Engine torque breakpoints, f_exhfrac_trq_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine torque breakpoints, f_exhfrac_trq_bpt")
    if _v in (None, ''):
        parts.append("断点 = [0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]")
    else:
        parts.append("断点 = " + _one(_v))
    # Exhaust gas specific heat at constant pressure, cp_exh：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust gas specific heat at constant pressure, cp_exh")
    if _v in (None, ''):
        parts.append("比热 = 1005")
    else:
        parts.append("比热 = " + _one(_v))
    # Stoichiometric air-fuel ratio, afr_stoich：要填值或数据，取实例值或占位符
    _v = _get(values, "Stoichiometric air-fuel ratio, afr_stoich")
    if _v in (None, ''):
        parts.append("空燃比 = 14.6")
    else:
        parts.append("空燃比 = " + _one(_v))
    # Fuel lower heating value, fuel_lhv：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel lower heating value, fuel_lhv")
    if _v in (None, ''):
        parts.append("热值 = 42e6")
    else:
        parts.append("热值 = " + _one(_v))
    # Fuel specific gravity, fuel_sg：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel specific gravity, fuel_sg")
    if _v in (None, ''):
        parts.append("比重 = 0.832")
    else:
        parts.append("比重 = " + _one(_v))

