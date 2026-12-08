# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Combustion Engine Components/Core Engine/SI_Core_Engine.md
"""块描述：SI Core Engine（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SI Core Engine"
TITLE = "SI Core Engine"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Components/Core Engine/SI_Core_Engine.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Spark-ignition engine from intake to exhaust port"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SI Core Engine block implements a spark-ignition (SI) engine from intake to exhaust port."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("InjPw", "input", "Fuel injector pulse-width scalar"),
    ("SpkAdv", "input", "Spark advance scalar"),
    ("ICP", "input", "Intake cam phase angle command scalar"),
    ("ECP", "input", "Exhaust cam phase angle command scalar"),
    ("AmbPrs", "input", "Ambient pressure scalar"),
    ("EngSpd", "input", "Engine speed scalar"),
    ("Ect", "input", "Engine cooling temperature scalar"),
    ("Intk", "input", "Intake port pressure, temperature, enthalpy, mass fractions two-way connector port"),
    ("Exh", "input", "Exhaust port pressure, temperature, enthalpy, mass fractions two-way connector port"),
    ("Info", "output", "Bus signal bus"),
    ("EngTrq", "output", "Engine brake torque scalar"),
    ("Intk", "output", "Intake port mass flow rate, heat flow rate, temperature, mass fraction two-way connector port"),
    ("Exh", "output", "Exhaust port mass flow rate, heat flow rate, temperature, mass fraction two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Air mass flow model", "Air mass flow model", "Select air mass flow model Dual-Independent Variable Cam", "choice", "Phasing"),
    ("Torque model", "Torque model", "Select torque model Torque", "value", None),
    ("Number of cylinders, NCyl", "Number of cylinders, NCyl", "Engine cylinders", "value", "4"),
    ("Crank revolutions per power stroke, Cps", "Crank revolutions per power stroke, Cps", "Revolutions per stroke", "value", "2"),
    ("Total displaced volume, Vd", "Total displaced volume, Vd", "Volume", "value", "0.0015"),
    ("Ideal gas constant air, Rair", "Ideal gas constant air, Rair", "Constant", "value", "287"),
    ("Air standard pressure, Pstd", "Air standard pressure, Pstd", "Pressure", "value", "101325"),
    ("Air standard temperature, Tstd", "Air standard temperature, Tstd", "Temperature", "value", "293.15"),
    ("Speed-density volumetric efficiency, f_nv", "Speed-density volumetric efficiency, f_nv", "Lookup table array", "value", None),
    ("Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt", "Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt", "Breakpoints", "value", "[31 40.6428571428571 50.2857142857143 59.9285714285714 69.5714285714286 79.2142857142857 88.8571428571429 98.5 108.142857142857 117.785714285714 127.428571428571 137.071428571429 146.714285714286 156.357142857143 166]"),
    ("Speed-density engine speed breakpoints, f_nv_n_bpt", "Speed-density engine speed breakpoints, f_nv_n_bpt", "Breakpoints", "value", "[750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Cylinder volume at intake valve close table, f_vivc", "Cylinder volume at intake valve close table, f_vivc", "2-D lookup table array", "value", None),
    ("Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt", "Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt", "Breakpoints", "value", "[0 2.6316 5.2632 7.8947 10.5263 13.1579 15.7895 18.4211 21.0526 23.6842 26.3158 28.9474 31.5789 34.2105 36.8421 39.4737 42.1053 44.7368 47.3684 50]"),
    ("Cylinder trapped mass correction factor, f_tm_corr", "Cylinder trapped mass correction factor, f_tm_corr", "Lookup table array", "value", None),
    ("Normalized density breakpoints, f_tm_corr_nd_bpt", "Normalized density breakpoints, f_tm_corr_nd_bpt", "Breakpoints", "value", "[0.3 0.38947 0.47895 0.56842 0.65789 0.74737 0.83684 0.92632 1.0158 1.1053 1.1947 1.2842 1.3737 1.4632 1.5526 1.6421 1.7316 1.8211 1.9105 2]"),
    ("Engine speed breakpoints, f_tm_corr_n_bpt", "Engine speed breakpoints, f_tm_corr_n_bpt", "Breakpoints", "value", "[750 973.6842 1197.3684 1421.0526 1644.7368 1868.4211 2092.1053 2315.7895 2539.4737 2763.1579 2986.8421 3210.5263 3434.2105 3657.8947 3881.5789 4105.2632 4328.9474 4552.6316 4776.3158 5000]"),
    ("Intake mass flow, f_mdot_intk", "Intake mass flow, f_mdot_intk", "Lookup table array", "value", None),
    ("Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt", "Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt", "Breakpoints", "value", "[0 2.6316 5.2632 7.8947 10.5263 13.1579 15.7895 18.4211 21.0526 23.6842 26.3158 28.9474 31.5789 34.2105 36.8421 39.4737 42.1053 44.7368 47.3684 50]"),
    ("Trapped mass flow breakpoints, f_mdot_trpd_bpt", "Trapped mass flow breakpoints, f_mdot_trpd_bpt", "Breakpoints", "value", "[0 5.7895 11.5789 17.3684 23.1579 28.9474 34.7368 40.5263 46.3158 52.1053 57.8947 63.6842 69.4737 75.2632 81.0526 86.8421 92.6316 98.4211 104.2105 110]"),
    ("Air mass flow correction factor, f_mdot_air_corr", "Air mass flow correction factor, f_mdot_air_corr", "Lookup table array", "value", None),
    ("Engine load breakpoints for air mass flow correction, f_mdot_air_corr_ld_bpt", "Engine load breakpoints for air mass flow correction, f_mdot_air_corr_ld_bpt", "Breakpoints vector", "value", None),
    ("Engine speed breakpoints for air mass flow correction, f_mdot_air_n_bpt", "Engine speed breakpoints for air mass flow correction, f_mdot_air_n_bpt", "Breakpoints vector", "value", None),
    ("Torque table, f_tq_nl", "Torque table, f_tq_nl", "Lookup table [L x N] array", "value", None),
    ("Torque table load breakpoints, f_tq_nl_l_bpt", "Torque table load breakpoints, f_tq_nl_l_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Torque table speed breakpoints, f_tq_nl_n_bpt", "Torque table speed breakpoints, f_tq_nl_n_bpt", "Breakpoints", "value", "[750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Crank angle pressure and torque", "Crank angle pressure and torque", "Enable Crank angle signals", "toggle", "off"),
    ("Cylinder pressure, f_crk_prs", "Cylinder pressure, f_crk_prs", "Cylinder pressure table L x M x N array", "value", None),
    ("Brake torque, f_crk_btq", "Brake torque, f_crk_btq", "Brake torque table L x M x N array", "value", None),
    ("Speed breakpoints, f_crk_n_bpt", "Speed breakpoints, f_crk_n_bpt", "Speed breakpoints", "value", "[750 5000]"),
    ("Load breakpoints, f_crk_l_bpt", "Load breakpoints, f_crk_l_bpt", "Load breakpoints", "value", "[0.2 1.4]"),
    ("Crank angle breakpoints, f_crk_ang_bpt", "Crank angle breakpoints, f_crk_ang_bpt", "Crank angle breakpoints", "value", "[60 660]"),
    ("TDC compression angles by cylinder, f_crk_tdc_ang", "TDC compression angles by cylinder, f_crk_tdc_ang", "TDC compression angles by cylinder", "value", "[0 540 180 360]"),
    ("Inner torque table, f_tq_inr", "Inner torque table, f_tq_inr", "Lookup table array", "value", None),
    ("Friction torque table, f_tq_fric", "Friction torque table, f_tq_fric", "Lookup table array", "value", None),
    ("Engine temperature modifier on friction torque, f_fric_temp_mod", "Engine temperature modifier on friction torque, f_fric_temp_mod", "Lookup table", "value", "[3.96 3.22 2.56 2.26 2.11 2 1.9 1.83 1.76 1.7 1.65 1.6 1.55 1.49 1.44 1.41 1.38 1.35 1.32 1.3 1.27 1.25 1.24 1.21 1.2 1.18 1.16 1.15 1.13 1.12 1.11 1.1 1.09 1.08 1.07 1.06 1.05 1.05 1.04 1.03 1.02 1.02 1.01 1.01 1 1 1 0.999 0.997 0.995 0.993 0.991 0.989 0.987]"),
    ("Engine temperature modifier breakpoints, f_fric_temp_bpt", "Engine temperature modifier breakpoints, f_fric_temp_bpt", "Breakpoints", "value", "[274 276 278 280 282 284 286 288 290 292 294 296 298 300 302 304 306 308 310 312 314 316 318 320 322 324 326 328 330 332 334 336 338 340 342 344 346 348 350 352 354 356 358 360 362 364 366 368 370 372 374 376 378 380]"),
    ("Pumping torque table, f_tq_pump", "Pumping torque table, f_tq_pump", "Lookup table array", "value", None),
    ("Optimal spark table, f_sa_opt", "Optimal spark table, f_sa_opt", "Lookup table array", "value", None),
    ("Inner torque load breakpoints, f_tq_inr_l_bpt", "Inner torque load breakpoints, f_tq_inr_l_bpt", "Breakpoints", "value", "[0.2 0.28571 0.37143 0.45714 0.54286 0.62857 0.71429 0.8 0.88571 0.97143 1.0571 1.1429 1.2286 1.3143 1.4]"),
    ("Inner torque speed breakpoints, f_tq_inr_n_bpt", "Inner torque speed breakpoints, f_tq_inr_n_bpt", "Breakpoints", "value", "[750 1053.5714 1357.1429 1660.7143 1964.2857 2267.8571 2571.4286 2875 3178.5714 3482.1429 3785.7143 4089.2857 4392.8571 4696.4286 5000]"),
    ("Spark efficiency table, f_m_sa", "Spark efficiency table, f_m_sa", "Lookup table array", "value", None),
    ("Spark retard from optimal, f_del_sa_bpt", "Spark retard from optimal, f_del_sa_bpt", "Breakpoints", "value", "[0 0.75 1.5 2.25 3 3.75 4.5 5.25 6 6.75 7.5 8.25 9 9.75 10.5 11.25 12 12.75 13.5 14.25 15 15.75 16.5 17.25 18 18.75 19.5 20.25 21 21.75 22.5 23.25 24 24.75 25.5 26.25 27 27.75 28.5 29.25 30 30.75 31.5 32.25 33 33.75 34.5 35.25 36 36.75 37.5 38.25 39 39.75 40.5 41.25 42 42.75 43.5 44.25 45 45.75 46.5 47.25 48]"),
    ("Lambda efficiency, f_m_lam", "Lambda efficiency, f_m_lam", "Lookup table array", "value", None),
    ("Lambda breakpoints, f_m_lam_bpt", "Lambda breakpoints, f_m_lam_bpt", "Breakpoints", "value", "[0.65 0.7 0.75 0.8 0.85 0.9 0.95 1 1.05 1.1]"),
    ("Exhaust temperature table, f_t_exh", "Exhaust temperature table, f_t_exh", "Lookup table array", "value", None),
    ("Load breakpoints, f_t_exh_l_bpt", "Load breakpoints, f_t_exh_l_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Speed breakpoints, f_t_exh_n_bpt", "Speed breakpoints, f_t_exh_n_bpt", "Breakpoints", "value", "[750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Exhaust gas specific heat at constant pressure, cp_exh", "Exhaust gas specific heat at constant pressure, cp_exh", "Specific heat", "value", "1005"),
    ("CO2 mass fraction table, f_CO2_frac", "CO2 mass fraction table, f_CO2_frac", "Carbon dioxide (CO 2 ) emission lookup table array", "value", None),
    ("CO mass fraction table, f_CO_frac", "CO mass fraction table, f_CO_frac", "Carbon monoxide (CO) emission lookup table array", "value", None),
    ("HC mass fraction table, f_HC_frac", "HC mass fraction table, f_HC_frac", "Hydrocarbon (HC) emission lookup table array", "value", None),
    ("NOx mass fraction table, f_NOx_frac", "NOx mass fraction table, f_NOx_frac", "Nitric oxide and nitrogen dioxide (NOx) emission lookup table array", "value", None),
    ("PM mass fraction table, f_PM_frac", "PM mass fraction table, f_PM_frac", "Particulate matter (PM) emission lookup table array", "value", None),
    ("Engine speed breakpoints, f_exhfrac_n_bpt", "Engine speed breakpoints, f_exhfrac_n_bpt", "Breakpoints", "value", "[750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Engine torque breakpoints, f_exhfrac_trq_bpt", "Engine torque breakpoints, f_exhfrac_trq_bpt", "Breakpoints", "value", "[0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]"),
    ("Injector slope, Sinj", "Injector slope, Sinj", "Slope", "value", "6.45161290322581"),
    ("Stoichiometric air-fuel ratio, afr_stoich", "Stoichiometric air-fuel ratio, afr_stoich", "Air-fuel ratio", "value", "14.6"),
    ("Fuel lower heating value, fuel_lhv", "Fuel lower heating value, fuel_lhv", "Heating value", "value", "46e6"),
    ("Fuel specific gravity, fuel_sg", "Fuel specific gravity, fuel_sg", "Specific gravity", "value", "0.745"),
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
    # Air mass flow model：选择量，按文档取值分支
    _v = _get(values, "Air mass flow model")
    if _v is None:
        parts.append("Select air mass flow model Dual-Independent Variable Cam = Phasing")
    elif _same(_v, "Phasing"):
        parts.append("Select air mass flow model Dual-Independent Variable Cam = Phasing")
    elif _same(_v, "Simple Speed-Density"):
        parts.append("Select air mass flow model Dual-Independent Variable Cam = Simple Speed-Density")
    else:
        parts.append("Select air mass flow model Dual-Independent Variable Cam = " + _one(_v))
    # Torque model：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque model")
    if _v not in (None, ''):
        parts.append("Select torque model Torque = " + _one(_v))
    # Number of cylinders, NCyl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cylinders, NCyl")
    if _v in (None, ''):
        parts.append("Engine cylinders = 4")
    else:
        parts.append("Engine cylinders = " + _one(_v))
    # Crank revolutions per power stroke, Cps：要填值或数据，取实例值或占位符
    _v = _get(values, "Crank revolutions per power stroke, Cps")
    if _v in (None, ''):
        parts.append("Revolutions per stroke = 2")
    else:
        parts.append("Revolutions per stroke = " + _one(_v))
    # Total displaced volume, Vd：要填值或数据，取实例值或占位符
    _v = _get(values, "Total displaced volume, Vd")
    if _v in (None, ''):
        parts.append("Volume = 0.0015")
    else:
        parts.append("Volume = " + _one(_v))
    # Ideal gas constant air, Rair：要填值或数据，取实例值或占位符
    _v = _get(values, "Ideal gas constant air, Rair")
    if _v in (None, ''):
        parts.append("Constant = 287")
    else:
        parts.append("Constant = " + _one(_v))
    # Air standard pressure, Pstd：要填值或数据，取实例值或占位符
    _v = _get(values, "Air standard pressure, Pstd")
    if _v in (None, ''):
        parts.append("Pressure = 101325")
    else:
        parts.append("Pressure = " + _one(_v))
    # Air standard temperature, Tstd：要填值或数据，取实例值或占位符
    _v = _get(values, "Air standard temperature, Tstd")
    if _v in (None, ''):
        parts.append("Temperature = 293.15")
    else:
        parts.append("Temperature = " + _one(_v))
    # Speed-density volumetric efficiency, f_nv：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density volumetric efficiency, f_nv")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [31 40.6428571428571 50.2857142857143 59.9285714285714 69.5714285714286 79.2142857142857 88.8571428571429 98.5 108.142857142857 117.785714285714 127.428571428571 137.071428571429 146.714285714286 156.357142857143 166]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed-density engine speed breakpoints, f_nv_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density engine speed breakpoints, f_nv_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Cylinder volume at intake valve close table, f_vivc：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder volume at intake valve close table, f_vivc")
    if _v not in (None, ''):
        parts.append("2-D lookup table array = " + _one(_v))
    # Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 2.6316 5.2632 7.8947 10.5263 13.1579 15.7895 18.4211 21.0526 23.6842 26.3158 28.9474 31.5789 34.2105 36.8421 39.4737 42.1053 44.7368 47.3684 50]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Cylinder trapped mass correction factor, f_tm_corr：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder trapped mass correction factor, f_tm_corr")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Normalized density breakpoints, f_tm_corr_nd_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized density breakpoints, f_tm_corr_nd_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.3 0.38947 0.47895 0.56842 0.65789 0.74737 0.83684 0.92632 1.0158 1.1053 1.1947 1.2842 1.3737 1.4632 1.5526 1.6421 1.7316 1.8211 1.9105 2]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Engine speed breakpoints, f_tm_corr_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine speed breakpoints, f_tm_corr_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 973.6842 1197.3684 1421.0526 1644.7368 1868.4211 2092.1053 2315.7895 2539.4737 2763.1579 2986.8421 3210.5263 3434.2105 3657.8947 3881.5789 4105.2632 4328.9474 4552.6316 4776.3158 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Intake mass flow, f_mdot_intk：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake mass flow, f_mdot_intk")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 2.6316 5.2632 7.8947 10.5263 13.1579 15.7895 18.4211 21.0526 23.6842 26.3158 28.9474 31.5789 34.2105 36.8421 39.4737 42.1053 44.7368 47.3684 50]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Trapped mass flow breakpoints, f_mdot_trpd_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Trapped mass flow breakpoints, f_mdot_trpd_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 5.7895 11.5789 17.3684 23.1579 28.9474 34.7368 40.5263 46.3158 52.1053 57.8947 63.6842 69.4737 75.2632 81.0526 86.8421 92.6316 98.4211 104.2105 110]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Air mass flow correction factor, f_mdot_air_corr：要填值或数据，取实例值或占位符
    _v = _get(values, "Air mass flow correction factor, f_mdot_air_corr")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Engine load breakpoints for air mass flow correction, f_mdot_air_corr_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine load breakpoints for air mass flow correction, f_mdot_air_corr_ld_bpt")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Engine speed breakpoints for air mass flow correction, f_mdot_air_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine speed breakpoints for air mass flow correction, f_mdot_air_n_bpt")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Torque table, f_tq_nl：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque table, f_tq_nl")
    if _v not in (None, ''):
        parts.append("Lookup table [L x N] array = " + _one(_v))
    # Torque table load breakpoints, f_tq_nl_l_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque table load breakpoints, f_tq_nl_l_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Torque table speed breakpoints, f_tq_nl_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque table speed breakpoints, f_tq_nl_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Crank angle pressure and torque：开关量，if/else 分支
    _v = _get(values, "Crank angle pressure and torque")
    if _v is None:
        parts.append("Enable Crank angle signals = off")
    elif _on(_v):
        parts.append("Enable Crank angle signals = on")
    else:
        parts.append("Enable Crank angle signals = off")
    # Cylinder pressure, f_crk_prs：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder pressure, f_crk_prs")
    if _v not in (None, ''):
        parts.append("Cylinder pressure table L x M x N array = " + _one(_v))
    # Brake torque, f_crk_btq：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque, f_crk_btq")
    if _v not in (None, ''):
        parts.append("Brake torque table L x M x N array = " + _one(_v))
    # Speed breakpoints, f_crk_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_crk_n_bpt")
    if _v in (None, ''):
        parts.append("Speed breakpoints = [750 5000]")
    else:
        parts.append("Speed breakpoints = " + _one(_v))
    # Load breakpoints, f_crk_l_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_crk_l_bpt")
    if _v in (None, ''):
        parts.append("Load breakpoints = [0.2 1.4]")
    else:
        parts.append("Load breakpoints = " + _one(_v))
    # Crank angle breakpoints, f_crk_ang_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Crank angle breakpoints, f_crk_ang_bpt")
    if _v in (None, ''):
        parts.append("Crank angle breakpoints = [60 660]")
    else:
        parts.append("Crank angle breakpoints = " + _one(_v))
    # TDC compression angles by cylinder, f_crk_tdc_ang：要填值或数据，取实例值或占位符
    _v = _get(values, "TDC compression angles by cylinder, f_crk_tdc_ang")
    if _v in (None, ''):
        parts.append("TDC compression angles by cylinder = [0 540 180 360]")
    else:
        parts.append("TDC compression angles by cylinder = " + _one(_v))
    # Inner torque table, f_tq_inr：要填值或数据，取实例值或占位符
    _v = _get(values, "Inner torque table, f_tq_inr")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Friction torque table, f_tq_fric：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction torque table, f_tq_fric")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Engine temperature modifier on friction torque, f_fric_temp_mod：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine temperature modifier on friction torque, f_fric_temp_mod")
    if _v in (None, ''):
        parts.append("Lookup table = [3.96 3.22 2.56 2.26 2.11 2 1.9 1.83 1.76 1.7 1.65 1.6 1.55 1.49 1.44 1.41 1.38 1.35 1.32 1.3 1.27 1.25 1.24 1.21 1.2 1.18 1.16 1.15 1.13 1.12 1.11 1.1 1.09 1.08 1.07 1.06 1.05 1.05 1.04 1.03 1.02 1.02 1.01 1.01 1 1 1 0.999 0.997 0.995 0.993 0.991 0.989 0.987]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Engine temperature modifier breakpoints, f_fric_temp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine temperature modifier breakpoints, f_fric_temp_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [274 276 278 280 282 284 286 288 290 292 294 296 298 300 302 304 306 308 310 312 314 316 318 320 322 324 326 328 330 332 334 336 338 340 342 344 346 348 350 352 354 356 358 360 362 364 366 368 370 372 374 376 378 380]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Pumping torque table, f_tq_pump：要填值或数据，取实例值或占位符
    _v = _get(values, "Pumping torque table, f_tq_pump")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Optimal spark table, f_sa_opt：要填值或数据，取实例值或占位符
    _v = _get(values, "Optimal spark table, f_sa_opt")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Inner torque load breakpoints, f_tq_inr_l_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Inner torque load breakpoints, f_tq_inr_l_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.28571 0.37143 0.45714 0.54286 0.62857 0.71429 0.8 0.88571 0.97143 1.0571 1.1429 1.2286 1.3143 1.4]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Inner torque speed breakpoints, f_tq_inr_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Inner torque speed breakpoints, f_tq_inr_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1053.5714 1357.1429 1660.7143 1964.2857 2267.8571 2571.4286 2875 3178.5714 3482.1429 3785.7143 4089.2857 4392.8571 4696.4286 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Spark efficiency table, f_m_sa：要填值或数据，取实例值或占位符
    _v = _get(values, "Spark efficiency table, f_m_sa")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Spark retard from optimal, f_del_sa_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Spark retard from optimal, f_del_sa_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 0.75 1.5 2.25 3 3.75 4.5 5.25 6 6.75 7.5 8.25 9 9.75 10.5 11.25 12 12.75 13.5 14.25 15 15.75 16.5 17.25 18 18.75 19.5 20.25 21 21.75 22.5 23.25 24 24.75 25.5 26.25 27 27.75 28.5 29.25 30 30.75 31.5 32.25 33 33.75 34.5 35.25 36 36.75 37.5 38.25 39 39.75 40.5 41.25 42 42.75 43.5 44.25 45 45.75 46.5 47.25 48]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Lambda efficiency, f_m_lam：要填值或数据，取实例值或占位符
    _v = _get(values, "Lambda efficiency, f_m_lam")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Lambda breakpoints, f_m_lam_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Lambda breakpoints, f_m_lam_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.65 0.7 0.75 0.8 0.85 0.9 0.95 1 1.05 1.1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Exhaust temperature table, f_t_exh：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust temperature table, f_t_exh")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Load breakpoints, f_t_exh_l_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_t_exh_l_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_t_exh_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_t_exh_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Exhaust gas specific heat at constant pressure, cp_exh：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust gas specific heat at constant pressure, cp_exh")
    if _v in (None, ''):
        parts.append("Specific heat = 1005")
    else:
        parts.append("Specific heat = " + _one(_v))
    # CO2 mass fraction table, f_CO2_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "CO2 mass fraction table, f_CO2_frac")
    if _v not in (None, ''):
        parts.append("Carbon dioxide (CO 2 ) emission lookup table array = " + _one(_v))
    # CO mass fraction table, f_CO_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "CO mass fraction table, f_CO_frac")
    if _v not in (None, ''):
        parts.append("Carbon monoxide (CO) emission lookup table array = " + _one(_v))
    # HC mass fraction table, f_HC_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "HC mass fraction table, f_HC_frac")
    if _v not in (None, ''):
        parts.append("Hydrocarbon (HC) emission lookup table array = " + _one(_v))
    # NOx mass fraction table, f_NOx_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "NOx mass fraction table, f_NOx_frac")
    if _v not in (None, ''):
        parts.append("Nitric oxide and nitrogen dioxide (NOx) emission lookup table array = " + _one(_v))
    # PM mass fraction table, f_PM_frac：要填值或数据，取实例值或占位符
    _v = _get(values, "PM mass fraction table, f_PM_frac")
    if _v not in (None, ''):
        parts.append("Particulate matter (PM) emission lookup table array = " + _one(_v))
    # Engine speed breakpoints, f_exhfrac_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine speed breakpoints, f_exhfrac_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Engine torque breakpoints, f_exhfrac_trq_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine torque breakpoints, f_exhfrac_trq_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Injector slope, Sinj：要填值或数据，取实例值或占位符
    _v = _get(values, "Injector slope, Sinj")
    if _v in (None, ''):
        parts.append("Slope = 6.45161290322581")
    else:
        parts.append("Slope = " + _one(_v))
    # Stoichiometric air-fuel ratio, afr_stoich：要填值或数据，取实例值或占位符
    _v = _get(values, "Stoichiometric air-fuel ratio, afr_stoich")
    if _v in (None, ''):
        parts.append("Air-fuel ratio = 14.6")
    else:
        parts.append("Air-fuel ratio = " + _one(_v))
    # Fuel lower heating value, fuel_lhv：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel lower heating value, fuel_lhv")
    if _v in (None, ''):
        parts.append("Heating value = 46e6")
    else:
        parts.append("Heating value = " + _one(_v))
    # Fuel specific gravity, fuel_sg：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel specific gravity, fuel_sg")
    if _v in (None, ''):
        parts.append("Specific gravity = 0.745")
    else:
        parts.append("Specific gravity = " + _one(_v))

