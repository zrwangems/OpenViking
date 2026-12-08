# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Combustion Engine Controllers/SI_Controller.md
"""块描述：SI Controller（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SI Controller"
TITLE = "SI Controller"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Combustion Engine Controllers/SI_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Spark-ignition engine controller that uses the driver torque request"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SI Controller block implements a spark-ignition (SI) controller that uses the driver torque request to calculate the open-loop air, fuel, and spark actuator commands that are required to meet the driver demand."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("TrqCmd", "input", "Commanded engine torque scalar"),
    ("EngSpd", "input", "Measured engine speed scalar"),
    ("AmbPrs", "input", "Measured absolute ambient pressure scalar"),
    ("Map", "input", "Measured intake manifold absolute pressure scalar"),
    ("Mat", "input", "Measured intake manifold absolute temperature scalar"),
    ("IntkCamPhase", "input", "Intake cam phaser angle scalar"),
    ("ExhCamPhase", "input", "Exhaust cam phaser angle scalar"),
    ("Iat", "input", "Intake air temperature scalar"),
    ("Ect", "input", "Engine cooling temperature scalar"),
    ("EgrVlvInTemp", "input", "EGR valve inlet temperature scalar"),
    ("EgrVlvAreaPct", "input", "EGR valve area percent scalar"),
    ("EgrVlvDeltaPrs", "input", "EGR valve delta pressure scalar"),
    ("O2VoltSen", "input", "Oxygen sensor voltage scalar"),
    ("LambdaCmd", "input", "Commanded AFR, lambda scalar"),
    ("IgSw", "input", "Ignition switch Boolean"),
    ("ESSEnable", "input", "Engine Stop-Start Enable Boolean"),
    ("Info", "output", "Bus signal bus"),
    ("ThrPosPctCmd", "output", "Throttle area percent command scalar"),
    ("WgAreaPctCmd", "output", "Wastegate area percent command scalar"),
    ("InjPw", "output", "Fuel injector pulse-width scalar"),
    ("SpkAdv", "output", "Spark advance scalar"),
    ("IntkCamPhaseCmd", "output", "Intake cam phaser angle command scalar"),
    ("ExhCamPhaseCmd", "output", "Exhaust cam phaser angle command scalar"),
    ("EgrVlvAreaPctCmd", "output", "EGR valve area percent command scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Air mass flow estimation model", "Air mass flow estimation model", "Select air mass flow estimation model Dual Variable Cam", "choice", "Phasing"),
    ("Torque estimation model", "Torque estimation model", "Select torque estimation model Torque", "value", None),
    ("Engine commanded load table, f_lcmd", "Engine commanded load table, f_lcmd", "Lookup table array", "value", None),
    ("Torque command breakpoints, f_lcmd_tq_bpt", "Torque command breakpoints, f_lcmd_tq_bpt", "Breakpoints", "value", "[15 26.43 37.86 49.29 60.71 72.14 83.57 95 106.4 117.9 129.3 140.7 152.1 163.6 175]"),
    ("Speed breakpoints, f_lcmd_n_bpt", "Speed breakpoints, f_lcmd_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Throttle area percent, f_tap", "Throttle area percent, f_tap", "Lookup table, % array", "value", None),
    ("Throttle area percent load breakpoints, f_tap_ld_bpt", "Throttle area percent load breakpoints, f_tap_ld_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Throttle area percent speed breakpoints, f_tap_n_bpt", "Throttle area percent speed breakpoints, f_tap_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Throttle area percent to position percent table, f_tpp", "Throttle area percent to position percent table, f_tpp", "Lookup table", "value", "[0 100]"),
    ("Throttle area percent to position percent area breakpoints, f_tpp_tap_bpt", "Throttle area percent to position percent area breakpoints, f_tpp_tap_bpt", "Breakpoints", "value", "[0 100]"),
    ("Wastegate area percent, f_wap", "Wastegate area percent, f_wap", "Lookup table, % array", "value", None),
    ("Load breakpoints, f_wap_ld_bpt", "Load breakpoints, f_wap_ld_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Speed breakpoints, f_wap_n_bpt", "Speed breakpoints, f_wap_n_bpt", "Breakpoints, rpm", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Intake cam phaser angle, f_icp", "Intake cam phaser angle, f_icp", "Lookup table array", "value", None),
    ("Exhaust cam phaser angle, f_ecp", "Exhaust cam phaser angle, f_ecp", "Lookup table array", "value", None),
    ("Load breakpoints, f_cp_ld_bpt", "Load breakpoints, f_cp_ld_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Speed breakpoints, f_cp_n_bpt", "Speed breakpoints, f_cp_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Commanded EGR percent, f_egrpct_cmd", "Commanded EGR percent, f_egrpct_cmd", "Lookup table array", "value", None),
    ("Load breakpoints, f_egrpct_ld_bpt", "Load breakpoints, f_egrpct_ld_bpt", "Breakpoints", "value", "[0 0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Speed breakpoints, f_egrpct_n_bpt", "Speed breakpoints, f_egrpct_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("EGR valve area percent, f_egr_areapct_cmd", "EGR valve area percent, f_egr_areapct_cmd", "Lookup table array", "value", None),
    ("Open EGR valve standard flow, f_egr_max_stdflow", "Open EGR valve standard flow, f_egr_max_stdflow", "Breakpoints", "value", "[74.87 74.87 74.74 74.39 73.81 72.98 71.91 70.58 68.97 67.06 64.84 62.25 59.27 55.81 51.79 47.07 36.33 24.22 12.11 0]"),
    ("Normalized EGR valve standard flow breakpoints, f_egr_areapct_nrmlzdflow_bpt", "Normalized EGR valve standard flow breakpoints, f_egr_areapct_nrmlzdflow_bpt", "Breakpoints", "value", "[0 0.03448 0.06897 0.1034 0.1379 0.1724 0.2069 0.2414 0.2759 0.3103 0.3448 0.3793 0.4138 0.4483 0.4828 0.5172 0.5517 0.5862 0.6207 0.6552 0.6897 0.7241 0.7586 0.7931 0.8276 0.8621 0.8966 0.931 0.9655 1]"),
    ("EGR valve pressure ratio breakpoints, f_egr_areapct_pr_bpt", "EGR valve pressure ratio breakpoints, f_egr_areapct_pr_bpt", "Breakpoints vector", "value", None),
    ("Injector slope, Sinj", "Injector slope, Sinj", "Slope", "value", "6.452"),
    ("Stoichiometric air-fuel ratio, afr_stoich", "Stoichiometric air-fuel ratio, afr_stoich", "Ratio", "value", "14.6"),
    ("Relative air-fuel ratio lambda, f_lamcmd", "Relative air-fuel ratio lambda, f_lamcmd", "Air-fuel-ratio (AFR) lookup table array", "value", None),
    ("Load breakpoints, f_lamcmd_ld_bpt", "Load breakpoints, f_lamcmd_ld_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Speed breakpoints, f_lamcmd_n_bpt", "Speed breakpoints, f_lamcmd_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Engine startup lambda enrichment delta vs coolant temperature, f_startup_lambda_delta", "Engine startup lambda enrichment delta vs coolant temperature, f_startup_lambda_delta", "Lookup table", "value", "[0.5 0.3 0.2 0]"),
    ("Engine startup lambda enrichment delta time constant vs coolant temperature, f_startup_lambda_delta_timecnst", "Engine startup lambda enrichment delta time constant vs coolant temperature, f_startup_lambda_delta_timecnst", "Lambda time constant", "value", "[90 40 12 0]"),
    ("Engine startup coolant temperature breakpoints, f_startup_ect_bpt", "Engine startup coolant temperature breakpoints, f_startup_ect_bpt", "Breakpoints", "value", "[-40 0 20 50]"),
    ("Closed-loop feedback", "Closed-loop feedback", "Minimize commanded AFR error", "toggle", "off"),
    ("Dither", "Dither", "Model catalytic conversion efficiency", "toggle", "off"),
    ("Closed-loop fuel proportional gain, ClsdLpFuelPGain", "Closed-loop fuel proportional gain, ClsdLpFuelPGain", "Proportional gain", "value", "0.005"),
    ("Closed-loop fuel integral gain, ClsdLpFuelIGain", "Closed-loop fuel integral gain, ClsdLpFuelIGain", "Integral gain", "value", "0.05"),
    ("Closed-loop fuel integrator limit, ClsdLpFuelIntgLmt", "Closed-loop fuel integrator limit, ClsdLpFuelIntgLmt", "Integrator limit", "value", "0.2"),
    ("Lambda dither amplitude, LambdaDitherAmp", "Lambda dither amplitude, LambdaDitherAmp", "Amplitude", "value", "0.03"),
    ("Lambda dither frequency, LambdaDitherFrq", "Lambda dither frequency, LambdaDitherFrq", "Frequency", "value", "0.75"),
    ("Oxygen sensor stoichiometric reset voltage, O2ResetStoichVoltSen", "Oxygen sensor stoichiometric reset voltage, O2ResetStoichVoltSen", "Closed-loop", "value", "AFR control 2500"),
    ("Oxygen sensor minimum voltage reset, O2ResetMinVoltSen", "Oxygen sensor minimum voltage reset, O2ResetMinVoltSen", "Closed-loop", "value", "AFR control 0"),
    ("Oxygen sensor maximum voltage reset, O2ResetMaxVoltSen", "Oxygen sensor maximum voltage reset, O2ResetMaxVoltSen", "Closed-loop", "value", "AFR control 5000"),
    ("Oxygen sensor voltage learn update period, O2LearnUpdatePerSen", "Oxygen sensor voltage learn update period, O2LearnUpdatePerSen", "Closed-loop", "value", "AFR control 4"),
    ("Oxygen sensor voltage amplitude minimum, O2AmpMinVoltSen", "Oxygen sensor voltage amplitude minimum, O2AmpMinVoltSen", "Closed-loop", "value", "AFR control 250"),
    ("Oxygen sensor ready voltage, O2ReadyVoltSen", "Oxygen sensor ready voltage, O2ReadyVoltSen", "Closed-loop", "value", "AFR control 1150"),
    ("Oxygen sensor not ready voltage, O2NotReadyVoltSen", "Oxygen sensor not ready voltage, O2NotReadyVoltSen", "Closed-loop", "value", "AFR control 1950"),
    ("Spark advance table, f_sa", "Spark advance table, f_sa", "Lookup table array", "value", None),
    ("Load breakpoints, f_sa_ld_bpt", "Load breakpoints, f_sa_ld_bpt", "Breakpoints", "value", "[0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]"),
    ("Speed breakpoints, f_sa_n_bpt", "Speed breakpoints, f_sa_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Target idle speed, N_idle", "Target idle speed, N_idle", "Speed", "value", "750"),
    ("Enable torque command limit, Trq_idlecmd_enable", "Enable torque command limit, Trq_idlecmd_enable", "Torque", "value", "1"),
    ("Maximum torque command, Trq_idlecmd_max", "Maximum torque command, Trq_idlecmd_max", "Torque", "value", "50"),
    ("Proportional gain, Kp_idle", "Proportional gain, Kp_idle", "PI", "value", "Controller 0.05"),
    ("Integral gain, Ki_idle", "Integral gain, Ki_idle", "PI", "value", "Controller 0.2"),
    ("Rev-limiter speed threshold, EngRevLim", "Rev-limiter speed threshold, EngRevLim", "Engine speed limit", "value", "6000"),
    ("Engine cranking speed, CrankSpeed", "Engine cranking speed, CrankSpeed", "Engine speed", "value", "150"),
    ("Enable Engine Stop-Start", "Enable Engine Stop-Start", "Select to enable the engine stop-start logic", "toggle", "off"),
    ("External Enable Port", "External Enable Port", "Create input port", "toggle", "off"),
    ("Engine stop time, EngStopTime", "Engine stop time, EngStopTime", "Engine stop time", "value", "5"),
    ("Catalyst light off time, CatLightOffTime", "Catalyst light off time, CatLightOffTime", "Catalyst light off time", "value", "0"),
    ("Sample time, Ts", "Sample time, Ts", "Sample time", "value", "0.01"),
    ("Number of cylinders, NCyl", "Number of cylinders, NCyl", "Engine cylinders", "value", "4"),
    ("Crank revolutions per power stroke, Cps", "Crank revolutions per power stroke, Cps", "Revolutions per stroke", "value", "2"),
    ("Total displaced volume, Vd", "Total displaced volume, Vd", "Volume", "value", "0.0015"),
    ("Ideal gas constant air, Rair", "Ideal gas constant air, Rair", "Constant", "value", "287"),
    ("Air standard pressure, Pstd", "Air standard pressure, Pstd", "Pressure", "value", "101325"),
    ("Air standard temperature, Tstd", "Air standard temperature, Tstd", "Temperature", "value", "293.15"),
    ("Speed-density volumetric efficiency, f_nv", "Speed-density volumetric efficiency, f_nv", "Lookup table array", "value", None),
    ("Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt", "Speed-density intake manifold pressure breakpoints, f_nv_prs_bpt", "Breakpoints", "value", "[31 40.64 50.29 59.93 69.57 79.21 88.86 98.5 108.1 117.8 127.4 137.1 146.7 156.4 166]"),
    ("Speed-density engine speed breakpoints, f_nv_n_bpt", "Speed-density engine speed breakpoints, f_nv_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
    ("Cylinder volume at intake valve close table, f_vivc", "Cylinder volume at intake valve close table, f_vivc", "2-D lookup table array", "value", None),
    ("Engine speed breakpoints, f_tm_corr_n_bpt", "Engine speed breakpoints, f_tm_corr_n_bpt", "Breakpoints", "value", "[750 973.7 1197 1421 1645 1868 2092 2316 2539 2763 2987 3211 3434 3658 3882 4105 4329 4553 4776 5000]"),
    ("Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt", "Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt", "Breakpoints", "value", "[0 2.632 5.263 7.895 10.53 13.16 15.79 18.42 21.05 23.68 26.32 28.95 31.58 34.21 36.84 39.47 42.11 44.74 47.37 50]"),
    ("Cylinder trapped mass correction factor, f_tm_corr", "Cylinder trapped mass correction factor, f_tm_corr", "Lookup table array", "value", None),
    ("Normalized density breakpoints, f_tm_corr_nd_bpt", "Normalized density breakpoints, f_tm_corr_nd_bpt", "Breakpoints", "value", "[0.3 0.3895 0.4789 0.5684 0.6579 0.7474 0.8368 0.9263 1.016 1.105 1.195 1.284 1.374 1.463 1.553 1.642 1.732 1.821 1.911 2]"),
    ("Intake mass flow, f_mdot_intk", "Intake mass flow, f_mdot_intk", "Lookup table array", "value", None),
    ("Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt", "Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt", "Breakpoints", "value", "[0 2.632 5.263 7.895 10.53 13.16 15.79 18.42 21.05 23.68 26.32 28.95 31.58 34.21 36.84 39.47 42.11 44.74 47.37 50]"),
    ("Trapped mass flow breakpoints, f_mdot_trpd_bpt", "Trapped mass flow breakpoints, f_mdot_trpd_bpt", "Breakpoints", "value", "[0 5.79 11.58 17.37 23.16 28.95 34.74 40.53 46.32 52.11 57.89 63.68 69.47 75.26 81.05 86.84 92.63 98.42 104.2 110]"),
    ("Air mass flow correction factor, f_mdot_air_corr", "Air mass flow correction factor, f_mdot_air_corr", "Lookup table array", "value", None),
    ("Engine load breakpoints for air mass flow correction, f_mdot_air_corr_ld_bpt", "Engine load breakpoints for air mass flow correction, f_mdot_air_corr_ld_bpt", "Breakpoints vector", "value", None),
    ("Engine speed breakpoints for air mass flow correction, f_mdot_air_n_bpt", "Engine speed breakpoints for air mass flow correction, f_mdot_air_n_bpt", "Breakpoints", "value", "[750 973.7 1197 1421 1645 1868 2092 2316 2539 2763 2987 3211 3434 3658 3882 4105 4329 4553 4776 5000]"),
    ("EGR flow time constant, tau_egr", "EGR flow time constant, tau_egr", "Constant", "value", "0.2"),
    ("Intake system pressure ratio table, f_intksys_stdflow_pr", "Intake system pressure ratio table, f_intksys_stdflow_pr", "Table array", "value", None),
    ("Standard mass flow rate breakpoints for intake pressure ratio, f_intksys_stdflow_bpt", "Standard mass flow rate breakpoints for intake pressure ratio, f_intksys_stdflow_bpt", "Breakpoints", "value", "[0 29.67 59.34 89.01 117.8 144.1 155.7 166 175.2 183.3 190.7 197 202.7 207.7 212.2 216.1 219.4 222.2 224.5 226.4]"),
    ("EGR valve standard mass flow rate, f_egr_stdflow", "EGR valve standard mass flow rate, f_egr_stdflow", "Table vector", "value", None),
    ("EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt", "EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt", "Breakpoints vector", "value", None),
    ("EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt", "EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt", "Breakpoints", "value", "[0;5;10;15;20;25;30;35;40;45;50;55;60;65;70;75;80;85;90;95;100]"),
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
    ("Speed breakpoints, f_t_exh_n_bpt", "Speed breakpoints, f_t_exh_n_bpt", "Breakpoints", "value", "[750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]"),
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
    # Air mass flow estimation model：选择量，按文档取值分支
    _v = _get(values, "Air mass flow estimation model")
    if _v is None:
        parts.append("Select air mass flow estimation model Dual Variable Cam = Phasing")
    elif _same(_v, "Phasing"):
        parts.append("Select air mass flow estimation model Dual Variable Cam = Phasing")
    elif _same(_v, "Simple Speed-Density"):
        parts.append("Select air mass flow estimation model Dual Variable Cam = Simple Speed-Density")
    else:
        parts.append("Select air mass flow estimation model Dual Variable Cam = " + _one(_v))
    # Torque estimation model：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque estimation model")
    if _v not in (None, ''):
        parts.append("Select torque estimation model Torque = " + _one(_v))
    # Engine commanded load table, f_lcmd：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine commanded load table, f_lcmd")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Torque command breakpoints, f_lcmd_tq_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque command breakpoints, f_lcmd_tq_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [15 26.43 37.86 49.29 60.71 72.14 83.57 95 106.4 117.9 129.3 140.7 152.1 163.6 175]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_lcmd_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_lcmd_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Throttle area percent, f_tap：要填值或数据，取实例值或占位符
    _v = _get(values, "Throttle area percent, f_tap")
    if _v not in (None, ''):
        parts.append("Lookup table, % array = " + _one(_v))
    # Throttle area percent load breakpoints, f_tap_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Throttle area percent load breakpoints, f_tap_ld_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Throttle area percent speed breakpoints, f_tap_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Throttle area percent speed breakpoints, f_tap_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Throttle area percent to position percent table, f_tpp：要填值或数据，取实例值或占位符
    _v = _get(values, "Throttle area percent to position percent table, f_tpp")
    if _v in (None, ''):
        parts.append("Lookup table = [0 100]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Throttle area percent to position percent area breakpoints, f_tpp_tap_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Throttle area percent to position percent area breakpoints, f_tpp_tap_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Wastegate area percent, f_wap：要填值或数据，取实例值或占位符
    _v = _get(values, "Wastegate area percent, f_wap")
    if _v not in (None, ''):
        parts.append("Lookup table, % array = " + _one(_v))
    # Load breakpoints, f_wap_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_wap_ld_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_wap_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_wap_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints, rpm = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints, rpm = " + _one(_v))
    # Intake cam phaser angle, f_icp：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake cam phaser angle, f_icp")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Exhaust cam phaser angle, f_ecp：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust cam phaser angle, f_ecp")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Load breakpoints, f_cp_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_cp_ld_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_cp_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_cp_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Commanded EGR percent, f_egrpct_cmd：要填值或数据，取实例值或占位符
    _v = _get(values, "Commanded EGR percent, f_egrpct_cmd")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Load breakpoints, f_egrpct_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_egrpct_ld_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_egrpct_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_egrpct_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # EGR valve area percent, f_egr_areapct_cmd：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve area percent, f_egr_areapct_cmd")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Open EGR valve standard flow, f_egr_max_stdflow：要填值或数据，取实例值或占位符
    _v = _get(values, "Open EGR valve standard flow, f_egr_max_stdflow")
    if _v in (None, ''):
        parts.append("Breakpoints = [74.87 74.87 74.74 74.39 73.81 72.98 71.91 70.58 68.97 67.06 64.84 62.25 59.27 55.81 51.79 47.07 36.33 24.22 12.11 0]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Normalized EGR valve standard flow breakpoints, f_egr_areapct_nrmlzdflow_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized EGR valve standard flow breakpoints, f_egr_areapct_nrmlzdflow_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 0.03448 0.06897 0.1034 0.1379 0.1724 0.2069 0.2414 0.2759 0.3103 0.3448 0.3793 0.4138 0.4483 0.4828 0.5172 0.5517 0.5862 0.6207 0.6552 0.6897 0.7241 0.7586 0.7931 0.8276 0.8621 0.8966 0.931 0.9655 1]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # EGR valve pressure ratio breakpoints, f_egr_areapct_pr_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve pressure ratio breakpoints, f_egr_areapct_pr_bpt")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # Injector slope, Sinj：要填值或数据，取实例值或占位符
    _v = _get(values, "Injector slope, Sinj")
    if _v in (None, ''):
        parts.append("Slope = 6.452")
    else:
        parts.append("Slope = " + _one(_v))
    # Stoichiometric air-fuel ratio, afr_stoich：要填值或数据，取实例值或占位符
    _v = _get(values, "Stoichiometric air-fuel ratio, afr_stoich")
    if _v in (None, ''):
        parts.append("Ratio = 14.6")
    else:
        parts.append("Ratio = " + _one(_v))
    # Relative air-fuel ratio lambda, f_lamcmd：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative air-fuel ratio lambda, f_lamcmd")
    if _v not in (None, ''):
        parts.append("Air-fuel-ratio (AFR) lookup table array = " + _one(_v))
    # Load breakpoints, f_lamcmd_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_lamcmd_ld_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_lamcmd_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_lamcmd_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Engine startup lambda enrichment delta vs coolant temperature, f_startup_lambda_delta：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine startup lambda enrichment delta vs coolant temperature, f_startup_lambda_delta")
    if _v in (None, ''):
        parts.append("Lookup table = [0.5 0.3 0.2 0]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Engine startup lambda enrichment delta time constant vs coolant temperature, f_startup_lambda_delta_timecnst：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine startup lambda enrichment delta time constant vs coolant temperature, f_startup_lambda_delta_timecnst")
    if _v in (None, ''):
        parts.append("Lambda time constant = [90 40 12 0]")
    else:
        parts.append("Lambda time constant = " + _one(_v))
    # Engine startup coolant temperature breakpoints, f_startup_ect_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine startup coolant temperature breakpoints, f_startup_ect_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [-40 0 20 50]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Closed-loop feedback：开关量，if/else 分支
    _v = _get(values, "Closed-loop feedback")
    if _v is None:
        parts.append("Minimize commanded AFR error = off")
    elif _on(_v):
        parts.append("Minimize commanded AFR error = on")
    else:
        parts.append("Minimize commanded AFR error = off")
    # Dither：开关量，if/else 分支
    _v = _get(values, "Dither")
    if _v is None:
        parts.append("Model catalytic conversion efficiency = off")
    elif _on(_v):
        parts.append("Model catalytic conversion efficiency = on")
    else:
        parts.append("Model catalytic conversion efficiency = off")
    # Closed-loop fuel proportional gain, ClsdLpFuelPGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed-loop fuel proportional gain, ClsdLpFuelPGain")
    if _v in (None, ''):
        parts.append("Proportional gain = 0.005")
    else:
        parts.append("Proportional gain = " + _one(_v))
    # Closed-loop fuel integral gain, ClsdLpFuelIGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed-loop fuel integral gain, ClsdLpFuelIGain")
    if _v in (None, ''):
        parts.append("Integral gain = 0.05")
    else:
        parts.append("Integral gain = " + _one(_v))
    # Closed-loop fuel integrator limit, ClsdLpFuelIntgLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed-loop fuel integrator limit, ClsdLpFuelIntgLmt")
    if _v in (None, ''):
        parts.append("Integrator limit = 0.2")
    else:
        parts.append("Integrator limit = " + _one(_v))
    # Lambda dither amplitude, LambdaDitherAmp：要填值或数据，取实例值或占位符
    _v = _get(values, "Lambda dither amplitude, LambdaDitherAmp")
    if _v in (None, ''):
        parts.append("Amplitude = 0.03")
    else:
        parts.append("Amplitude = " + _one(_v))
    # Lambda dither frequency, LambdaDitherFrq：要填值或数据，取实例值或占位符
    _v = _get(values, "Lambda dither frequency, LambdaDitherFrq")
    if _v in (None, ''):
        parts.append("Frequency = 0.75")
    else:
        parts.append("Frequency = " + _one(_v))
    # Oxygen sensor stoichiometric reset voltage, O2ResetStoichVoltSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor stoichiometric reset voltage, O2ResetStoichVoltSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 2500")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Oxygen sensor minimum voltage reset, O2ResetMinVoltSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor minimum voltage reset, O2ResetMinVoltSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 0")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Oxygen sensor maximum voltage reset, O2ResetMaxVoltSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor maximum voltage reset, O2ResetMaxVoltSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 5000")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Oxygen sensor voltage learn update period, O2LearnUpdatePerSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor voltage learn update period, O2LearnUpdatePerSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 4")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Oxygen sensor voltage amplitude minimum, O2AmpMinVoltSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor voltage amplitude minimum, O2AmpMinVoltSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 250")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Oxygen sensor ready voltage, O2ReadyVoltSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor ready voltage, O2ReadyVoltSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 1150")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Oxygen sensor not ready voltage, O2NotReadyVoltSen：要填值或数据，取实例值或占位符
    _v = _get(values, "Oxygen sensor not ready voltage, O2NotReadyVoltSen")
    if _v in (None, ''):
        parts.append("Closed-loop = AFR control 1950")
    else:
        parts.append("Closed-loop = " + _one(_v))
    # Spark advance table, f_sa：要填值或数据，取实例值或占位符
    _v = _get(values, "Spark advance table, f_sa")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Load breakpoints, f_sa_ld_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Load breakpoints, f_sa_ld_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.2 0.275 0.35 0.425 0.5 0.575 0.65 0.725 0.8 0.875 0.95 1.025 1.1 1.175 1.25]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed breakpoints, f_sa_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_sa_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Target idle speed, N_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Target idle speed, N_idle")
    if _v in (None, ''):
        parts.append("Speed = 750")
    else:
        parts.append("Speed = " + _one(_v))
    # Enable torque command limit, Trq_idlecmd_enable：要填值或数据，取实例值或占位符
    _v = _get(values, "Enable torque command limit, Trq_idlecmd_enable")
    if _v in (None, ''):
        parts.append("Torque = 1")
    else:
        parts.append("Torque = " + _one(_v))
    # Maximum torque command, Trq_idlecmd_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque command, Trq_idlecmd_max")
    if _v in (None, ''):
        parts.append("Torque = 50")
    else:
        parts.append("Torque = " + _one(_v))
    # Proportional gain, Kp_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, Kp_idle")
    if _v in (None, ''):
        parts.append("PI = Controller 0.05")
    else:
        parts.append("PI = " + _one(_v))
    # Integral gain, Ki_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain, Ki_idle")
    if _v in (None, ''):
        parts.append("PI = Controller 0.2")
    else:
        parts.append("PI = " + _one(_v))
    # Rev-limiter speed threshold, EngRevLim：要填值或数据，取实例值或占位符
    _v = _get(values, "Rev-limiter speed threshold, EngRevLim")
    if _v in (None, ''):
        parts.append("Engine speed limit = 6000")
    else:
        parts.append("Engine speed limit = " + _one(_v))
    # Engine cranking speed, CrankSpeed：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine cranking speed, CrankSpeed")
    if _v in (None, ''):
        parts.append("Engine speed = 150")
    else:
        parts.append("Engine speed = " + _one(_v))
    # Enable Engine Stop-Start：开关量，if/else 分支
    _v = _get(values, "Enable Engine Stop-Start")
    if _v is None:
        parts.append("Select to enable the engine stop-start logic = off")
    elif _on(_v):
        parts.append("Select to enable the engine stop-start logic = on")
    else:
        parts.append("Select to enable the engine stop-start logic = off")
    # External Enable Port：开关量，if/else 分支
    _v = _get(values, "External Enable Port")
    if _v is None:
        parts.append("Create input port = off")
    elif _on(_v):
        parts.append("Create input port = on")
    else:
        parts.append("Create input port = off")
    # Engine stop time, EngStopTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine stop time, EngStopTime")
    if _v in (None, ''):
        parts.append("Engine stop time = 5")
    else:
        parts.append("Engine stop time = " + _one(_v))
    # Catalyst light off time, CatLightOffTime：要填值或数据，取实例值或占位符
    _v = _get(values, "Catalyst light off time, CatLightOffTime")
    if _v in (None, ''):
        parts.append("Catalyst light off time = 0")
    else:
        parts.append("Catalyst light off time = " + _one(_v))
    # Sample time, Ts：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time, Ts")
    if _v in (None, ''):
        parts.append("Sample time = 0.01")
    else:
        parts.append("Sample time = " + _one(_v))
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
        parts.append("Breakpoints = [31 40.64 50.29 59.93 69.57 79.21 88.86 98.5 108.1 117.8 127.4 137.1 146.7 156.4 166]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Speed-density engine speed breakpoints, f_nv_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed-density engine speed breakpoints, f_nv_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Cylinder volume at intake valve close table, f_vivc：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder volume at intake valve close table, f_vivc")
    if _v not in (None, ''):
        parts.append("2-D lookup table array = " + _one(_v))
    # Engine speed breakpoints, f_tm_corr_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine speed breakpoints, f_tm_corr_n_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [750 973.7 1197 1421 1645 1868 2092 2316 2539 2763 2987 3211 3434 3658 3882 4105 4329 4553 4776 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder volume intake cam phase breakpoints, f_vivc_icp_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 2.632 5.263 7.895 10.53 13.16 15.79 18.42 21.05 23.68 26.32 28.95 31.58 34.21 36.84 39.47 42.11 44.74 47.37 50]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Cylinder trapped mass correction factor, f_tm_corr：要填值或数据，取实例值或占位符
    _v = _get(values, "Cylinder trapped mass correction factor, f_tm_corr")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Normalized density breakpoints, f_tm_corr_nd_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized density breakpoints, f_tm_corr_nd_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0.3 0.3895 0.4789 0.5684 0.6579 0.7474 0.8368 0.9263 1.016 1.105 1.195 1.284 1.374 1.463 1.553 1.642 1.732 1.821 1.911 2]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Intake mass flow, f_mdot_intk：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake mass flow, f_mdot_intk")
    if _v not in (None, ''):
        parts.append("Lookup table array = " + _one(_v))
    # Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Exhaust cam phase breakpoints, f_mdot_air_ecp_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 2.632 5.263 7.895 10.53 13.16 15.79 18.42 21.05 23.68 26.32 28.95 31.58 34.21 36.84 39.47 42.11 44.74 47.37 50]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Trapped mass flow breakpoints, f_mdot_trpd_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Trapped mass flow breakpoints, f_mdot_trpd_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 5.79 11.58 17.37 23.16 28.95 34.74 40.53 46.32 52.11 57.89 63.68 69.47 75.26 81.05 86.84 92.63 98.42 104.2 110]")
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
    if _v in (None, ''):
        parts.append("Breakpoints = [750 973.7 1197 1421 1645 1868 2092 2316 2539 2763 2987 3211 3434 3658 3882 4105 4329 4553 4776 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # EGR flow time constant, tau_egr：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR flow time constant, tau_egr")
    if _v in (None, ''):
        parts.append("Constant = 0.2")
    else:
        parts.append("Constant = " + _one(_v))
    # Intake system pressure ratio table, f_intksys_stdflow_pr：要填值或数据，取实例值或占位符
    _v = _get(values, "Intake system pressure ratio table, f_intksys_stdflow_pr")
    if _v not in (None, ''):
        parts.append("Table array = " + _one(_v))
    # Standard mass flow rate breakpoints for intake pressure ratio, f_intksys_stdflow_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Standard mass flow rate breakpoints for intake pressure ratio, f_intksys_stdflow_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0 29.67 59.34 89.01 117.8 144.1 155.7 166 175.2 183.3 190.7 197 202.7 207.7 212.2 216.1 219.4 222.2 224.5 226.4]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # EGR valve standard mass flow rate, f_egr_stdflow：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve standard mass flow rate, f_egr_stdflow")
    if _v not in (None, ''):
        parts.append("Table vector = " + _one(_v))
    # EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve standard flow pressure ratio breakpoints, f_egr_stdflow_pr_bpt")
    if _v not in (None, ''):
        parts.append("Breakpoints vector = " + _one(_v))
    # EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "EGR valve standard flow area percent breakpoints, f_egr_stdflow_egrap_bpt")
    if _v in (None, ''):
        parts.append("Breakpoints = [0;5;10;15;20;25;30;35;40;45;50;55;60;65;70;75;80;85;90;95;100]")
    else:
        parts.append("Breakpoints = " + _one(_v))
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
        parts.append("Breakpoints = [750 1054 1357 1661 1964 2268 2571 2875 3179 3482 3786 4089 4393 4696 5000]")
    else:
        parts.append("Breakpoints = " + _one(_v))

