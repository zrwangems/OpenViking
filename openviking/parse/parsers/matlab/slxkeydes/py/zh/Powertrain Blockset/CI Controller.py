# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Combustion Engine Controllers/CI_Controller.md
"""块描述：CI Controller（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CI Controller"
TITLE = "CI Controller"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Controllers/CI_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "包括空气质量流量、扭矩和 EGR 估计的压燃式控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CI Controller 模块实现压缩点火 (CI) 控制器，并估计空气质量流量、扭矩、废气再循环 (EGR) 流量、排气背压和排气温度。您可以将 CI Controller 模块用于发动机控制设计，或用于性能、燃油经济性和排放权衡研究。核心发动机模块需要使用 CI Controller 模块输出的指令。 该模块使用指令扭矩和测量发动机转速来确定以下开环执行器指令： 喷油器脉宽、燃油喷射正时、可变几何涡轮增压器 (VGT) 齿条位置、EGR 阀面积百分比。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("TrqCmd", "input", "指令发动机扭矩 scalar"),
    ("EngSpd", "input", "测量发动机转速 scalar"),
    ("Map", "input", "测量进气歧管绝对压力 scalar"),
    ("Mat", "input", "测量进气歧管绝对温度 scalar"),
    ("AmbPrs", "input", "环境压力 scalar"),
    ("EgrVlvAreaPct", "input", "EGR 阀面积百分比 scalar"),
    ("VgtPos", "input", "VGT 转速 scalar"),
    ("VgtSpd", "input", "VGT 转速 scalar"),
    ("Ect", "input", "发动机冷却温度 scalar"),
    ("IgSw", "input", "点火开关 Boolean"),
    ("ESSEnable", "input", "发动机停止-启动启用 Boolean"),
    ("Info", "output", "总线信号 bus"),
    ("InjPw", "output", "喷油器脉宽 scalar"),
    ("FuelMainSoi", "output", "燃油主喷油正时 scalar"),
    ("TurbRackPosCmd", "output", "齿条位置 scalar"),
    ("EgrVlvAreaPctCmd", "output", "进气凸轮相位器角度指令 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("EGR valve area percent, f_egrcmd", "EGR valve area percent, f_egrcmd", "查找表 array", "value", None),
    ("Commanded torque breakpoints, f_egr_tq_bpt", "Commanded torque breakpoints, f_egr_tq_bpt", "断点", "value", "[10 26.43 42.86 59.29 75.71 92.14 108.6 125 141.4 157.9 174.3 190.7 207.1 223.6 240]"),
    ("Speed breakpoints, f_egr_n_bpt", "Speed breakpoints, f_egr_n_bpt", "断点", "value", "[1000 1411 1821 2232 2643 3054 3464 3875 4286 4696 5107 5518 5929 6339 6750]"),
    ("VGT rack position table, f_rpcmd", "VGT rack position table, f_rpcmd", "查找表 array", "value", None),
    ("Commanded torque breakpoints, f_rp_tq_bpt", "Commanded torque breakpoints, f_rp_tq_bpt", "断点", "value", "[10 26.43 42.86 59.29 75.71 92.14 108.6 125 141.4 157.9 174.3 190.7 207.1 223.6 240]"),
    ("Speed breakpoints, f_rp_n_bpt", "Speed breakpoints, f_rp_n_bpt", "断点", "value", "[1000 1411 1821 2232 2643 3054 3464 3875 4286 4696 5107 5518 5929 6339 6750]"),
    ("Injector slope, Sinj", "Injector slope, Sinj", "斜率", "value", "6.452"),
    ("Stoichiometric air-fuel ratio, afr_stoich", "Stoichiometric air-fuel ratio, afr_stoich", "比值", "value", "14.6"),
    ("Fuel lower heating value, fuel_lhv", "Fuel lower heating value, fuel_lhv", "热量", "value", "42e6"),
    ("Fuel mass per injection table, f_fcmd_tot", "Fuel mass per injection table, f_fcmd_tot", "查找表 array", "value", None),
    ("Fuel main injection timing table, f_main_soi", "Fuel main injection timing table, f_main_soi", "查找表 array", "value", None),
    ("Fuel main injection timing fuel breakpoints, f_main_soi_f_bpt", "Fuel main injection timing fuel breakpoints, f_main_soi_f_bpt", "断点 vector", "value", None),
    ("Fuel main injection timing speed breakpoints, f_main_soi_n_bpt", "Fuel main injection timing speed breakpoints, f_main_soi_n_bpt", "断点", "value", "[1000,1410.71428571429,1821.42857142857,2232.14285714286,2642.85714285714,3053.57142857143,3464.28571428571,3875,4285.71428571429,4696.42857142857,5107.14285714286,5517.85714285714,5928.57142857143,6339.28571428572,6750]"),
    ("Commanded torque breakpoints, f_f_tot_tq_bpt", "Commanded torque breakpoints, f_f_tot_tq_bpt", "断点", "value", "[0 10 26.43 42.86 59.29 75.71 92.14 108.6 125 141.4 157.9 174.3 190.7 207.1 223.6 240]"),
    ("Speed breakpoints, f_f_tot_n_bpt", "Speed breakpoints, f_f_tot_n_bpt", "断点", "value", "[1000 1411 1821 2232 2643 3054 3464 3875 4286 4696 5107 5518 5929 6339 6750]"),
    ("Base idle speed, N_idle", "Base idle speed, N_idle", "速度", "value", "750"),
    ("Enable torque command limit, Trq_idlecmd_enable", "Enable torque command limit, Trq_idlecmd_enable", "转矩", "value", "1"),
    ("Maximum torque command, Trq_idlecmd_max", "Maximum torque command, Trq_idlecmd_max", "转矩", "value", "50"),
    ("Proportional gain, Kp_idle", "Proportional gain, Kp_idle", "PI 控制器", "value", "Controller 0.05"),
    ("Integral gain, Ki_idle", "Integral gain, Ki_idle", "PI 控制器", "value", "Controller 0.2"),
    ("Rev-limiter speed threshold, EngRevLim", "Rev-limiter speed threshold, EngRevLim", "发动机转速限制", "value", "6000"),
    ("Enable Engine Stop-Start", "Enable Engine Stop-Start", "选择以启用发动机起停逻辑", "toggle", "off"),
    ("External Enable Port", "External Enable Port", "创建输入端口", "toggle", "off"),
    ("Engine stop time, EngStopTime", "Engine stop time, EngStopTime", "发动机停止时间", "value", "5"),
    ("Catalyst light off time, CatLightOffTime", "Catalyst light off time, CatLightOffTime", "催化剂起燃时间", "value", "0"),
    ("Sample time, Ts", "Sample time, Ts", "采样时间", "value", "0.01"),
    ("Number of cylinders, NCyl", "Number of cylinders, NCyl", "发动机气缸数", "value", "4"),
    ("Crank revolutions per power stroke, Cps", "Crank revolutions per power stroke, Cps", "每冲程转数", "value", "2"),
    ("Total displaced volume, Vd", "Total displaced volume, Vd", "体积", "value", "0.0015"),
    ("Ideal gas constant air, Rair", "Ideal gas constant air, Rair", "常量", "value", "287"),
    ("Air standard pressure, Pstd", "Air standard pressure, Pstd", "压力", "value", "101325"),
    ("Air standard temperature, Tstd", "Air standard temperature, Tstd", "温度", "value", "293.15"),
    ("Speed density volumetric efficiency, f_nv", "Speed density volumetric efficiency, f_nv", "查找表 array", "value", None),
    ("Speed density intake manifold pressure breakpoints, f_nv_prs_bpt", "Speed density intake manifold pressure breakpoints, f_nv_prs_bpt", "断点", "value", "[95 100.3 105.7 111 116.4 121.7 127.1 132.4 137.8 143.1 148.4 153.8 159.1 164.5 169.8 175.2 180.5 185.9 191.2 196.6 201.9 207.2 212.6 217.9 223.3 228.6 234 239.3 244.7 250]"),
    ("Speed density engine speed breakpoints, f_nv_n_bpt", "Speed density engine speed breakpoints, f_nv_n_bpt", "断点", "value", "[750 956.9 1164 1371 1578 1784 1991 2198 2405 2612 2819 3026 3233 3440 3647 3853 4060 4267 4474 4681 4888 5095 5302 5509 5716 5922 6129 6336 6543 6750]"),
    ("EGR valve standard flow calibration, f_egr_stdflow", "EGR valve standard flow calibration, f_egr_stdflow", "查找表 array", "value", None),
    ("EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt", "EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt", "断点 vector", "value", None),
    ("EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt", "EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt", "断点 vector", "value", None),
    ("Turbocharger pressure ratio, f_turbo_pr", "Turbocharger pressure ratio, f_turbo_pr", "查找表 array", "value", None),
    ("Turbocharger pressure ratio standard flow breakpoints, f_turbo_pr_stdflow_bpt", "Turbocharger pressure ratio standard flow breakpoints, f_turbo_pr_stdflow_bpt", "断点 vector", "value", None),
    ("Turbocharger pressure ratio corrected speed breakpoints, f_turbo_pr_corrspd_bpt", "Turbocharger pressure ratio corrected speed breakpoints, f_turbo_pr_corrspd_bpt", "断点 vector", "value", None),
    ("Turbocharger pressure ratio VGT position correction, f_turbo_pr_vgtposcorr", "Turbocharger pressure ratio VGT position correction, f_turbo_pr_vgtposcorr", "查找表 array", "value", None),
    ("Turbocharger pressure ratio VGT position correction breakpoints, f_turbo_pr_vgtposcorr_bpt", "Turbocharger pressure ratio VGT position correction breakpoints, f_turbo_pr_vgtposcorr_bpt", "断点 vector", "value", None),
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
    ("Exhaust gas specific heat at constant pressure, cp_exh", "Exhaust gas specific heat at constant pressure, cp_exh", "比热", "value", "1005"),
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
    # EGR valve area percent, f_egrcmd：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve area percent, f_egrcmd")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Commanded torque breakpoints, f_egr_tq_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Commanded torque breakpoints, f_egr_tq_bpt")
    if _v in (None, ''):
        parts.append("断点 = [10 26.43 42.86 59.29 75.71 92.14 108.6 125 141.4 157.9 174.3 190.7 207.1 223.6 240]")
    else:
        parts.append("断点 = " + _one(_v))
    # Speed breakpoints, f_egr_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_egr_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1000 1411 1821 2232 2643 3054 3464 3875 4286 4696 5107 5518 5929 6339 6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # VGT rack position table, f_rpcmd：要填值或数据，取实例值或占位符
    _v = _get(values, "VGT rack position table, f_rpcmd")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Commanded torque breakpoints, f_rp_tq_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Commanded torque breakpoints, f_rp_tq_bpt")
    if _v in (None, ''):
        parts.append("断点 = [10 26.43 42.86 59.29 75.71 92.14 108.6 125 141.4 157.9 174.3 190.7 207.1 223.6 240]")
    else:
        parts.append("断点 = " + _one(_v))
    # Speed breakpoints, f_rp_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_rp_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1000 1411 1821 2232 2643 3054 3464 3875 4286 4696 5107 5518 5929 6339 6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # Injector slope, Sinj：要填值或数据，取实例值或占位符
    _v = _get(values, "Injector slope, Sinj")
    if _v in (None, ''):
        parts.append("斜率 = 6.452")
    else:
        parts.append("斜率 = " + _one(_v))
    # Stoichiometric air-fuel ratio, afr_stoich：要填值或数据，取实例值或占位符
    _v = _get(values, "Stoichiometric air-fuel ratio, afr_stoich")
    if _v in (None, ''):
        parts.append("比值 = 14.6")
    else:
        parts.append("比值 = " + _one(_v))
    # Fuel lower heating value, fuel_lhv：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel lower heating value, fuel_lhv")
    if _v in (None, ''):
        parts.append("热量 = 42e6")
    else:
        parts.append("热量 = " + _one(_v))
    # Fuel mass per injection table, f_fcmd_tot：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel mass per injection table, f_fcmd_tot")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Fuel main injection timing table, f_main_soi：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel main injection timing table, f_main_soi")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Fuel main injection timing fuel breakpoints, f_main_soi_f_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel main injection timing fuel breakpoints, f_main_soi_f_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Fuel main injection timing speed breakpoints, f_main_soi_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel main injection timing speed breakpoints, f_main_soi_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1000,1410.71428571429,1821.42857142857,2232.14285714286,2642.85714285714,3053.57142857143,3464.28571428571,3875,4285.71428571429,4696.42857142857,5107.14285714286,5517.85714285714,5928.57142857143,6339.28571428572,6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # Commanded torque breakpoints, f_f_tot_tq_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Commanded torque breakpoints, f_f_tot_tq_bpt")
    if _v in (None, ''):
        parts.append("断点 = [0 10 26.43 42.86 59.29 75.71 92.14 108.6 125 141.4 157.9 174.3 190.7 207.1 223.6 240]")
    else:
        parts.append("断点 = " + _one(_v))
    # Speed breakpoints, f_f_tot_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_f_tot_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [1000 1411 1821 2232 2643 3054 3464 3875 4286 4696 5107 5518 5929 6339 6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # Base idle speed, N_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Base idle speed, N_idle")
    if _v in (None, ''):
        parts.append("速度 = 750")
    else:
        parts.append("速度 = " + _one(_v))
    # Enable torque command limit, Trq_idlecmd_enable：要填值或数据，取实例值或占位符
    _v = _get(values, "Enable torque command limit, Trq_idlecmd_enable")
    if _v in (None, ''):
        parts.append("转矩 = 1")
    else:
        parts.append("转矩 = " + _one(_v))
    # Maximum torque command, Trq_idlecmd_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque command, Trq_idlecmd_max")
    if _v in (None, ''):
        parts.append("转矩 = 50")
    else:
        parts.append("转矩 = " + _one(_v))
    # Proportional gain, Kp_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, Kp_idle")
    if _v in (None, ''):
        parts.append("PI 控制器 = 0.05")
    else:
        parts.append("PI 控制器 = " + _one(_v))
    # Integral gain, Ki_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, Ki_idle")
    if _v in (None, ''):
        parts.append("PI 控制器 = 0.2")
    else:
        parts.append("PI 控制器 = " + _one(_v))
    # Rev-limiter speed threshold, EngRevLim：要填值或数据，取实例值或占位符
    _v = _get(values, "Rev-limiter speed threshold, EngRevLim")
    if _v in (None, ''):
        parts.append("发动机转速限制 = 6000")
    else:
        parts.append("发动机转速限制 = " + _one(_v))
    # Enable Engine Stop-Start：开关量，if/else 分支
    _v = _get(values, "Enable Engine Stop-Start")
    if _v is None:
        parts.append("选择以启用发动机起停逻辑 = 关")
    elif _on(_v):
        parts.append("选择以启用发动机起停逻辑 = 开")
    else:
        parts.append("选择以启用发动机起停逻辑 = 关")
    # External Enable Port：开关量，if/else 分支
    _v = _get(values, "External Enable Port")
    if _v is None:
        parts.append("创建输入端口 = 关")
    elif _on(_v):
        parts.append("创建输入端口 = 开")
    else:
        parts.append("创建输入端口 = 关")
    # Engine stop time, EngStopTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine stop time, EngStopTime")
    if _v in (None, ''):
        parts.append("发动机停止时间 = 5")
    else:
        parts.append("发动机停止时间 = " + _one(_v))
    # Catalyst light off time, CatLightOffTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Catalyst light off time, CatLightOffTime")
    if _v in (None, ''):
        parts.append("催化剂起燃时间 = 0")
    else:
        parts.append("催化剂起燃时间 = " + _one(_v))
    # Sample time, Ts：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time, Ts")
    if _v in (None, ''):
        parts.append("采样时间 = 0.01")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Number of cylinders, NCyl：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cylinders, NCyl")
    if _v in (None, ''):
        parts.append("发动机气缸数 = 4")
    else:
        parts.append("发动机气缸数 = " + _one(_v))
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
    # Speed density volumetric efficiency, f_nv：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed density volumetric efficiency, f_nv")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Speed density intake manifold pressure breakpoints, f_nv_prs_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed density intake manifold pressure breakpoints, f_nv_prs_bpt")
    if _v in (None, ''):
        parts.append("断点 = [95 100.3 105.7 111 116.4 121.7 127.1 132.4 137.8 143.1 148.4 153.8 159.1 164.5 169.8 175.2 180.5 185.9 191.2 196.6 201.9 207.2 212.6 217.9 223.3 228.6 234 239.3 244.7 250]")
    else:
        parts.append("断点 = " + _one(_v))
    # Speed density engine speed breakpoints, f_nv_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed density engine speed breakpoints, f_nv_n_bpt")
    if _v in (None, ''):
        parts.append("断点 = [750 956.9 1164 1371 1578 1784 1991 2198 2405 2612 2819 3026 3233 3440 3647 3853 4060 4267 4474 4681 4888 5095 5302 5509 5716 5922 6129 6336 6543 6750]")
    else:
        parts.append("断点 = " + _one(_v))
    # EGR valve standard flow calibration, f_egr_stdflow：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve standard flow calibration, f_egr_stdflow")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Turbocharger pressure ratio, f_turbo_pr：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbocharger pressure ratio, f_turbo_pr")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Turbocharger pressure ratio standard flow breakpoints, f_turbo_pr_stdflow_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbocharger pressure ratio standard flow breakpoints, f_turbo_pr_stdflow_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Turbocharger pressure ratio corrected speed breakpoints, f_turbo_pr_corrspd_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbocharger pressure ratio corrected speed breakpoints, f_turbo_pr_corrspd_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Turbocharger pressure ratio VGT position correction, f_turbo_pr_vgtposcorr：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbocharger pressure ratio VGT position correction, f_turbo_pr_vgtposcorr")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Turbocharger pressure ratio VGT position correction breakpoints, f_turbo_pr_vgtposcorr_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbocharger pressure ratio VGT position correction breakpoints, f_turbo_pr_vgtposcorr_bpt")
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
    # Exhaust gas specific heat at constant pressure, cp_exh：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust gas specific heat at constant pressure, cp_exh")
    if _v in (None, ''):
        parts.append("比热 = 1005")
    else:
        parts.append("比热 = " + _one(_v))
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

