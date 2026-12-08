# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Wheels and Tires/Combined_Slip_Wheel_2DOF.md
"""块描述：Combined Slip Wheel 2DOF（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Combined Slip Wheel 2DOF"
TITLE = "Combined Slip Wheel 2DOF"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Wheels and Tires/Combined_Slip_Wheel_2DOF.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Combined slip 2DOF wheel with disc, drum, or mapped brake"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Combined Slip Wheel 2DOF incorporates two degrees of freedom (DOF's) of wheel motion, and 6 DOF's of tire forcing, in combined longitudinal and lateral slip conditions."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BrkPrs", "input", "Brake pressure scalar | N -by- 1 vector"),
    ("AxlTrq", "input", "Axle torque scalar | N -by- 1 vector"),
    ("Vx", "input", "Longitudinal velocity scalar | N -by- 1 vector"),
    ("Vy", "input", "Lateral velocity scalar | N -by- 1 vector"),
    ("Camber", "input", "Inclination angle scalar | N -by- 1 vector"),
    ("YawRate", "input", "Tire angular velocity scalar | N -by- 1 vector"),
    ("Prs", "input", "Tire inflation pressure scalar | N -by- 1 vector"),
    ("Gnd", "input", "Ground displacement scalar | N -by- 1 vector"),
    ("Fext", "input", "Axle force applied to tire scalar | N -by- 1 vector"),
    ("RadialDeflct", "input", "Tire radial deflection scalar | N -by- 1 vector"),
    ("ScaleFctrs", "input", "Scale factors 27 -by- N array"),
    ("Info", "output", "Block data bus"),
    ("Omega", "output", "Wheel angular velocity scalar | N -by- 1 vector"),
    ("Fx", "output", "Longitudinal axle force scalar | N -by- 1 vector"),
    ("Fy", "output", "Lateral axle force scalar | N -by- 1 vector"),
    ("Fz", "output", "Vertical axle force scalar | N -by- 1 vector"),
    ("Mx", "output", "Overturning moment scalar | N -by- 1 vector"),
    ("My", "output", "Rolling resistive moment scalar | N -by- 1 vector"),
    ("Mz", "output", "Aligning moment scalar | N -by- 1 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tire type", "Tire type", "Select type", "value", "External file"),
    ("Tire file or object, tireParamSet", "Tire file or object, tireParamSet", "Tire file", "choice", "vdynPassCar.mat"),
    ("Vertical Motion", "Vertical Motion", "Vertical motion model Magic", "choice", "Formula"),
    ("Ply steer", "Ply steer", "Include ply steer", "toggle", "on"),
    ("Turn slip", "Turn slip", "Include turn slip", "toggle", "on"),
    ("Brake type", "Brake type", "Brake type", "choice", "None"),
    ("Install Extended Tire Features", "Install Extended Tire Features", "Option to install Extended Tire Features for Vehicle Dynamics Blockset™ support package button", "action", None),
    ("Plot steady state force, moment response", "Plot steady state force, moment response", "Option to plot steady-state force and moment tire responses button", "action", None),
    ("Static friction coefficient, mu_static", "Static friction coefficient, mu_static", "Static friction coefficient", "value", "0.3"),
    ("Kinetic friction coefficient, mu_kinetic", "Kinetic friction coefficient, mu_kinetic", "Kinetic friction", "value", "0.2"),
    ("Disc brake actuator bore, disc_abore", "Disc brake actuator bore, disc_abore", "Bore distance", "value", "0.05"),
    ("Brake pad mean radius, Rm", "Brake pad mean radius, Rm", "Radius", "value", "0.177"),
    ("Number of brake pads, num_pads", "Number of brake pads, num_pads", "Number of brake pads", "value", "2"),
    ("Drum brake actuator bore, drum_abore", "Drum brake actuator bore, drum_abore", "Bore distance", "value", "0.0508"),
    ("Shoe pin to drum center distance, drum_a", "Shoe pin to drum center distance, drum_a", "Shoe pin to drum center distance", "value", "0.123"),
    ("Shoe pin center to force application point distance, drum_c", "Shoe pin center to force application point distance, drum_c", "Shoe pin center to force application point distance", "value", "0.212"),
    ("Drum internal radius, drum_r", "Drum internal radius, drum_r", "Drum internal radius", "value", "0.15"),
    ("Shoe pin to pad start angle, drum_theta1", "Shoe pin to pad start angle, drum_theta1", "Shoe pin to pad start angle", "value", "0"),
    ("Shoe pin to pad end angle, drum_theta2", "Shoe pin to pad end angle, drum_theta2", "Shoe pin to pad end angle", "value", "126"),
    ("Brake actuator pressure breakpoints, brake_p_bpt", "Brake actuator pressure breakpoints, brake_p_bpt", "Brake actuator pressure breakpoints vector", "value", None),
    ("Wheel speed breakpoints, brake_n_bpt", "Wheel speed breakpoints, brake_n_bpt", "Wheel speed breakpoints vector", "value", None),
    ("Brake torque map, f_brake_t", "Brake torque map, f_brake_t", "Lookup table for brake torque array", "value", None),
    ("Nominal pressure, NOMPRES", "Nominal pressure, NOMPRES", "Pressure scalar", "value", None),
    ("Maximum pressure, PRESMAX", "Maximum pressure, PRESMAX", "Maximum pressure scalar", "value", None),
    ("Minimum pressure, PRESMIN", "Minimum pressure, PRESMIN", "Minimum pressure scalar", "value", None),
    ("Nominal normal force, FNOMIN", "Nominal normal force, FNOMIN", "Force scalar", "value", None),
    ("Maximum normal force, FZMAX", "Maximum normal force, FZMAX", "Force scalar", "value", None),
    ("Minimum normal force, FZMIN", "Minimum normal force, FZMIN", "Force scalar", "value", None),
    ("Velocity tolerance used to handle low velocity situations, VXLOW", "Velocity tolerance used to handle low velocity situations, VXLOW", "Tolerance scalar", "value", None),
    ("Max allowable slip ratio (absolute), KPUMAX", "Max allowable slip ratio (absolute), KPUMAX", "Max allowable slip ratio scalar", "value", None),
    ("Minimum allowable slip ratio (absolute), KPUMIN", "Minimum allowable slip ratio (absolute), KPUMIN", "Minimum allowable slip ratio scalar", "value", None),
    ("Max allowable slip angle (absolute), ALPMAX", "Max allowable slip angle (absolute), ALPMAX", "Max allowable slip angle scalar", "value", None),
    ("Minimum allowable slip angle (absolute), ALPMIN", "Minimum allowable slip angle (absolute), ALPMIN", "Minimum allowable slip angle scalar", "value", None),
    ("Maximum allowable camber angle, CAMMAX", "Maximum allowable camber angle, CAMMAX", "Maximum allowable camber angle scalar", "value", None),
    ("Minimum allowable camber angle, CAMMIN", "Minimum allowable camber angle, CAMMIN", "Minimum allowable camber angle scalar", "value", None),
    ("Nominal longitudinal speed, LONGVL", "Nominal longitudinal speed, LONGVL", "Speed scalar", "value", None),
    ("Initial wheel rotational velocity, omegao", "Initial wheel rotational velocity, omegao", "Initial wheel rotational velocity", "value", None),
    ("Tire unloaded radius, UNLOADED_RADIUS", "Tire unloaded radius, UNLOADED_RADIUS", "Radius scalar", "value", None),
    ("Tire nominal section width, WIDTH", "Tire nominal section width, WIDTH", "Tire nominal section width scalar", "value", None),
    ("Rim radius, RIM_RADIUS", "Rim radius, RIM_RADIUS", "Radius scalar", "value", None),
    ("Nominal aspect ratio, ASPECT_RATIO", "Nominal aspect ratio, ASPECT_RATIO", "Ratio scalar", "value", None),
    ("Tire mass, MASS", "Tire mass, MASS", "Mass", "value", None),
    ("Tire rotational inertia (rolling axis), IYY", "Tire rotational inertia (rolling axis), IYY", "Tire rotational inertia", "value", None),
    ("Rotational damping, br", "Rotational damping, br", "Rotational damping", "value", None),
    ("Gravity, GRAVITY", "Gravity, GRAVITY", "Gravity scalar", "value", None),
    ("Initial tire displacement, zo", "Initial tire displacement, zo", "Displacement", "value", None),
    ("Initial wheel vertical velocity (wheel fixed frame), zdoto", "Initial wheel vertical velocity (wheel fixed frame), zdoto", "Velocity", "value", None),
    ("Effective rolling radius at low load stiffness, BREFF", "Effective rolling radius at low load stiffness, BREFF", "Stiffness scalar", "value", None),
    ("Effective rolling radius peak value, DREFF", "Effective rolling radius peak value, DREFF", "Radius scalar", "value", None),
    ("Effective rolling radius at high load stiffness, FREFF", "Effective rolling radius at high load stiffness, FREFF", "Radius scalar", "value", None),
    ("Unloaded to nominal rolling radius ratio, Q_RE0", "Unloaded to nominal rolling radius ratio, Q_RE0", "Ratio scalar", "value", None),
    ("Radius rotational speed dependence, Q_V1", "Radius rotational speed dependence, Q_V1", "Speed scalar", "value", None),
    ("Stiffness rotational speed dependence, Q_V2", "Stiffness rotational speed dependence, Q_V2", "Speed scalar", "value", None),
    ("Linear load change with deflection, Q_FZ1", "Linear load change with deflection, Q_FZ1", "Load change scalar", "value", None),
    ("Quadratic load change with deflection, Q_FZ2", "Quadratic load change with deflection, Q_FZ2", "Load change scalar", "value", None),
    ("Linear load change with deflection and quadratic camber, Q_FZ3", "Linear load change with deflection and quadratic camber, Q_FZ3", "Load change scalar", "value", None),
    ("Load response to longitudinal force, Q_FCX", "Load response to longitudinal force, Q_FCX", "Force scalar", "value", None),
    ("Load response to lateral force, Q_FCY", "Load response to lateral force, Q_FCY", "Force scalar", "value", None),
    ("Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2", "Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2", "Stiffness scalar", "value", None),
    ("Stiffness response to pressure, PFZ1", "Stiffness response to pressure, PFZ1", "Stiffness", "value", "0.7098"),
    ("Vertical tire stiffness, VERTICAL_STIFFNESS", "Vertical tire stiffness, VERTICAL_STIFFNESS", "Stiffness scalar", "value", None),
    ("Vertical tire damping, VERTICAL_DAMPING", "Vertical tire damping, VERTICAL_DAMPING", "Damping scalar", "value", None),
    ("Rim bottoming out offset, BOTTOM_OFFST", "Rim bottoming out offset, BOTTOM_OFFST", "Offset scalar", "value", None),
    ("Bottoming out stiffness, BOTTOM_STIFF", "Bottoming out stiffness, BOTTOM_STIFF", "Stiffness scalar", "value", None),
    ("Linear load dependent camber angle effect on vertical stiffness, Q_CAM1", "Linear load dependent camber angle effect on vertical stiffness, Q_CAM1", "Stiffness scalar", "value", None),
    ("Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2", "Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2", "Stiffness scalar", "value", None),
    ("Linear reduction of stiffness with load and camber angle, Q_CAM3", "Linear reduction of stiffness with load and camber angle, Q_CAM3", "Stiffness scalar", "value", None),
    ("Constant camber and slip angle effect on vertical stiffness, Q_FYS1", "Constant camber and slip angle effect on vertical stiffness, Q_FYS1", "Stiffness scalar", "value", None),
    ("Linear camber and slip angle effect on vertical stiffness, Q_FYS2", "Linear camber and slip angle effect on vertical stiffness, Q_FYS2", "Stiffness scalar", "value", None),
    ("Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3", "Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3", "Stiffness scalar", "value", None),
    ("Longitudinal stiffness, LONGITUDINAL_STIFFNESS", "Longitudinal stiffness, LONGITUDINAL_STIFFNESS", "Stiffness scalar", "value", None),
    ("Lateral stiffness, LATERAL_STIFFNESS", "Lateral stiffness, LATERAL_STIFFNESS", "Stiffness scalar", "value", None),
    ("Linear vertical deflection influence on longitudinal stiffness, PCFX1", "Linear vertical deflection influence on longitudinal stiffness, PCFX1", "Deflection influence scalar", "value", None),
    ("Quadratic vertical deflection influence on longitudinal stiffness, PCFX2", "Quadratic vertical deflection influence on longitudinal stiffness, PCFX2", "Deflection influence scalar", "value", None),
    ("Pressure dependency on longitudinal stiffness, PCFX3", "Pressure dependency on longitudinal stiffness, PCFX3", "Pressure dependency scalar", "value", None),
    ("Linear vertical deflection influence on lateral stiffness, PCFY1", "Linear vertical deflection influence on lateral stiffness, PCFY1", "Deflection influence scalar", "value", None),
    ("Quadratic vertical deflection influence on lateral stiffness, PCFY2", "Quadratic vertical deflection influence on lateral stiffness, PCFY2", "Deflection influence scalar", "value", None),
    ("Pressure dependency on longitudinal stiffness, PCFY3", "Pressure dependency on longitudinal stiffness, PCFY3", "Pressure dependency scalar", "value", None),
    ("Contact length square root term, Q_RA1", "Contact length square root term, Q_RA1", "Length term scalar", "value", None),
    ("Contact length linear term, Q_RA2", "Contact length linear term, Q_RA2", "Length term scalar", "value", None),
    ("Contact width root term, Q_RB1", "Contact width root term, Q_RB1", "Width term scalar", "value", None),
    ("Contact width linear term, Q_RB2", "Contact width linear term, Q_RB2", "Width term scalar", "value", None),
    ("Cfx shape factor, PCX1", "Cfx shape factor, PCX1", "Shape factor scalar", "value", None),
    ("Longitudinal friction at nominal normal load, PDX1", "Longitudinal friction at nominal normal load, PDX1", "Friction scalar", "value", None),
    ("Frictional variation with load, PDX2", "Frictional variation with load, PDX2", "Friction variation scalar", "value", None),
    ("Frictional variation with camber, PDX3", "Frictional variation with camber, PDX3", "Friction variation scalar", "value", None),
    ("Longitudinal curvature at nominal normal load, PEX1", "Longitudinal curvature at nominal normal load, PEX1", "Curvature scalar", "value", None),
    ("Variation of curvature factor with load, PEX2", "Variation of curvature factor with load, PEX2", "Curvature variation scalar", "value", None),
    ("Variation of curvature factor with square of load, PEX3", "Variation of curvature factor with square of load, PEX3", "Curvature variation scalar", "value", None),
    ("Longitudinal curvature factor with slip, PEX4", "Longitudinal curvature factor with slip, PEX4", "Curvature scalar", "value", None),
    ("Longitudinal slip stiffness at nominal normal load, PKX1", "Longitudinal slip stiffness at nominal normal load, PKX1", "Stiffness scalar", "value", None),
    ("Variation of slip stiffness with load, PKX2", "Variation of slip stiffness with load, PKX2", "Stiffness variation scalar", "value", None),
    ("Slip stiffness exponent factor, PKX3", "Slip stiffness exponent factor, PKX3", "Slip stiffness scalar", "value", None),
    ("Horizontal shift in slip ratio at nominal normal load, PHX1", "Horizontal shift in slip ratio at nominal normal load, PHX1", "Slip ratio shift scalar", "value", None),
    ("Variation of horizontal slip ratio with load, PHX2", "Variation of horizontal slip ratio with load, PHX2", "Slip variation scalar", "value", None),
    ("Vertical shift in load at nominal normal load, PVX1", "Vertical shift in load at nominal normal load, PVX1", "Load shift scalar", "value", None),
    ("Variation of vertical shift with load, PVX2", "Variation of vertical shift with load, PVX2", "Load variation scalar", "value", None),
    ("Linear variation of longitudinal slip stiffness with tire pressure, PPX1", "Linear variation of longitudinal slip stiffness with tire pressure, PPX1", "Stiffness variation scalar", "value", None),
    ("Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2", "Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2", "Stiffness variation scalar", "value", None),
    ("Linear variation of peak longitudinal friction with tire pressure, PPX3", "Linear variation of peak longitudinal friction with tire pressure, PPX3", "Friction variation scalar", "value", None),
    ("Quadratic variation of peak longitudinal friction with tire pressure, PPX4", "Quadratic variation of peak longitudinal friction with tire pressure, PPX4", "Friction variation scalar", "value", None),
    ("Combined slip Fx slope factor reduction, RBX1", "Combined slip Fx slope factor reduction, RBX1", "Combined slip longitudinal force slope factor reduction scalar", "value", None),
    ("Slip ratio Fx slope reduction variation, RBX2", "Slip ratio Fx slope reduction variation, RBX2", "Slip ratio longitudinal force slope reduction variation scalar", "value", None),
    ("Camber influence on combined slip Fx stiffness, RBX3", "Camber influence on combined slip Fx stiffness, RBX3", "Camber influence on combined slip longitudinal force stiffness scalar", "value", None),
    ("Shape factor for combined slip Fx reduction, RCX1", "Shape factor for combined slip Fx reduction, RCX1", "Shape factor for combined slip longitudinal force reduction scalar", "value", None),
    ("Combined Fx curvature factor, REX1", "Combined Fx curvature factor, REX1", "Combined longitudinal force curvature factor scalar", "value", None),
    ("Combined Fx curvature factor with load, REX2", "Combined Fx curvature factor with load, REX2", "Combined longitudinal force curvature factor scalar", "value", None),
    ("Combined slip Fx shift factor reduction, RHX1", "Combined slip Fx shift factor reduction, RHX1", "Combined slip longitudinal force slip factor scalar", "value", None),
    ("Vertical shift of overturning moment, QSX1", "Vertical shift of overturning moment, QSX1", "Overturning moment scalar", "value", None),
    ("Overturning moment due to camber, QSX2", "Overturning moment due to camber, QSX2", "Overturning moment due to camber scalar", "value", None),
    ("Overturning moment due to Fy, QSX3", "Overturning moment due to Fy, QSX3", "Overturning moment due to lateral force scalar", "value", None),
    ("Mx combined lateral force load and camber, QSX4", "Mx combined lateral force load and camber, QSX4", "Overturning moment scalar", "value", None),
    ("Mx load effect due to lateral force and camber, QSX5", "Mx load effect due to lateral force and camber, QSX5", "Overturning moment scalar", "value", None),
    ("Mx load effect due to B-factor, QSX6", "Mx load effect due to B-factor, QSX6", "Overturning moment scalar", "value", None),
    ("Mx due to camber and load, QSX7", "Mx due to camber and load, QSX7", "Overturning moment scalar", "value", None),
    ("Mx due to lateral force and load, QSX8", "Mx due to lateral force and load, QSX8", "Overturning moment scalar", "value", None),
    ("Mx due to B-factor of lateral force and load, QSX9", "Mx due to B-factor of lateral force and load, QSX9", "Overturning moment scalar", "value", None),
    ("Mx due to vertical force and camber, QSX10", "Mx due to vertical force and camber, QSX10", "Overturning moment scalar", "value", None),
    ("Mx due to B-factor of vertical force and camber, QSX11", "Mx due to B-factor of vertical force and camber, QSX11", "Overturning moment scalar", "value", None),
    ("Mx due to squared camber, QSX12", "Mx due to squared camber, QSX12", "Overturning moment scalar", "value", None),
    ("Mx due to lateral force, QSX13", "Mx due to lateral force, QSX13", "Overturning moment scalar", "value", None),
    ("Mx due to lateral force with camber, QSX14", "Mx due to lateral force with camber, QSX14", "Overturning moment scalar", "value", None),
    ("Mx due to inflation pressure, PPMX1", "Mx due to inflation pressure, PPMX1", "Overturning moment due to pressure scalar", "value", None),
    ("Cfy shape factor for lateral force, PCY1", "Cfy shape factor for lateral force, PCY1", "Lateral force shape factor scalar", "value", None),
    ("Lateral friction muy, PDY1", "Lateral friction muy, PDY1", "Lateral friction scalar", "value", None),
    ("Lateral friction variation of muy with load, PDY2", "Lateral friction variation of muy with load, PDY2", "Lateral friction variation scalar", "value", None),
    ("Lateral friction variation of muy with squared camber, PDY3", "Lateral friction variation of muy with squared camber, PDY3", "Lateral friction variation scalar", "value", None),
    ("Efy lateral curvature at nominal force FZNOM, PEY1", "Efy lateral curvature at nominal force FZNOM, PEY1", "Lateral curvature at nominal force scalar", "value", None),
    ("Efy curvature variation with load, PEY2", "Efy curvature variation with load, PEY2", "Lateral curvature variation scalar", "value", None),
    ("Efy curvature constant camber dependency, PEY3", "Efy curvature constant camber dependency, PEY3", "Lateral curvature constant scalar", "value", None),
    ("Efy curvature variation with camber, PEY4", "Efy curvature variation with camber, PEY4", "Lateral curvature variation scalar", "value", None),
    ("Efy curvature variation with camber squared, PEY5", "Efy curvature variation with camber squared, PEY5", "Lateral curvature variation scalar", "value", None),
    ("Maximum KFy/FZNOM stiffness, PKY1", "Maximum KFy/FZNOM stiffness, PKY1", "Maximum stiffness scalar", "value", None),
    ("Load at maximum KFy/FZNOM stiffness, PKY2", "Load at maximum KFy/FZNOM stiffness, PKY2", "Load scalar", "value", None),
    ("KFy/FZNOM stiffness variation with camber, PKY3", "KFy/FZNOM stiffness variation with camber, PKY3", "Stiffness variation scalar", "value", None),
    ("KFy curvature, PKY4", "KFy curvature, PKY4", "Lateral force stiffness curvature scalar", "value", None),
    ("Variation of peak stiffness with squared camber, PKY5", "Variation of peak stiffness with squared camber, PKY5", "Stiffness variation scalar", "value", None),
    ("Fy camber stiffness factor, PKY6", "Fy camber stiffness factor, PKY6", "Lateral force camber stiffness factor scalar", "value", None),
    ("Camber stiffness vertical load dependency, PKY7", "Camber stiffness vertical load dependency, PKY7", "Stiffness scalar", "value", None),
    ("SHY horizontal shift at FZNOM, PHY1", "SHY horizontal shift at FZNOM, PHY1", "Horizontal shift at nominal force scalar", "value", None),
    ("SHY variation with load, PHY2", "SHY variation with load, PHY2", "Horizontal shift variation scalar", "value", None),
    ("Svy/Fz vertical shift at FZNOM, PVY1", "Svy/Fz vertical shift at FZNOM, PVY1", "Vertical shift at nominal force scalar", "value", None),
    ("Svy/Fz variation with load, PVY2", "Svy/Fz variation with load, PVY2", "Vertical shift variation with load scalar", "value", None),
    ("Svy/Fz variation with camber, PVY3", "Svy/Fz variation with camber, PVY3", "Vertical shift variation with camber scalar", "value", None),
    ("Svy/Fz variation with load and camber, PVY4", "Svy/Fz variation with load and camber, PVY4", "Vertical shift variation with load and camber scalar", "value", None),
    ("Cornering stiffness variation with inflation pressure, PPY1", "Cornering stiffness variation with inflation pressure, PPY1", "Stiffness variation with pressure scalar", "value", None),
    ("Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2", "Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2", "Stiffness variation with pressure scalar", "value", None),
    ("Linear inflation pressure on peak lateral friction, PPY3", "Linear inflation pressure on peak lateral friction, PPY3", "Pressure scalar", "value", None),
    ("Quadratic inflation pressure on peak lateral friction, PPY4", "Quadratic inflation pressure on peak lateral friction, PPY4", "Pressure scalar", "value", None),
    ("Inflation pressure effect on camber stiffness, PPY5", "Inflation pressure effect on camber stiffness, PPY5", "Pressure scalar", "value", None),
    ("Combined Fy reduction slope factor, RBY1", "Combined Fy reduction slope factor, RBY1", "Combined lateral force reduction slope factor scalar", "value", None),
    ("Fy slope reduction with slip angle, RBY2", "Fy slope reduction with slip angle, RBY2", "Lateral force slope reduction with slip angle scalar", "value", None),
    ("Fy shift reduction with slip angle, RBY3", "Fy shift reduction with slip angle, RBY3", "Lateral force shift reduction with slip angle scalar", "value", None),
    ("Fy combined stiffness variation from camber, RBY4", "Fy combined stiffness variation from camber, RBY4", "Lateral force combined stiffness variation from camber scalar", "value", None),
    ("Fy combined reduction shape factor, RCY1", "Fy combined reduction shape factor, RCY1", "Lateral force combined reduction shape factor scalar", "value", None),
    ("Fy combined curvature factor, REY1", "Fy combined curvature factor, REY1", "Lateral force combined curvature factor scalar", "value", None),
    ("Fy combined curvature factor with load, REY2", "Fy combined curvature factor with load, REY2", "Lateral force combined curvature factor with load scalar", "value", None),
    ("Fy combined reduction shift factor, RHY1", "Fy combined reduction shift factor, RHY1", "Lateral force combined reduction shift factor scalar", "value", None),
    ("Fy combined reduction shift factor with load, RHY2", "Fy combined reduction shift factor with load, RHY2", "Lateral force combined reduction shift factor with load scalar", "value", None),
    ("Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1", "Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1", "Slip ratio slide force at nominal force scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with load, RVY2", "Side force Svyk/Muy*Fz variation with load, RVY2", "Side force variation with load scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with camber, RVY3", "Side force Svyk/Muy*Fz variation with camber, RVY3", "Side force variation with camber scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with slip angle, RVY4", "Side force Svyk/Muy*Fz variation with slip angle, RVY4", "Side force variation with slip angle scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with slip ratio, RVY5", "Side force Svyk/Muy*Fz variation with slip ratio, RVY5", "Side force variation with slip ratio scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6", "Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6", "Side force variation with slip ratio arctangent scalar", "value", None),
    ("Torque resistance coefficient, QSY1", "Torque resistance coefficient, QSY1", "Torque resistance scalar", "value", None),
    ("Torque resistance due to Fx, QSY2", "Torque resistance due to Fx, QSY2", "Torque resistance due to longitudinal force scalar", "value", None),
    ("Torque resistance due to speed, QSY3", "Torque resistance due to speed, QSY3", "Torque resistance due to speed scalar", "value", None),
    ("Torque resistance due to speed^4, QSY4", "Torque resistance due to speed^4, QSY4", "Torque resistance due to speed scalar", "value", None),
    ("Torque resistance due to square of camber, QSY5", "Torque resistance due to square of camber, QSY5", "Torque resistance due to camber scalar", "value", None),
    ("Torque resistance due to square of camber and load, QSY6", "Torque resistance due to square of camber and load, QSY6", "Torque resistance due to camber and load scalar", "value", None),
    ("Torque resistance due to load, QSY7", "Torque resistance due to load, QSY7", "Torque resistance due to load scalar", "value", None),
    ("Torque resistance due to pressure, QSY8", "Torque resistance due to pressure, QSY8", "Torque resistance due to pressure scalar", "value", None),
    ("Trail slope factor for trail Bpt at FZNOM, QBZ1", "Trail slope factor for trail Bpt at FZNOM, QBZ1", "Trail slope factor at nominal force scalar", "value", None),
    ("Bpt slope variation with load, QBZ2", "Bpt slope variation with load, QBZ2", "Slope variation with load scalar", "value", None),
    ("Bpt slope variation with square of load, QBZ3", "Bpt slope variation with square of load, QBZ3", "Slope variation with load", "value", "0"),
    ("Bpt slope variation with camber, QBZ4", "Bpt slope variation with camber, QBZ4", "Slope variation with camber scalar", "value", None),
    ("Bpt slope variation with absolute value of camber, QBZ5", "Bpt slope variation with absolute value of camber, QBZ5", "Slope variation with camber scalar", "value", None),
    ("Bpt slope variation with square of camber, QBZ6", "Bpt slope variation with square of camber, QBZ6", "Slope variation with camber scalar", "value", None),
    ("Br of Mzr slope scaling factor, QBZ9", "Br of Mzr slope scaling factor, QBZ9", "Slope scaling factor scalar", "value", None),
    ("Br of Mzr cornering stiffness factor, QBZ10", "Br of Mzr cornering stiffness factor, QBZ10", "Cornering stiffness factor scalar", "value", None),
    ("Cpt pneumatic trail shape factor, QCZ1", "Cpt pneumatic trail shape factor, QCZ1", "Pneumatic trail shape factor scalar", "value", None),
    ("Dpt peak trail, QDZ1", "Dpt peak trail, QDZ1", "Peak trail scalar", "value", None),
    ("Dpt peak trail variation with load, QDZ2", "Dpt peak trail variation with load, QDZ2", "Peak trail variation with load scalar", "value", None),
    ("Dpt peak trail variation with camber, QDZ3", "Dpt peak trail variation with camber, QDZ3", "Peak trail variation with camber scalar", "value", None),
    ("Dpt peak trail variation with square of camber, QDZ4", "Dpt peak trail variation with square of camber, QDZ4", "Peak trail variation with camber scalar", "value", None),
    ("Dmr peak residual torque, QDZ6", "Dmr peak residual torque, QDZ6", "Peak residual torque scalar", "value", None),
    ("Dmr peak residual torque variation with load, QDZ7", "Dmr peak residual torque variation with load, QDZ7", "Peak residual torque variation with load scalar", "value", None),
    ("Dmr peak residual torque variation with camber, QDZ8", "Dmr peak residual torque variation with camber, QDZ8", "Peak residual torque variation with camber scalar", "value", None),
    ("Dmr peak residual torque variation with camber and load, QDZ9", "Dmr peak residual torque variation with camber and load, QDZ9", "Peak residual torque variation with camber and load scalar", "value", None),
    ("Dmr peak residual torque variation with square of camber, QDZ10", "Dmr peak residual torque variation with square of camber, QDZ10", "Peak residual torque variation with camber scalar", "value", None),
    ("Dmr peak residual torque variation with square of load, QDZ11", "Dmr peak residual torque variation with square of load, QDZ11", "Peak residual torque variation with load scalar", "value", None),
    ("Ept trail curvature at FZNOM, QEZ1", "Ept trail curvature at FZNOM, QEZ1", "Trail curvature at nominal force scalar", "value", None),
    ("Ept variation with load, QEZ2", "Ept variation with load, QEZ2", "Trail curvature variation with load scalar", "value", None),
    ("Ept variation with square of load, QEZ3", "Ept variation with square of load, QEZ3", "Trail curvature variation with load scalar", "value", None),
    ("Ept variation with sign of alpha-t, QEZ4", "Ept variation with sign of alpha-t, QEZ4", "Trail curvature variation scalar", "value", None),
    ("Ept variation with sign of alpha-t and camber, QEZ5", "Ept variation with sign of alpha-t and camber, QEZ5", "Variation scalar", "value", None),
    ("Sht horizontal trail shift at FZNOM, QHZ1", "Sht horizontal trail shift at FZNOM, QHZ1", "Horizontal trail shift at nominal load scalar", "value", None),
    ("Sht variation with load, QHZ2", "Sht variation with load, QHZ2", "Horizontal trail shift variation with load scalar", "value", None),
    ("Sht variation with camber, QHZ3", "Sht variation with camber, QHZ3", "Horizontal trail shift variation with camber scalar", "value", None),
    ("Sht variation with load and camber, QHZ4", "Sht variation with load and camber, QHZ4", "Horizontal trail shift variation with load and camber scalar", "value", None),
    ("Inflation pressure influence on trail length, PPZ1", "Inflation pressure influence on trail length, PPZ1", "Pressure influence on trail length scalar", "value", None),
    ("Inflation pressure influence on residual aligning torque, PPZ2", "Inflation pressure influence on residual aligning torque, PPZ2", "Pressure influence on aligning torque scalar", "value", None),
    ("Nominal value of s/R0: effect of Fx on Mz, SSZ1", "Nominal value of s/R0: effect of Fx on Mz, SSZ1", "Effect of longitudinal force on aligning torque scalar", "value", None),
    ("s/R0 variation with lateral to nominal force ratio, SSZ2", "s/R0 variation with lateral to nominal force ratio, SSZ2", "Variation with lateral to nominal force ratio scalar", "value", None),
    ("s/R0 variation with camber, SSZ3", "s/R0 variation with camber, SSZ3", "Variation with camber scalar", "value", None),
    ("s/R0 variation with camber and load, SSZ4", "s/R0 variation with camber and load, SSZ4", "Variation with camber and load scalar", "value", None),
    ("Fx peak reduction due to spin, PDXP1", "Fx peak reduction due to spin, PDXP1", "Longitudinal force peak reduction due to spin scalar", "value", None),
    ("Fx peak reduction due to spin with varying load, PDXP2", "Fx peak reduction due to spin with varying load, PDXP2", "Longitudinal force peak reduction due to spin scalar", "value", None),
    ("Fx peak reduction due to spin with slip ratio, PDXP3", "Fx peak reduction due to spin with slip ratio, PDXP3", "Longitudinal force peak reduction due to spin scalar", "value", None),
    ("Cornering stiffness reduction due to spin, PKYP1", "Cornering stiffness reduction due to spin, PKYP1", "Stiffness reduction due to spin scalar", "value", None),
    ("Fy peak reduction due to spin, PDYP1", "Fy peak reduction due to spin, PDYP1", "Lateral force peak reduction due to spin scalar", "value", None),
    ("Fy peak reduction due to spin with varying load, PDYP2", "Fy peak reduction due to spin with varying load, PDYP2", "Lateral force peak reduction due to spin scalar", "value", None),
    ("Fy peak reduction due to spin with slip angle, PDYP3", "Fy peak reduction due to spin with slip angle, PDYP3", "Lateral force peak reduction due to spin scalar", "value", None),
    ("Fy peak reduction due to square root of spin, PDYP4", "Fy peak reduction due to square root of spin, PDYP4", "Lateral force peak reduction due to spin scalar", "value", None),
    ("Fy vs. slip angle response lateral shift limit, PHYP1", "Fy vs. slip angle response lateral shift limit, PHYP1", "Lateral force versus slip angle response scalar", "value", None),
    ("Fy vs. slip angle response max lateral shift limit, PHYP2", "Fy vs. slip angle response max lateral shift limit, PHYP2", "Lateral force versus slip angle response scalar", "value", None),
    ("Fy vs. slip angle response max lateral shift limit with load, PHYP3", "Fy vs. slip angle response max lateral shift limit with load, PHYP3", "Lateral force versus slip angle response scalar", "value", None),
    ("Fy vs. slip angle response lateral shift curvature factor, PHYP4", "Fy vs. slip angle response lateral shift curvature factor, PHYP4", "Lateral force versus slip angle response scalar", "value", None),
    ("Camber stiffness reduction due to spin, PECP1", "Camber stiffness reduction due to spin, PECP1", "Camber stiffness reduction scalar", "value", None),
    ("Camber stiffness reduction due to spin with load, PECP2", "Camber stiffness reduction due to spin with load, PECP2", "Camber stiffness reduction scalar", "value", None),
    ("Turn slip pneumatic trail reduction factor, QDTP1", "Turn slip pneumatic trail reduction factor, QDTP1", "Turn slip pneumatic trail reduction factor scalar", "value", None),
    ("Turn moment for constant turning and zero longitudinal speed, QCRP1", "Turn moment for constant turning and zero longitudinal speed, QCRP1", "Turn moment for constant turning scalar", "value", None),
    ("Turn slip moment increase with spin at 90deg slip angle, QCRP2", "Turn slip moment increase with spin at 90deg slip angle, QCRP2", "Turn slip moment scalar", "value", None),
    ("Residual spin torque reduction from side slip, QBRP1", "Residual spin torque reduction from side slip, QBRP1", "Residual spin torque reduction scalar", "value", None),
    ("Turn slip moment peak magnitude, QDRP1", "Turn slip moment peak magnitude, QDRP1", "Turn slip moment peak magnitude scalar", "value", None),
    ("Turn slip moment curvature, QDRP2", "Turn slip moment curvature, QDRP2", "Turn slip moment curvature scalar", "value", None),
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
    # Tire type：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire type")
    if _v in (None, ''):
        parts.append("Select type = External file")
    else:
        parts.append("Select type = " + _one(_v))
    # Tire file or object, tireParamSet：选择量，按文档取值分支
    _v = _get(values, "Tire file or object, tireParamSet")
    if _v is None:
        parts.append("Tire file = vdynPassCar.mat")
    elif _same(_v, "vdynPassCar.mat"):
        parts.append("Tire file = vdynPassCar.mat")
    elif _same(_v, ".tir"):
        parts.append("Tire file = .tir")
    elif _same(_v, ".txt"):
        parts.append("Tire file = .txt")
    else:
        parts.append("Tire file = " + _one(_v))
    # Vertical Motion：选择量，按文档取值分支
    _v = _get(values, "Vertical Motion")
    if _v is None:
        parts.append("Vertical motion model Magic = Formula")
    elif _same(_v, "Formula"):
        parts.append("Vertical motion model Magic = Formula")
    elif _same(_v, "None"):
        parts.append("Vertical motion model Magic = None")
    elif _same(_v, "External deflection"):
        parts.append("Vertical motion model Magic = External deflection")
    else:
        parts.append("Vertical motion model Magic = " + _one(_v))
    # Ply steer：开关量，if/else 分支
    _v = _get(values, "Ply steer")
    if _v is None:
        parts.append("Include ply steer = on")
    elif _on(_v):
        parts.append("Include ply steer = on")
    else:
        parts.append("Include ply steer = off")
    # Turn slip：开关量，if/else 分支
    _v = _get(values, "Turn slip")
    if _v is None:
        parts.append("Include turn slip = on")
    elif _on(_v):
        parts.append("Include turn slip = on")
    else:
        parts.append("Include turn slip = off")
    # Brake type：选择量，按文档取值分支
    _v = _get(values, "Brake type")
    if _v is None:
        parts.append("Brake type = None")
    elif _same(_v, "None"):
        parts.append("Brake type = None")
    elif _same(_v, "Disc"):
        parts.append("Brake type = Disc")
    elif _same(_v, "Drum"):
        parts.append("Brake type = Drum")
    elif _same(_v, "Mapped"):
        parts.append("Brake type = Mapped")
    else:
        parts.append("Brake type = " + _one(_v))
    # Install Extended Tire Features：按钮型，只有帮助说明
    parts.append("Option to install Extended Tire Features for Vehicle Dynamics Blockset™ support package")
    # Plot steady state force, moment response：按钮型，只有帮助说明
    parts.append("Option to plot steady-state force and moment tire responses")
    # Static friction coefficient, mu_static：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mu_static")
    if _v in (None, ''):
        parts.append("Static friction coefficient = 0.3")
    else:
        parts.append("Static friction coefficient = " + _one(_v))
    # Kinetic friction coefficient, mu_kinetic：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, mu_kinetic")
    if _v in (None, ''):
        parts.append("Kinetic friction = 0.2")
    else:
        parts.append("Kinetic friction = " + _one(_v))
    # Disc brake actuator bore, disc_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Disc brake actuator bore, disc_abore")
    if _v in (None, ''):
        parts.append("Bore distance = 0.05")
    else:
        parts.append("Bore distance = " + _one(_v))
    # Brake pad mean radius, Rm：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake pad mean radius, Rm")
    if _v in (None, ''):
        parts.append("Radius = 0.177")
    else:
        parts.append("Radius = " + _one(_v))
    # Number of brake pads, num_pads：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of brake pads, num_pads")
    if _v in (None, ''):
        parts.append("Number of brake pads = 2")
    else:
        parts.append("Number of brake pads = " + _one(_v))
    # Drum brake actuator bore, drum_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum brake actuator bore, drum_abore")
    if _v in (None, ''):
        parts.append("Bore distance = 0.0508")
    else:
        parts.append("Bore distance = " + _one(_v))
    # Shoe pin to drum center distance, drum_a：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to drum center distance, drum_a")
    if _v in (None, ''):
        parts.append("Shoe pin to drum center distance = 0.123")
    else:
        parts.append("Shoe pin to drum center distance = " + _one(_v))
    # Shoe pin center to force application point distance, drum_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin center to force application point distance, drum_c")
    if _v in (None, ''):
        parts.append("Shoe pin center to force application point distance = 0.212")
    else:
        parts.append("Shoe pin center to force application point distance = " + _one(_v))
    # Drum internal radius, drum_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum internal radius, drum_r")
    if _v in (None, ''):
        parts.append("Drum internal radius = 0.15")
    else:
        parts.append("Drum internal radius = " + _one(_v))
    # Shoe pin to pad start angle, drum_theta1：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad start angle, drum_theta1")
    if _v in (None, ''):
        parts.append("Shoe pin to pad start angle = 0")
    else:
        parts.append("Shoe pin to pad start angle = " + _one(_v))
    # Shoe pin to pad end angle, drum_theta2：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad end angle, drum_theta2")
    if _v in (None, ''):
        parts.append("Shoe pin to pad end angle = 126")
    else:
        parts.append("Shoe pin to pad end angle = " + _one(_v))
    # Brake actuator pressure breakpoints, brake_p_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake actuator pressure breakpoints, brake_p_bpt")
    if _v not in (None, ''):
        parts.append("Brake actuator pressure breakpoints vector = " + _one(_v))
    # Wheel speed breakpoints, brake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel speed breakpoints, brake_n_bpt")
    if _v not in (None, ''):
        parts.append("Wheel speed breakpoints vector = " + _one(_v))
    # Brake torque map, f_brake_t：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_brake_t")
    if _v not in (None, ''):
        parts.append("Lookup table for brake torque array = " + _one(_v))
    # Nominal pressure, NOMPRES：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal pressure, NOMPRES")
    if _v not in (None, ''):
        parts.append("Pressure scalar = " + _one(_v))
    # Maximum pressure, PRESMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum pressure, PRESMAX")
    if _v not in (None, ''):
        parts.append("Maximum pressure scalar = " + _one(_v))
    # Minimum pressure, PRESMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum pressure, PRESMIN")
    if _v not in (None, ''):
        parts.append("Minimum pressure scalar = " + _one(_v))
    # Nominal normal force, FNOMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal normal force, FNOMIN")
    if _v not in (None, ''):
        parts.append("Force scalar = " + _one(_v))
    # Maximum normal force, FZMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum normal force, FZMAX")
    if _v not in (None, ''):
        parts.append("Force scalar = " + _one(_v))
    # Minimum normal force, FZMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum normal force, FZMIN")
    if _v not in (None, ''):
        parts.append("Force scalar = " + _one(_v))
    # Velocity tolerance used to handle low velocity situations, VXLOW：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity tolerance used to handle low velocity situations, VXLOW")
    if _v not in (None, ''):
        parts.append("Tolerance scalar = " + _one(_v))
    # Max allowable slip ratio (absolute), KPUMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip ratio (absolute), KPUMAX")
    if _v not in (None, ''):
        parts.append("Max allowable slip ratio scalar = " + _one(_v))
    # Minimum allowable slip ratio (absolute), KPUMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable slip ratio (absolute), KPUMIN")
    if _v not in (None, ''):
        parts.append("Minimum allowable slip ratio scalar = " + _one(_v))
    # Max allowable slip angle (absolute), ALPMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip angle (absolute), ALPMAX")
    if _v not in (None, ''):
        parts.append("Max allowable slip angle scalar = " + _one(_v))
    # Minimum allowable slip angle (absolute), ALPMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable slip angle (absolute), ALPMIN")
    if _v not in (None, ''):
        parts.append("Minimum allowable slip angle scalar = " + _one(_v))
    # Maximum allowable camber angle, CAMMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum allowable camber angle, CAMMAX")
    if _v not in (None, ''):
        parts.append("Maximum allowable camber angle scalar = " + _one(_v))
    # Minimum allowable camber angle, CAMMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable camber angle, CAMMIN")
    if _v not in (None, ''):
        parts.append("Minimum allowable camber angle scalar = " + _one(_v))
    # Nominal longitudinal speed, LONGVL：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal longitudinal speed, LONGVL")
    if _v not in (None, ''):
        parts.append("Speed scalar = " + _one(_v))
    # Initial wheel rotational velocity, omegao：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wheel rotational velocity, omegao")
    if _v not in (None, ''):
        parts.append("Initial wheel rotational velocity = " + _one(_v))
    # Tire unloaded radius, UNLOADED_RADIUS：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire unloaded radius, UNLOADED_RADIUS")
    if _v not in (None, ''):
        parts.append("Radius scalar = " + _one(_v))
    # Tire nominal section width, WIDTH：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire nominal section width, WIDTH")
    if _v not in (None, ''):
        parts.append("Tire nominal section width scalar = " + _one(_v))
    # Rim radius, RIM_RADIUS：要填值或数据，取实例值或占位符
    _v = _get(values, "Rim radius, RIM_RADIUS")
    if _v not in (None, ''):
        parts.append("Radius scalar = " + _one(_v))
    # Nominal aspect ratio, ASPECT_RATIO：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal aspect ratio, ASPECT_RATIO")
    if _v not in (None, ''):
        parts.append("Ratio scalar = " + _one(_v))
    # Tire mass, MASS：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire mass, MASS")
    if _v not in (None, ''):
        parts.append("Mass = " + _one(_v))
    # Tire rotational inertia (rolling axis), IYY：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire rotational inertia (rolling axis), IYY")
    if _v not in (None, ''):
        parts.append("Tire rotational inertia = " + _one(_v))
    # Rotational damping, br：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational damping, br")
    if _v not in (None, ''):
        parts.append("Rotational damping = " + _one(_v))
    # Gravity, GRAVITY：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravity, GRAVITY")
    if _v not in (None, ''):
        parts.append("Gravity scalar = " + _one(_v))
    # Initial tire displacement, zo：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial tire displacement, zo")
    if _v not in (None, ''):
        parts.append("Displacement = " + _one(_v))
    # Initial wheel vertical velocity (wheel fixed frame), zdoto：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wheel vertical velocity (wheel fixed frame), zdoto")
    if _v not in (None, ''):
        parts.append("Velocity = " + _one(_v))
    # Effective rolling radius at low load stiffness, BREFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective rolling radius at low load stiffness, BREFF")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Effective rolling radius peak value, DREFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective rolling radius peak value, DREFF")
    if _v not in (None, ''):
        parts.append("Radius scalar = " + _one(_v))
    # Effective rolling radius at high load stiffness, FREFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective rolling radius at high load stiffness, FREFF")
    if _v not in (None, ''):
        parts.append("Radius scalar = " + _one(_v))
    # Unloaded to nominal rolling radius ratio, Q_RE0：要填值或数据，取实例值或占位符
    _v = _get(values, "Unloaded to nominal rolling radius ratio, Q_RE0")
    if _v not in (None, ''):
        parts.append("Ratio scalar = " + _one(_v))
    # Radius rotational speed dependence, Q_V1：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius rotational speed dependence, Q_V1")
    if _v not in (None, ''):
        parts.append("Speed scalar = " + _one(_v))
    # Stiffness rotational speed dependence, Q_V2：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness rotational speed dependence, Q_V2")
    if _v not in (None, ''):
        parts.append("Speed scalar = " + _one(_v))
    # Linear load change with deflection, Q_FZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear load change with deflection, Q_FZ1")
    if _v not in (None, ''):
        parts.append("Load change scalar = " + _one(_v))
    # Quadratic load change with deflection, Q_FZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic load change with deflection, Q_FZ2")
    if _v not in (None, ''):
        parts.append("Load change scalar = " + _one(_v))
    # Linear load change with deflection and quadratic camber, Q_FZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear load change with deflection and quadratic camber, Q_FZ3")
    if _v not in (None, ''):
        parts.append("Load change scalar = " + _one(_v))
    # Load response to longitudinal force, Q_FCX：要填值或数据，取实例值或占位符
    _v = _get(values, "Load response to longitudinal force, Q_FCX")
    if _v not in (None, ''):
        parts.append("Force scalar = " + _one(_v))
    # Load response to lateral force, Q_FCY：要填值或数据，取实例值或占位符
    _v = _get(values, "Load response to lateral force, Q_FCY")
    if _v not in (None, ''):
        parts.append("Force scalar = " + _one(_v))
    # Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Stiffness response to pressure, PFZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness response to pressure, PFZ1")
    if _v in (None, ''):
        parts.append("Stiffness = 0.7098")
    else:
        parts.append("Stiffness = " + _one(_v))
    # Vertical tire stiffness, VERTICAL_STIFFNESS：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical tire stiffness, VERTICAL_STIFFNESS")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Vertical tire damping, VERTICAL_DAMPING：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical tire damping, VERTICAL_DAMPING")
    if _v not in (None, ''):
        parts.append("Damping scalar = " + _one(_v))
    # Rim bottoming out offset, BOTTOM_OFFST：要填值或数据，取实例值或占位符
    _v = _get(values, "Rim bottoming out offset, BOTTOM_OFFST")
    if _v not in (None, ''):
        parts.append("Offset scalar = " + _one(_v))
    # Bottoming out stiffness, BOTTOM_STIFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Bottoming out stiffness, BOTTOM_STIFF")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Linear load dependent camber angle effect on vertical stiffness, Q_CAM1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear load dependent camber angle effect on vertical stiffness, Q_CAM1")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Linear reduction of stiffness with load and camber angle, Q_CAM3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear reduction of stiffness with load and camber angle, Q_CAM3")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Constant camber and slip angle effect on vertical stiffness, Q_FYS1：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant camber and slip angle effect on vertical stiffness, Q_FYS1")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Linear camber and slip angle effect on vertical stiffness, Q_FYS2：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear camber and slip angle effect on vertical stiffness, Q_FYS2")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Longitudinal stiffness, LONGITUDINAL_STIFFNESS：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal stiffness, LONGITUDINAL_STIFFNESS")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Lateral stiffness, LATERAL_STIFFNESS：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral stiffness, LATERAL_STIFFNESS")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Linear vertical deflection influence on longitudinal stiffness, PCFX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear vertical deflection influence on longitudinal stiffness, PCFX1")
    if _v not in (None, ''):
        parts.append("Deflection influence scalar = " + _one(_v))
    # Quadratic vertical deflection influence on longitudinal stiffness, PCFX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic vertical deflection influence on longitudinal stiffness, PCFX2")
    if _v not in (None, ''):
        parts.append("Deflection influence scalar = " + _one(_v))
    # Pressure dependency on longitudinal stiffness, PCFX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure dependency on longitudinal stiffness, PCFX3")
    if _v not in (None, ''):
        parts.append("Pressure dependency scalar = " + _one(_v))
    # Linear vertical deflection influence on lateral stiffness, PCFY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear vertical deflection influence on lateral stiffness, PCFY1")
    if _v not in (None, ''):
        parts.append("Deflection influence scalar = " + _one(_v))
    # Quadratic vertical deflection influence on lateral stiffness, PCFY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic vertical deflection influence on lateral stiffness, PCFY2")
    if _v not in (None, ''):
        parts.append("Deflection influence scalar = " + _one(_v))
    # Pressure dependency on longitudinal stiffness, PCFY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure dependency on longitudinal stiffness, PCFY3")
    if _v not in (None, ''):
        parts.append("Pressure dependency scalar = " + _one(_v))
    # Contact length square root term, Q_RA1：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact length square root term, Q_RA1")
    if _v not in (None, ''):
        parts.append("Length term scalar = " + _one(_v))
    # Contact length linear term, Q_RA2：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact length linear term, Q_RA2")
    if _v not in (None, ''):
        parts.append("Length term scalar = " + _one(_v))
    # Contact width root term, Q_RB1：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact width root term, Q_RB1")
    if _v not in (None, ''):
        parts.append("Width term scalar = " + _one(_v))
    # Contact width linear term, Q_RB2：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact width linear term, Q_RB2")
    if _v not in (None, ''):
        parts.append("Width term scalar = " + _one(_v))
    # Cfx shape factor, PCX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cfx shape factor, PCX1")
    if _v not in (None, ''):
        parts.append("Shape factor scalar = " + _one(_v))
    # Longitudinal friction at nominal normal load, PDX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal friction at nominal normal load, PDX1")
    if _v not in (None, ''):
        parts.append("Friction scalar = " + _one(_v))
    # Frictional variation with load, PDX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Frictional variation with load, PDX2")
    if _v not in (None, ''):
        parts.append("Friction variation scalar = " + _one(_v))
    # Frictional variation with camber, PDX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Frictional variation with camber, PDX3")
    if _v not in (None, ''):
        parts.append("Friction variation scalar = " + _one(_v))
    # Longitudinal curvature at nominal normal load, PEX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature at nominal normal load, PEX1")
    if _v not in (None, ''):
        parts.append("Curvature scalar = " + _one(_v))
    # Variation of curvature factor with load, PEX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of curvature factor with load, PEX2")
    if _v not in (None, ''):
        parts.append("Curvature variation scalar = " + _one(_v))
    # Variation of curvature factor with square of load, PEX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of curvature factor with square of load, PEX3")
    if _v not in (None, ''):
        parts.append("Curvature variation scalar = " + _one(_v))
    # Longitudinal curvature factor with slip, PEX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature factor with slip, PEX4")
    if _v not in (None, ''):
        parts.append("Curvature scalar = " + _one(_v))
    # Longitudinal slip stiffness at nominal normal load, PKX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal slip stiffness at nominal normal load, PKX1")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # Variation of slip stiffness with load, PKX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of slip stiffness with load, PKX2")
    if _v not in (None, ''):
        parts.append("Stiffness variation scalar = " + _one(_v))
    # Slip stiffness exponent factor, PKX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip stiffness exponent factor, PKX3")
    if _v not in (None, ''):
        parts.append("Slip stiffness scalar = " + _one(_v))
    # Horizontal shift in slip ratio at nominal normal load, PHX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal shift in slip ratio at nominal normal load, PHX1")
    if _v not in (None, ''):
        parts.append("Slip ratio shift scalar = " + _one(_v))
    # Variation of horizontal slip ratio with load, PHX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of horizontal slip ratio with load, PHX2")
    if _v not in (None, ''):
        parts.append("Slip variation scalar = " + _one(_v))
    # Vertical shift in load at nominal normal load, PVX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical shift in load at nominal normal load, PVX1")
    if _v not in (None, ''):
        parts.append("Load shift scalar = " + _one(_v))
    # Variation of vertical shift with load, PVX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of vertical shift with load, PVX2")
    if _v not in (None, ''):
        parts.append("Load variation scalar = " + _one(_v))
    # Linear variation of longitudinal slip stiffness with tire pressure, PPX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear variation of longitudinal slip stiffness with tire pressure, PPX1")
    if _v not in (None, ''):
        parts.append("Stiffness variation scalar = " + _one(_v))
    # Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2")
    if _v not in (None, ''):
        parts.append("Stiffness variation scalar = " + _one(_v))
    # Linear variation of peak longitudinal friction with tire pressure, PPX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear variation of peak longitudinal friction with tire pressure, PPX3")
    if _v not in (None, ''):
        parts.append("Friction variation scalar = " + _one(_v))
    # Quadratic variation of peak longitudinal friction with tire pressure, PPX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic variation of peak longitudinal friction with tire pressure, PPX4")
    if _v not in (None, ''):
        parts.append("Friction variation scalar = " + _one(_v))
    # Combined slip Fx slope factor reduction, RBX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined slip Fx slope factor reduction, RBX1")
    if _v not in (None, ''):
        parts.append("Combined slip longitudinal force slope factor reduction scalar = " + _one(_v))
    # Slip ratio Fx slope reduction variation, RBX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip ratio Fx slope reduction variation, RBX2")
    if _v not in (None, ''):
        parts.append("Slip ratio longitudinal force slope reduction variation scalar = " + _one(_v))
    # Camber influence on combined slip Fx stiffness, RBX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber influence on combined slip Fx stiffness, RBX3")
    if _v not in (None, ''):
        parts.append("Camber influence on combined slip longitudinal force stiffness scalar = " + _one(_v))
    # Shape factor for combined slip Fx reduction, RCX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Shape factor for combined slip Fx reduction, RCX1")
    if _v not in (None, ''):
        parts.append("Shape factor for combined slip longitudinal force reduction scalar = " + _one(_v))
    # Combined Fx curvature factor, REX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined Fx curvature factor, REX1")
    if _v not in (None, ''):
        parts.append("Combined longitudinal force curvature factor scalar = " + _one(_v))
    # Combined Fx curvature factor with load, REX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined Fx curvature factor with load, REX2")
    if _v not in (None, ''):
        parts.append("Combined longitudinal force curvature factor scalar = " + _one(_v))
    # Combined slip Fx shift factor reduction, RHX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined slip Fx shift factor reduction, RHX1")
    if _v not in (None, ''):
        parts.append("Combined slip longitudinal force slip factor scalar = " + _one(_v))
    # Vertical shift of overturning moment, QSX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical shift of overturning moment, QSX1")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Overturning moment due to camber, QSX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Overturning moment due to camber, QSX2")
    if _v not in (None, ''):
        parts.append("Overturning moment due to camber scalar = " + _one(_v))
    # Overturning moment due to Fy, QSX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Overturning moment due to Fy, QSX3")
    if _v not in (None, ''):
        parts.append("Overturning moment due to lateral force scalar = " + _one(_v))
    # Mx combined lateral force load and camber, QSX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx combined lateral force load and camber, QSX4")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx load effect due to lateral force and camber, QSX5：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx load effect due to lateral force and camber, QSX5")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx load effect due to B-factor, QSX6：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx load effect due to B-factor, QSX6")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to camber and load, QSX7：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to camber and load, QSX7")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to lateral force and load, QSX8：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to lateral force and load, QSX8")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to B-factor of lateral force and load, QSX9：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to B-factor of lateral force and load, QSX9")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to vertical force and camber, QSX10：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to vertical force and camber, QSX10")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to B-factor of vertical force and camber, QSX11：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to B-factor of vertical force and camber, QSX11")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to squared camber, QSX12：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to squared camber, QSX12")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to lateral force, QSX13：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to lateral force, QSX13")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to lateral force with camber, QSX14：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to lateral force with camber, QSX14")
    if _v not in (None, ''):
        parts.append("Overturning moment scalar = " + _one(_v))
    # Mx due to inflation pressure, PPMX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to inflation pressure, PPMX1")
    if _v not in (None, ''):
        parts.append("Overturning moment due to pressure scalar = " + _one(_v))
    # Cfy shape factor for lateral force, PCY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cfy shape factor for lateral force, PCY1")
    if _v not in (None, ''):
        parts.append("Lateral force shape factor scalar = " + _one(_v))
    # Lateral friction muy, PDY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral friction muy, PDY1")
    if _v not in (None, ''):
        parts.append("Lateral friction scalar = " + _one(_v))
    # Lateral friction variation of muy with load, PDY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral friction variation of muy with load, PDY2")
    if _v not in (None, ''):
        parts.append("Lateral friction variation scalar = " + _one(_v))
    # Lateral friction variation of muy with squared camber, PDY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral friction variation of muy with squared camber, PDY3")
    if _v not in (None, ''):
        parts.append("Lateral friction variation scalar = " + _one(_v))
    # Efy lateral curvature at nominal force FZNOM, PEY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy lateral curvature at nominal force FZNOM, PEY1")
    if _v not in (None, ''):
        parts.append("Lateral curvature at nominal force scalar = " + _one(_v))
    # Efy curvature variation with load, PEY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature variation with load, PEY2")
    if _v not in (None, ''):
        parts.append("Lateral curvature variation scalar = " + _one(_v))
    # Efy curvature constant camber dependency, PEY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature constant camber dependency, PEY3")
    if _v not in (None, ''):
        parts.append("Lateral curvature constant scalar = " + _one(_v))
    # Efy curvature variation with camber, PEY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature variation with camber, PEY4")
    if _v not in (None, ''):
        parts.append("Lateral curvature variation scalar = " + _one(_v))
    # Efy curvature variation with camber squared, PEY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature variation with camber squared, PEY5")
    if _v not in (None, ''):
        parts.append("Lateral curvature variation scalar = " + _one(_v))
    # Maximum KFy/FZNOM stiffness, PKY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum KFy/FZNOM stiffness, PKY1")
    if _v not in (None, ''):
        parts.append("Maximum stiffness scalar = " + _one(_v))
    # Load at maximum KFy/FZNOM stiffness, PKY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Load at maximum KFy/FZNOM stiffness, PKY2")
    if _v not in (None, ''):
        parts.append("Load scalar = " + _one(_v))
    # KFy/FZNOM stiffness variation with camber, PKY3：要填值或数据，取实例值或占位符
    _v = _get(values, "KFy/FZNOM stiffness variation with camber, PKY3")
    if _v not in (None, ''):
        parts.append("Stiffness variation scalar = " + _one(_v))
    # KFy curvature, PKY4：要填值或数据，取实例值或占位符
    _v = _get(values, "KFy curvature, PKY4")
    if _v not in (None, ''):
        parts.append("Lateral force stiffness curvature scalar = " + _one(_v))
    # Variation of peak stiffness with squared camber, PKY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of peak stiffness with squared camber, PKY5")
    if _v not in (None, ''):
        parts.append("Stiffness variation scalar = " + _one(_v))
    # Fy camber stiffness factor, PKY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy camber stiffness factor, PKY6")
    if _v not in (None, ''):
        parts.append("Lateral force camber stiffness factor scalar = " + _one(_v))
    # Camber stiffness vertical load dependency, PKY7：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness vertical load dependency, PKY7")
    if _v not in (None, ''):
        parts.append("Stiffness scalar = " + _one(_v))
    # SHY horizontal shift at FZNOM, PHY1：要填值或数据，取实例值或占位符
    _v = _get(values, "SHY horizontal shift at FZNOM, PHY1")
    if _v not in (None, ''):
        parts.append("Horizontal shift at nominal force scalar = " + _one(_v))
    # SHY variation with load, PHY2：要填值或数据，取实例值或占位符
    _v = _get(values, "SHY variation with load, PHY2")
    if _v not in (None, ''):
        parts.append("Horizontal shift variation scalar = " + _one(_v))
    # Svy/Fz vertical shift at FZNOM, PVY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz vertical shift at FZNOM, PVY1")
    if _v not in (None, ''):
        parts.append("Vertical shift at nominal force scalar = " + _one(_v))
    # Svy/Fz variation with load, PVY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz variation with load, PVY2")
    if _v not in (None, ''):
        parts.append("Vertical shift variation with load scalar = " + _one(_v))
    # Svy/Fz variation with camber, PVY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz variation with camber, PVY3")
    if _v not in (None, ''):
        parts.append("Vertical shift variation with camber scalar = " + _one(_v))
    # Svy/Fz variation with load and camber, PVY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz variation with load and camber, PVY4")
    if _v not in (None, ''):
        parts.append("Vertical shift variation with load and camber scalar = " + _one(_v))
    # Cornering stiffness variation with inflation pressure, PPY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness variation with inflation pressure, PPY1")
    if _v not in (None, ''):
        parts.append("Stiffness variation with pressure scalar = " + _one(_v))
    # Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2")
    if _v not in (None, ''):
        parts.append("Stiffness variation with pressure scalar = " + _one(_v))
    # Linear inflation pressure on peak lateral friction, PPY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear inflation pressure on peak lateral friction, PPY3")
    if _v not in (None, ''):
        parts.append("Pressure scalar = " + _one(_v))
    # Quadratic inflation pressure on peak lateral friction, PPY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic inflation pressure on peak lateral friction, PPY4")
    if _v not in (None, ''):
        parts.append("Pressure scalar = " + _one(_v))
    # Inflation pressure effect on camber stiffness, PPY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Inflation pressure effect on camber stiffness, PPY5")
    if _v not in (None, ''):
        parts.append("Pressure scalar = " + _one(_v))
    # Combined Fy reduction slope factor, RBY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined Fy reduction slope factor, RBY1")
    if _v not in (None, ''):
        parts.append("Combined lateral force reduction slope factor scalar = " + _one(_v))
    # Fy slope reduction with slip angle, RBY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy slope reduction with slip angle, RBY2")
    if _v not in (None, ''):
        parts.append("Lateral force slope reduction with slip angle scalar = " + _one(_v))
    # Fy shift reduction with slip angle, RBY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy shift reduction with slip angle, RBY3")
    if _v not in (None, ''):
        parts.append("Lateral force shift reduction with slip angle scalar = " + _one(_v))
    # Fy combined stiffness variation from camber, RBY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined stiffness variation from camber, RBY4")
    if _v not in (None, ''):
        parts.append("Lateral force combined stiffness variation from camber scalar = " + _one(_v))
    # Fy combined reduction shape factor, RCY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined reduction shape factor, RCY1")
    if _v not in (None, ''):
        parts.append("Lateral force combined reduction shape factor scalar = " + _one(_v))
    # Fy combined curvature factor, REY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined curvature factor, REY1")
    if _v not in (None, ''):
        parts.append("Lateral force combined curvature factor scalar = " + _one(_v))
    # Fy combined curvature factor with load, REY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined curvature factor with load, REY2")
    if _v not in (None, ''):
        parts.append("Lateral force combined curvature factor with load scalar = " + _one(_v))
    # Fy combined reduction shift factor, RHY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined reduction shift factor, RHY1")
    if _v not in (None, ''):
        parts.append("Lateral force combined reduction shift factor scalar = " + _one(_v))
    # Fy combined reduction shift factor with load, RHY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined reduction shift factor with load, RHY2")
    if _v not in (None, ''):
        parts.append("Lateral force combined reduction shift factor with load scalar = " + _one(_v))
    # Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1")
    if _v not in (None, ''):
        parts.append("Slip ratio slide force at nominal force scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with load, RVY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with load, RVY2")
    if _v not in (None, ''):
        parts.append("Side force variation with load scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with camber, RVY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with camber, RVY3")
    if _v not in (None, ''):
        parts.append("Side force variation with camber scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with slip angle, RVY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with slip angle, RVY4")
    if _v not in (None, ''):
        parts.append("Side force variation with slip angle scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with slip ratio, RVY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with slip ratio, RVY5")
    if _v not in (None, ''):
        parts.append("Side force variation with slip ratio scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6")
    if _v not in (None, ''):
        parts.append("Side force variation with slip ratio arctangent scalar = " + _one(_v))
    # Torque resistance coefficient, QSY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance coefficient, QSY1")
    if _v not in (None, ''):
        parts.append("Torque resistance scalar = " + _one(_v))
    # Torque resistance due to Fx, QSY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to Fx, QSY2")
    if _v not in (None, ''):
        parts.append("Torque resistance due to longitudinal force scalar = " + _one(_v))
    # Torque resistance due to speed, QSY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to speed, QSY3")
    if _v not in (None, ''):
        parts.append("Torque resistance due to speed scalar = " + _one(_v))
    # Torque resistance due to speed^4, QSY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to speed^4, QSY4")
    if _v not in (None, ''):
        parts.append("Torque resistance due to speed scalar = " + _one(_v))
    # Torque resistance due to square of camber, QSY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to square of camber, QSY5")
    if _v not in (None, ''):
        parts.append("Torque resistance due to camber scalar = " + _one(_v))
    # Torque resistance due to square of camber and load, QSY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to square of camber and load, QSY6")
    if _v not in (None, ''):
        parts.append("Torque resistance due to camber and load scalar = " + _one(_v))
    # Torque resistance due to load, QSY7：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to load, QSY7")
    if _v not in (None, ''):
        parts.append("Torque resistance due to load scalar = " + _one(_v))
    # Torque resistance due to pressure, QSY8：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to pressure, QSY8")
    if _v not in (None, ''):
        parts.append("Torque resistance due to pressure scalar = " + _one(_v))
    # Trail slope factor for trail Bpt at FZNOM, QBZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Trail slope factor for trail Bpt at FZNOM, QBZ1")
    if _v not in (None, ''):
        parts.append("Trail slope factor at nominal force scalar = " + _one(_v))
    # Bpt slope variation with load, QBZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with load, QBZ2")
    if _v not in (None, ''):
        parts.append("Slope variation with load scalar = " + _one(_v))
    # Bpt slope variation with square of load, QBZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with square of load, QBZ3")
    if _v in (None, ''):
        parts.append("Slope variation with load = 0")
    else:
        parts.append("Slope variation with load = " + _one(_v))
    # Bpt slope variation with camber, QBZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with camber, QBZ4")
    if _v not in (None, ''):
        parts.append("Slope variation with camber scalar = " + _one(_v))
    # Bpt slope variation with absolute value of camber, QBZ5：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with absolute value of camber, QBZ5")
    if _v not in (None, ''):
        parts.append("Slope variation with camber scalar = " + _one(_v))
    # Bpt slope variation with square of camber, QBZ6：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with square of camber, QBZ6")
    if _v not in (None, ''):
        parts.append("Slope variation with camber scalar = " + _one(_v))
    # Br of Mzr slope scaling factor, QBZ9：要填值或数据，取实例值或占位符
    _v = _get(values, "Br of Mzr slope scaling factor, QBZ9")
    if _v not in (None, ''):
        parts.append("Slope scaling factor scalar = " + _one(_v))
    # Br of Mzr cornering stiffness factor, QBZ10：要填值或数据，取实例值或占位符
    _v = _get(values, "Br of Mzr cornering stiffness factor, QBZ10")
    if _v not in (None, ''):
        parts.append("Cornering stiffness factor scalar = " + _one(_v))
    # Cpt pneumatic trail shape factor, QCZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cpt pneumatic trail shape factor, QCZ1")
    if _v not in (None, ''):
        parts.append("Pneumatic trail shape factor scalar = " + _one(_v))
    # Dpt peak trail, QDZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail, QDZ1")
    if _v not in (None, ''):
        parts.append("Peak trail scalar = " + _one(_v))
    # Dpt peak trail variation with load, QDZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail variation with load, QDZ2")
    if _v not in (None, ''):
        parts.append("Peak trail variation with load scalar = " + _one(_v))
    # Dpt peak trail variation with camber, QDZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail variation with camber, QDZ3")
    if _v not in (None, ''):
        parts.append("Peak trail variation with camber scalar = " + _one(_v))
    # Dpt peak trail variation with square of camber, QDZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail variation with square of camber, QDZ4")
    if _v not in (None, ''):
        parts.append("Peak trail variation with camber scalar = " + _one(_v))
    # Dmr peak residual torque, QDZ6：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque, QDZ6")
    if _v not in (None, ''):
        parts.append("Peak residual torque scalar = " + _one(_v))
    # Dmr peak residual torque variation with load, QDZ7：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with load, QDZ7")
    if _v not in (None, ''):
        parts.append("Peak residual torque variation with load scalar = " + _one(_v))
    # Dmr peak residual torque variation with camber, QDZ8：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with camber, QDZ8")
    if _v not in (None, ''):
        parts.append("Peak residual torque variation with camber scalar = " + _one(_v))
    # Dmr peak residual torque variation with camber and load, QDZ9：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with camber and load, QDZ9")
    if _v not in (None, ''):
        parts.append("Peak residual torque variation with camber and load scalar = " + _one(_v))
    # Dmr peak residual torque variation with square of camber, QDZ10：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with square of camber, QDZ10")
    if _v not in (None, ''):
        parts.append("Peak residual torque variation with camber scalar = " + _one(_v))
    # Dmr peak residual torque variation with square of load, QDZ11：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with square of load, QDZ11")
    if _v not in (None, ''):
        parts.append("Peak residual torque variation with load scalar = " + _one(_v))
    # Ept trail curvature at FZNOM, QEZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept trail curvature at FZNOM, QEZ1")
    if _v not in (None, ''):
        parts.append("Trail curvature at nominal force scalar = " + _one(_v))
    # Ept variation with load, QEZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with load, QEZ2")
    if _v not in (None, ''):
        parts.append("Trail curvature variation with load scalar = " + _one(_v))
    # Ept variation with square of load, QEZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with square of load, QEZ3")
    if _v not in (None, ''):
        parts.append("Trail curvature variation with load scalar = " + _one(_v))
    # Ept variation with sign of alpha-t, QEZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with sign of alpha-t, QEZ4")
    if _v not in (None, ''):
        parts.append("Trail curvature variation scalar = " + _one(_v))
    # Ept variation with sign of alpha-t and camber, QEZ5：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with sign of alpha-t and camber, QEZ5")
    if _v not in (None, ''):
        parts.append("Variation scalar = " + _one(_v))
    # Sht horizontal trail shift at FZNOM, QHZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht horizontal trail shift at FZNOM, QHZ1")
    if _v not in (None, ''):
        parts.append("Horizontal trail shift at nominal load scalar = " + _one(_v))
    # Sht variation with load, QHZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht variation with load, QHZ2")
    if _v not in (None, ''):
        parts.append("Horizontal trail shift variation with load scalar = " + _one(_v))
    # Sht variation with camber, QHZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht variation with camber, QHZ3")
    if _v not in (None, ''):
        parts.append("Horizontal trail shift variation with camber scalar = " + _one(_v))
    # Sht variation with load and camber, QHZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht variation with load and camber, QHZ4")
    if _v not in (None, ''):
        parts.append("Horizontal trail shift variation with load and camber scalar = " + _one(_v))
    # Inflation pressure influence on trail length, PPZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Inflation pressure influence on trail length, PPZ1")
    if _v not in (None, ''):
        parts.append("Pressure influence on trail length scalar = " + _one(_v))
    # Inflation pressure influence on residual aligning torque, PPZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Inflation pressure influence on residual aligning torque, PPZ2")
    if _v not in (None, ''):
        parts.append("Pressure influence on aligning torque scalar = " + _one(_v))
    # Nominal value of s/R0: effect of Fx on Mz, SSZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal value of s/R0: effect of Fx on Mz, SSZ1")
    if _v not in (None, ''):
        parts.append("Effect of longitudinal force on aligning torque scalar = " + _one(_v))
    # s/R0 variation with lateral to nominal force ratio, SSZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "s/R0 variation with lateral to nominal force ratio, SSZ2")
    if _v not in (None, ''):
        parts.append("Variation with lateral to nominal force ratio scalar = " + _one(_v))
    # s/R0 variation with camber, SSZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "s/R0 variation with camber, SSZ3")
    if _v not in (None, ''):
        parts.append("Variation with camber scalar = " + _one(_v))
    # s/R0 variation with camber and load, SSZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "s/R0 variation with camber and load, SSZ4")
    if _v not in (None, ''):
        parts.append("Variation with camber and load scalar = " + _one(_v))
    # Fx peak reduction due to spin, PDXP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fx peak reduction due to spin, PDXP1")
    if _v not in (None, ''):
        parts.append("Longitudinal force peak reduction due to spin scalar = " + _one(_v))
    # Fx peak reduction due to spin with varying load, PDXP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fx peak reduction due to spin with varying load, PDXP2")
    if _v not in (None, ''):
        parts.append("Longitudinal force peak reduction due to spin scalar = " + _one(_v))
    # Fx peak reduction due to spin with slip ratio, PDXP3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fx peak reduction due to spin with slip ratio, PDXP3")
    if _v not in (None, ''):
        parts.append("Longitudinal force peak reduction due to spin scalar = " + _one(_v))
    # Cornering stiffness reduction due to spin, PKYP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness reduction due to spin, PKYP1")
    if _v not in (None, ''):
        parts.append("Stiffness reduction due to spin scalar = " + _one(_v))
    # Fy peak reduction due to spin, PDYP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to spin, PDYP1")
    if _v not in (None, ''):
        parts.append("Lateral force peak reduction due to spin scalar = " + _one(_v))
    # Fy peak reduction due to spin with varying load, PDYP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to spin with varying load, PDYP2")
    if _v not in (None, ''):
        parts.append("Lateral force peak reduction due to spin scalar = " + _one(_v))
    # Fy peak reduction due to spin with slip angle, PDYP3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to spin with slip angle, PDYP3")
    if _v not in (None, ''):
        parts.append("Lateral force peak reduction due to spin scalar = " + _one(_v))
    # Fy peak reduction due to square root of spin, PDYP4：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to square root of spin, PDYP4")
    if _v not in (None, ''):
        parts.append("Lateral force peak reduction due to spin scalar = " + _one(_v))
    # Fy vs. slip angle response lateral shift limit, PHYP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response lateral shift limit, PHYP1")
    if _v not in (None, ''):
        parts.append("Lateral force versus slip angle response scalar = " + _one(_v))
    # Fy vs. slip angle response max lateral shift limit, PHYP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response max lateral shift limit, PHYP2")
    if _v not in (None, ''):
        parts.append("Lateral force versus slip angle response scalar = " + _one(_v))
    # Fy vs. slip angle response max lateral shift limit with load, PHYP3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response max lateral shift limit with load, PHYP3")
    if _v not in (None, ''):
        parts.append("Lateral force versus slip angle response scalar = " + _one(_v))
    # Fy vs. slip angle response lateral shift curvature factor, PHYP4：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response lateral shift curvature factor, PHYP4")
    if _v not in (None, ''):
        parts.append("Lateral force versus slip angle response scalar = " + _one(_v))
    # Camber stiffness reduction due to spin, PECP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness reduction due to spin, PECP1")
    if _v not in (None, ''):
        parts.append("Camber stiffness reduction scalar = " + _one(_v))
    # Camber stiffness reduction due to spin with load, PECP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness reduction due to spin with load, PECP2")
    if _v not in (None, ''):
        parts.append("Camber stiffness reduction scalar = " + _one(_v))
    # Turn slip pneumatic trail reduction factor, QDTP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip pneumatic trail reduction factor, QDTP1")
    if _v not in (None, ''):
        parts.append("Turn slip pneumatic trail reduction factor scalar = " + _one(_v))
    # Turn moment for constant turning and zero longitudinal speed, QCRP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn moment for constant turning and zero longitudinal speed, QCRP1")
    if _v not in (None, ''):
        parts.append("Turn moment for constant turning scalar = " + _one(_v))
    # Turn slip moment increase with spin at 90deg slip angle, QCRP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip moment increase with spin at 90deg slip angle, QCRP2")
    if _v not in (None, ''):
        parts.append("Turn slip moment scalar = " + _one(_v))
    # Residual spin torque reduction from side slip, QBRP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Residual spin torque reduction from side slip, QBRP1")
    if _v not in (None, ''):
        parts.append("Residual spin torque reduction scalar = " + _one(_v))
    # Turn slip moment peak magnitude, QDRP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip moment peak magnitude, QDRP1")
    if _v not in (None, ''):
        parts.append("Turn slip moment peak magnitude scalar = " + _one(_v))
    # Turn slip moment curvature, QDRP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip moment curvature, QDRP2")
    if _v not in (None, ''):
        parts.append("Turn slip moment curvature scalar = " + _one(_v))

