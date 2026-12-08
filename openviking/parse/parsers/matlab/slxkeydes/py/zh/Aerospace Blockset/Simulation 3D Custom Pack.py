# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Custom_Pack.md
"""块描述：Simulation 3D Custom Pack（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Custom Pack"
TITLE = "Simulation 3D Custom Pack"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Custom_Pack.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为自定义飞行器生成平移和旋转信息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simulation 3D Custom Pack 模块为 Type 设置为 Custom 的 Simulation 3D Aircraft 模块创建平移和旋转信息。使用 Simulation 3D Custom Pack 模块向 Simulation 3D Aircraft 模块的 Translation 和 Rotation 输入端口提供平移和旋转信息。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Body_T", "input", "机体平移 1-by-3 matrix"),
    ("Engine1_T", "input", "发动机 1 平移 1-by-3 matrix"),
    ("Engine1_Prop_T", "input", "Engine 1 螺旋桨平移 1-by-3 matrix"),
    ("Engine2_T", "input", "发动机 2 平移 1-by-3 matrix"),
    ("Engine2_Prop_T", "input", "Engine 2 螺旋桨平移 1-by-3 matrix"),
    ("Engine3_T", "input", "发动机 3 平移 1-by-3 matrix"),
    ("Engine3_Prop_T", "input", "Engine 3 螺旋桨平移 1-by-3 matrix"),
    ("Engine4_T", "input", "发动机 4 平移 1-by-3 matrix"),
    ("Engine4_Prop_T", "input", "Engine 4 螺旋桨平移 1-by-3 matrix"),
    ("Engine5_T", "input", "Engine 5 平移 1-by-3 matrix"),
    ("Engine5_Prop_T", "input", "Engine 5 螺旋桨平移 1-by-3 matrix"),
    ("Engine6_T", "input", "Engine 6 平移 1-by-3 matrix"),
    ("Engine6_Prop_T", "input", "发动机 6 平移 1-by-3 matrix"),
    ("Engine7_T", "input", "发动机 7 平移 1-by-3 matrix"),
    ("Engine7_Prop_T", "input", "发动机 7 螺旋桨平移 1-by-3 matrix"),
    ("Engine8_T", "input", "发动机 8 平移 1-by-3 matrix"),
    ("Engine8_Prop_T", "input", "发动机 8 螺旋桨平移 1-by-3 matrix"),
    ("Engine9_T", "input", "发动机 9 平移 1-by-3 matrix"),
    ("Engine9_Prop_T", "input", "发动机 9 螺旋桨平移 1-by-3 matrix"),
    ("Engine10_T", "input", "发动机 10 平移 1-by-3 matrix"),
    ("Engine10_Prop_T", "input", "发动机 10 螺旋桨平移 1-by-3 matrix"),
    ("Engine11_T", "input", "发动机 11 平移 1-by-3 matrix"),
    ("Engine11_Prop_T", "input", "发动机 11 螺旋桨平移 1-by-3 matrix"),
    ("Engine12_T", "input", "发动机 12 平移 1-by-3 matrix"),
    ("Engine12_Prop_T", "input", "发动机 12 螺旋桨平移 1-by-3 matrix"),
    ("Engine13_T", "input", "发动机 13 平移 1-by-3 matrix"),
    ("Engine13_Prop_T", "input", "发动机 13 螺旋桨平移 1-by-3 matrix"),
    ("Engine14_T", "input", "发动机 14 平移 1-by-3 matrix"),
    ("Engine14_Prop_T", "input", "发动机 14 螺旋桨平移 1-by-3 matrix"),
    ("Engine15_T", "input", "发动机 15 平移 1-by-3 matrix"),
    ("Engine15_Prop_T", "input", "发动机 15 螺旋桨平移 1-by-3 matrix"),
    ("Engine16_T", "input", "发动机 16 平移 1-by-3 matrix"),
    ("Engine16_Prop_T", "input", "发动机 16 螺旋桨平移 1-by-3 matrix"),
    ("Wing1_T", "input", "机翼 1 平移 1-by-3 matrix"),
    ("Wing1_Left_Flap_T", "input", "机翼 1 左襟翼平移 1-by-3 matrix"),
    ("Wing1_Right_Flap_T", "input", "机翼 1 右襟翼平移 1-by-3 matrix"),
    ("Wing1_Left_Aileron_T", "input", "机翼 1 左副翼平移 1-by-3 matrix"),
    ("Wing1_Right_Aileron_T", "input", "机翼 1 右副翼平移 1-by-3 matrix"),
    ("Wing1_Left_Spoiler_T", "input", "机翼 1 左扰流板平移 1-by-3 matrix"),
    ("Wing1_Right_Spoiler_T", "input", "机翼 1 右扰流板平移 1-by-3 matrix"),
    ("Wing2_T", "input", "机翼 2 平移 1-by-3 matrix"),
    ("Wing2_Left_Flap_T", "input", "机翼 2 左襟翼平移 1-by-3 matrix"),
    ("Wing2_Right_Flap_T", "input", "机翼 2 右襟翼平移 1-by-3 matrix"),
    ("Horizontal_Stab_T", "input", "水平安定面平移 1-by-3 matrix"),
    ("Left_Elevator_T", "input", "左升降舵平移 1-by-3 matrix"),
    ("Right_Elevator_T", "input", "右升降舵平移 1-by-3 matrix"),
    ("Left_Rudder_T", "input", "左方向舵平移 1-by-3 matrix"),
    ("Right_Rudder_T", "input", "右方向舵平移 1-by-3 matrix"),
    ("Nose_Gear_T", "input", "前起落架平移 1-by-3 matrix"),
    ("Nose_Wheel_T", "input", "前轮平移 1-by-3 matrix"),
    ("Nose_Gear_Door_T", "input", "前起落架舱门平移 1-by-3 matrix"),
    ("Left_Gear_T", "input", "左起落架平移 1-by-3 matrix"),
    ("Left_Wheel_T", "input", "左轮平移 1-by-3 matrix"),
    ("Left_Gear_Door_T", "input", "左起落架舱门平移 1-by-3 matrix"),
    ("Right_Gear_T", "input", "右起落架平移 1-by-3 matrix"),
    ("Right_Wheel_T", "input", "右轮平移 1-by-3 matrix"),
    ("Right_Gear_Door_T", "input", "右起落架舱门平移 1-by-3 matrix"),
    ("Body_R", "input", "机体旋转 1-by-3 matrix"),
    ("Engine1_R", "input", "发动机 1 旋转 1-by-3 matrix"),
    ("Engine1_Prop_R", "input", "发动机 1 螺旋桨旋转 1-by-3 matrix"),
    ("Engine2_R", "input", "发动机 2 旋转 1-by-3 matrix"),
    ("Engine2_Prop_R", "input", "发动机 2 螺旋桨旋转 1-by-3 matrix"),
    ("Engine3_R", "input", "发动机 3 旋转 1-by-3 matrix"),
    ("Engine3_Prop_R", "input", "发动机 3 螺旋桨旋转 1-by-3 matrix"),
    ("Engine4_R", "input", "发动机 4 平移 1-by-3 matrix"),
    ("Engine4_Prop_R", "input", "发动机 4 螺旋桨旋转 1-by-3 matrix"),
    ("Engine5_R", "input", "发动机 5 旋转 1-by-3 matrix"),
    ("Engine5_Prop_R", "input", "发动机 5 螺旋桨旋转 1-by-3 matrix"),
    ("Engine6_R", "input", "发动机 6 旋转 1-by-3 matrix"),
    ("Engine6_Prop_R", "input", "Engine 6 螺旋桨旋转 1-by-3 matrix"),
    ("Engine7_R", "input", "Engine 7 旋转 1-by-3 matrix"),
    ("Engine7_Prop_R", "input", "Engine 7 螺旋桨旋转 1-by-3 matrix"),
    ("Engine8_R", "input", "Engine 8 旋转 1-by-3 matrix"),
    ("Engine8_Prop_R", "input", "Engine 8 螺旋桨旋转 1-by-3 matrix"),
    ("Engine9_R", "input", "Engine 9 旋转 1-by-3 matrix"),
    ("Engine9_Prop_R", "input", "Engine 9 螺旋桨旋转 1-by-3 matrix"),
    ("Engine10_R", "input", "Engine 10 旋转 1-by-3 matrix"),
    ("Engine10_Prop_R", "input", "Engine 10 螺旋桨旋转 1-by-3 matrix"),
    ("Engine11_R", "input", "Engine 11 旋转 1-by-3 matrix"),
    ("Engine11_Prop_R", "input", "Engine 11 螺旋桨旋转 1-by-3 matrix"),
    ("Engine12_R", "input", "Engine 12 旋转 1-by-3 matrix"),
    ("Engine12_Prop_R", "input", "Engine 12 螺旋桨旋转 1-by-3 matrix"),
    ("Engine13_R", "input", "Engine 13 旋转 1-by-3 matrix"),
    ("Engine13_Prop_R", "input", "Engine 13 螺旋桨旋转 1-by-3 matrix"),
    ("Engine14_R", "input", "Engine 14 旋转 1-by-3 matrix"),
    ("Engine14_Prop_R", "input", "Engine 14 螺旋桨旋转 1-by-3 matrix"),
    ("Engine15_R", "input", "Engine 15 旋转 1-by-3 matrix"),
    ("Engine15_Prop_R", "input", "Engine 15 螺旋桨旋转 1-by-3 matrix"),
    ("Engine16_R", "input", "Engine 16 旋转 1-by-3 matrix"),
    ("Engine16_Prop_R", "input", "Engine 16 螺旋桨旋转 1-by-3 matrix"),
    ("Wing1_R", "input", "Wing 1 旋转 1-by-3 matrix"),
    ("Wing1_Left_Flap_R", "input", "Wing 1 左襟翼旋转 1-by-3 matrix"),
    ("Wing1_Right_Flap_R", "input", "Wing 1 右襟翼旋转 1-by-3 matrix"),
    ("Wing1_Left_Aileron_R", "input", "Wing 1 左副翼旋转 1-by-3 matrix"),
    ("Wing1_Right_Aileron_R", "input", "Wing 1 右副翼旋转 1-by-3 matrix"),
    ("Wing1_Left_Spoiler_R", "input", "Wing 1 左扰流板旋转 1-by-3 matrix"),
    ("Wing1_Right_Spoiler_R", "input", "Wing 1 右扰流板旋转 1-by-3 matrix"),
    ("Wing2_R", "input", "Wing 2 旋转 1-by-3 matrix"),
    ("Wing2_Left_Flap_R", "input", "Wing 2 左襟翼旋转 1-by-3 matrix"),
    ("Wing2_Right_Flap_R", "input", "Wing 2 右襟翼旋转 1-by-3 matrix"),
    ("Horizontal_Stab_R", "input", "水平安定面旋转 1-by-3 matrix"),
    ("Left_Elevator_R", "input", "左升降舵旋转 1-by-3 matrix"),
    ("Right_Elevator_R", "input", "右升降舵旋转 1-by-3 matrix"),
    ("Left_Rudder_R", "input", "左方向舵旋转 1-by-3 matrix"),
    ("Right_Rudder_R", "input", "右方向舵旋转 1-by-3 matrix"),
    ("Nose_Gear_R", "input", "前起落架旋转 1-by-3 matrix"),
    ("Nose_Wheel_R", "input", "前轮旋转 1-by-3 matrix"),
    ("Nose_Gear_Door_R", "input", "前起落架舱门旋转 1-by-3 matrix"),
    ("Left_Gear_R", "input", "左起落架旋转 1-by-3 matrix"),
    ("Left_Wheel_R", "input", "左轮旋转 1-by-3 matrix"),
    ("Left_Gear_Door_R", "input", "左起落架舱门旋转 1-by-3 matrix"),
    ("Right_Gear_R", "input", "右起落架旋转 1-by-3 matrix"),
    ("Right_Wheel_R", "input", "右轮旋转 1-by-3 matrix"),
    ("Right_Gear_Door_R", "input", "右起落架舱门旋转 1-by-3 matrix"),
    ("Translation", "output", "飞机平移 57 -by- 3 array"),
    ("Rotation", "output", "飞机旋转 57 -by- 3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Engine 1 translation", "Engine 1 translation", "用于启用 Engine1_T 输入端口的选项", "toggle", "off"),
    ("Engine 1 propeller translation", "Engine 1 propeller translation", "用于启用 Engine1_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 2 translation", "Engine 2 translation", "用于启用 Engine2_T 输入端口的选项", "toggle", "off"),
    ("Engine 2 propeller translation", "Engine 2 propeller translation", "用于启用 Engine2_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 3 translation", "Engine 3 translation", "用于启用 Engine3_T 输入端口的选项", "toggle", "off"),
    ("Engine 3 propeller translation", "Engine 3 propeller translation", "用于启用 Engine3_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 4 translation", "Engine 4 translation", "用于启用 Engine4_T 输入端口的选项", "toggle", "off"),
    ("Engine 4 propeller translation", "Engine 4 propeller translation", "用于启用 Engine4_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 5 translation", "Engine 5 translation", "用于启用 Engine5_T 输入端口的选项", "toggle", "off"),
    ("Engine 5 propeller translation", "Engine 5 propeller translation", "用于启用 Engine5_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 6 translation", "Engine 6 translation", "用于启用 Engine6_T 输入端口的选项", "toggle", "off"),
    ("Engine 6 propeller translation", "Engine 6 propeller translation", "用于启用 Engine6_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 7 translation", "Engine 7 translation", "用于启用 Engine7_T 输入端口的选项", "toggle", "off"),
    ("Engine 7 propeller translation", "Engine 7 propeller translation", "用于启用 Engine7_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 8 translation", "Engine 8 translation", "用于启用 Engine8_T 输入端口的选项", "toggle", "off"),
    ("Engine 8 propeller translation", "Engine 8 propeller translation", "用于启用 Engine8_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 9 translation", "Engine 9 translation", "用于启用 Engine9_T 输入端口的选项", "toggle", "off"),
    ("Engine 9 propeller translation", "Engine 9 propeller translation", "用于启用 Engine9_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 10 translation", "Engine 10 translation", "用于启用 Engine10_T 输入端口的选项", "toggle", "off"),
    ("Engine 10 propeller translation", "Engine 10 propeller translation", "用于启用 Engine10_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 11 translation", "Engine 11 translation", "用于启用 Engine11_T 输入端口的选项", "toggle", "off"),
    ("Engine 11 propeller translation", "Engine 11 propeller translation", "用于启用 Engine11_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 12 translation", "Engine 12 translation", "用于启用 Engine12_T 输入端口的选项", "toggle", "off"),
    ("Engine 12 propeller translation", "Engine 12 propeller translation", "用于启用 Engine12_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 13 translation", "Engine 13 translation", "用于启用 Engine13_T 输入端口的选项", "toggle", "off"),
    ("Engine 13 propeller translation", "Engine 13 propeller translation", "用于启用 Engine13_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 14 translation", "Engine 14 translation", "用于启用 Engine14_T 输入端口的选项", "toggle", "off"),
    ("Engine 14 propeller translation", "Engine 14 propeller translation", "用于启用 Engine14_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 15 translation", "Engine 15 translation", "用于启用 Engine15_T 输入端口的选项", "toggle", "off"),
    ("Engine 15 propeller translation", "Engine 15 propeller translation", "用于启用 Engine15_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 16 translation", "Engine 16 translation", "用于启用 Engine16_T 输入端口的选项", "toggle", "off"),
    ("Engine 16 propeller translation", "Engine 16 propeller translation", "用于启用 Engine16_Prop_T 输入端口的选项", "toggle", "off"),
    ("Engine 1 rotation", "Engine 1 rotation", "用于启用 Engine1_R 输入端口的选项", "toggle", "off"),
    ("Engine 1 propeller rotation", "Engine 1 propeller rotation", "用于启用 Engine1_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 2 rotation", "Engine 2 rotation", "用于启用 Engine2_R 输入端口的选项", "toggle", "off"),
    ("Engine 2 propeller rotation", "Engine 2 propeller rotation", "用于启用 Engine2_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 3 rotation", "Engine 3 rotation", "用于启用 Engine3_R 输入端口的选项", "toggle", "off"),
    ("Engine 3 propeller rotation", "Engine 3 propeller rotation", "用于启用 Engine3_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 4 rotation", "Engine 4 rotation", "用于启用 Engine4_R 输入端口的选项", "toggle", "off"),
    ("Engine 4 propeller rotation", "Engine 4 propeller rotation", "用于启用 Engine4_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 5 rotation", "Engine 5 rotation", "用于启用 Engine5_R 输入端口的选项", "toggle", "off"),
    ("Engine 5 propeller rotation", "Engine 5 propeller rotation", "用于启用 Engine5_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 6 rotation", "Engine 6 rotation", "用于启用 Engine6_R 输入端口的选项", "toggle", "off"),
    ("Engine 6 propeller rotation", "Engine 6 propeller rotation", "用于启用 Engine6_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 7 rotation", "Engine 7 rotation", "用于启用 Engine7_R 输入端口的选项", "toggle", "off"),
    ("Engine 7 propeller rotation", "Engine 7 propeller rotation", "用于启用 Engine7_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 8 rotation", "Engine 8 rotation", "用于启用 Engine8_R 输入端口的选项", "toggle", "off"),
    ("Engine 8 propeller rotation", "Engine 8 propeller rotation", "用于启用 Engine8_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 9 rotation", "Engine 9 rotation", "用于启用 Engine9_R 输入端口的选项", "toggle", "off"),
    ("Engine 9 propeller rotation", "Engine 9 propeller rotation", "用于启用 Engine9_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 10 rotation", "Engine 10 rotation", "用于启用 Engine10_R 输入端口的选项", "toggle", "off"),
    ("Engine 10 propeller rotation", "Engine 10 propeller rotation", "用于启用 Engine10_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 11 rotation", "Engine 11 rotation", "用于启用 Engine11_R 输入端口的选项", "toggle", "off"),
    ("Engine 11 propeller rotation", "Engine 11 propeller rotation", "用于启用 Engine11_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 12 rotation", "Engine 12 rotation", "用于启用 Engine12_R 输入端口的选项", "toggle", "off"),
    ("Engine 12 propeller rotation", "Engine 12 propeller rotation", "用于启用 Engine12_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 13 rotation", "Engine 13 rotation", "用于启用 Engine13_R 输入端口的选项", "toggle", "off"),
    ("Engine 13 propeller rotation", "Engine 13 propeller rotation", "用于启用 Engine13_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 14 rotation", "Engine 14 rotation", "用于启用 Engine14_R 输入端口的选项", "toggle", "off"),
    ("Engine 14 propeller rotation", "Engine 14 propeller rotation", "用于启用 Engine14_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 15 rotation", "Engine 15 rotation", "用于启用 Engine15_R 输入端口的选项", "toggle", "off"),
    ("Engine 15 propeller rotation", "Engine 15 propeller rotation", "用于启用 Engine15_Prop_R 输入端口的选项", "toggle", "off"),
    ("Engine 16 rotation", "Engine 16 rotation", "用于启用 Engine16_R 输入端口的选项", "toggle", "off"),
    ("Engine 16 propeller rotation", "Engine 16 propeller rotation", "用于启用 Engine16_Prop_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 translation", "Wing 1 translation", "用于启用 Wing1_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 left flap translation", "Wing 1 left flap translation", "用于启用 Wing1_Left_Flap_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 right flap translation", "Wing 1 right flap translation", "用于启用 Wing1_Right_Flap_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 left aileron translation", "Wing 1 left aileron translation", "用于启用 Wing1_Left_Aileron_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 right aileron translation", "Wing 1 right aileron translation", "用于启用 Wing1_Right_Aileron_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 left spoiler translation", "Wing 1 left spoiler translation", "用于启用 Wing1_Left_Spoiler_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 right spoiler translation", "Wing 1 right spoiler translation", "用于启用 Wing1_Right_Spoiler_T 输入端口的选项", "toggle", "off"),
    ("Wing 2 translation", "Wing 2 translation", "用于启用 Wing2_T 输入端口的选项", "toggle", "off"),
    ("Wing 2 left flap translation", "Wing 2 left flap translation", "用于启用 Wing2_Left_Flap_T 输入端口的选项", "toggle", "off"),
    ("Wing 2 right flap translation", "Wing 2 right flap translation", "用于启用 Wing2_Right_Flap_T 输入端口的选项", "toggle", "off"),
    ("Horizontal stab translation", "Horizontal stab translation", "用于启用 Horizontal_Stab_T 输入端口的选项", "toggle", "off"),
    ("Left elevator translation", "Left elevator translation", "用于启用 Left_Elevator_T 输入端口的选项", "toggle", "off"),
    ("Right elevator translation", "Right elevator translation", "用于启用 Right_Elevator_T 输入端口的选项", "toggle", "off"),
    ("Left rudder translation", "Left rudder translation", "用于启用 Left_Rudder_T 输入端口的选项", "toggle", "off"),
    ("Right rudder translation", "Right rudder translation", "用于启用 Right_Rudder_T 输入端口的选项", "toggle", "off"),
    ("Wing 1 rotation", "Wing 1 rotation", "用于启用 Wing1_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 left flap rotation", "Wing 1 left flap rotation", "用于启用 Wing1_Left_Flap_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 right flap rotation", "Wing 1 right flap rotation", "用于启用 Wing1_Right_Flap_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 left aileron rotation", "Wing 1 left aileron rotation", "用于启用 Wing1_Left_Aileron_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 right aileron rotation", "Wing 1 right aileron rotation", "用于启用 Wing1_Right_Aileron_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 left spoiler rotation", "Wing 1 left spoiler rotation", "用于启用 Wing1_Left_Spoiler_R 输入端口的选项", "toggle", "off"),
    ("Wing 1 right spoiler rotation", "Wing 1 right spoiler rotation", "用于启用 Wing1_Right_Spoiler_R 输入端口的选项", "toggle", "off"),
    ("Wing 2 rotation", "Wing 2 rotation", "用于启用 Wing2_R 输入端口的选项", "toggle", "off"),
    ("Wing 2 left flap rotation", "Wing 2 left flap rotation", "用于启用 Wing2_Left_Flap_R 输入端口的选项", "toggle", "off"),
    ("Wing 2 right flap rotation", "Wing 2 right flap rotation", "用于启用 Wing2_Right_Flap_R 输入端口的选项", "toggle", "off"),
    ("Horizontal stab rotation", "Horizontal stab rotation", "用于启用 Horizontal_Stab_R 输入端口的选项", "toggle", "off"),
    ("Left elevator rotation", "Left elevator rotation", "用于启用 Left_Elevator_R 输入端口的选项", "toggle", "off"),
    ("Right elevator rotation", "Right elevator rotation", "用于启用 Right_Elevator_R 输入端口的选项", "toggle", "off"),
    ("Left rudder rotation", "Left rudder rotation", "用于启用 Left_Rudder_R 输入端口的选项", "toggle", "off"),
    ("Right rudder rotation", "Right rudder rotation", "用于启用 Right_Rudder_R 输入端口的选项", "toggle", "off"),
    ("Nose gear translation", "Nose gear translation", "用于启用 Nose_Gear_T 输入端口的选项", "toggle", "off"),
    ("Nose wheel translation", "Nose wheel translation", "用于启用 Nose_Wheel_T 输入端口的选项", "toggle", "off"),
    ("Nose gear door translation", "Nose gear door translation", "用于启用 Nose_Gear_Door_T 输入端口的选项", "toggle", "off"),
    ("Left gear translation", "Left gear translation", "用于启用 Left_Gear_T 输入端口的选项", "toggle", "off"),
    ("Left wheel translation", "Left wheel translation", "用于启用 Left_Wheel_T 输入端口的选项", "toggle", "off"),
    ("Left gear door translation", "Left gear door translation", "用于启用 Left_Gear_Door_T 输入端口的选项", "toggle", "off"),
    ("Right gear translation", "Right gear translation", "用于启用 Right_Gear_T 输入端口的选项", "toggle", "off"),
    ("Right wheel translation", "Right wheel translation", "用于启用 Right_Wheel_T 输入端口的选项", "toggle", "off"),
    ("Right gear door translation", "Right gear door translation", "用于启用 Right_Gear_Door_T 输入端口的选项", "toggle", "off"),
    ("Nose gear rotation", "Nose gear rotation", "用于启用 Nose_Gear_R 输入端口的选项", "toggle", "off"),
    ("Nose wheel rotation", "Nose wheel rotation", "用于启用 Nose_Wheel_R 输入端口的选项", "toggle", "off"),
    ("Nose gear door rotation", "Nose gear door rotation", "用于启用 Nose_Gear_Door_R 输入端口的选项", "toggle", "off"),
    ("Left gear rotation", "Left gear rotation", "用于启用 Left_Gear_R 输入端口的选项", "toggle", "off"),
    ("Left wheel rotation", "Left wheel rotation", "用于启用 Left_Wheel_R 输入端口的选项", "toggle", "off"),
    ("Left gear door rotation", "Left gear door rotation", "用于启用 Left_Gear_Door_R 输入端口的选项", "toggle", "off"),
    ("Right gear rotation", "Right gear rotation", "用于启用 Right_Gear_R 输入端口的选项", "toggle", "off"),
    ("Right wheel rotation", "Right wheel rotation", "用于启用 Right_Wheel_R 输入端口的选项", "toggle", "off"),
    ("Right gear door rotation", "Right gear door rotation", "用于启用 Right_Gear_Door_R 输入端口的选项", "toggle", "off"),
    ("Select input coordinate frame", "Select input coordinate frame", "输入坐标系", "choice", "NED"),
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
    # Engine 1 translation：开关量，if/else 分支
    _v = _get(values, "Engine 1 translation")
    if _v is None:
        parts.append("用于启用 Engine1_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine1_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine1_T 输入端口的选项 = 关")
    # Engine 1 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 1 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine1_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine1_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine1_Prop_T 输入端口的选项 = 关")
    # Engine 2 translation：开关量，if/else 分支
    _v = _get(values, "Engine 2 translation")
    if _v is None:
        parts.append("用于启用 Engine2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine2_T 输入端口的选项 = 关")
    # Engine 2 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 2 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine2_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine2_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine2_Prop_T 输入端口的选项 = 关")
    # Engine 3 translation：开关量，if/else 分支
    _v = _get(values, "Engine 3 translation")
    if _v is None:
        parts.append("用于启用 Engine3_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine3_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine3_T 输入端口的选项 = 关")
    # Engine 3 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 3 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine3_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine3_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine3_Prop_T 输入端口的选项 = 关")
    # Engine 4 translation：开关量，if/else 分支
    _v = _get(values, "Engine 4 translation")
    if _v is None:
        parts.append("用于启用 Engine4_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine4_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine4_T 输入端口的选项 = 关")
    # Engine 4 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 4 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine4_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine4_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine4_Prop_T 输入端口的选项 = 关")
    # Engine 5 translation：开关量，if/else 分支
    _v = _get(values, "Engine 5 translation")
    if _v is None:
        parts.append("用于启用 Engine5_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine5_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine5_T 输入端口的选项 = 关")
    # Engine 5 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 5 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine5_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine5_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine5_Prop_T 输入端口的选项 = 关")
    # Engine 6 translation：开关量，if/else 分支
    _v = _get(values, "Engine 6 translation")
    if _v is None:
        parts.append("用于启用 Engine6_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine6_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine6_T 输入端口的选项 = 关")
    # Engine 6 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 6 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine6_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine6_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine6_Prop_T 输入端口的选项 = 关")
    # Engine 7 translation：开关量，if/else 分支
    _v = _get(values, "Engine 7 translation")
    if _v is None:
        parts.append("用于启用 Engine7_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine7_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine7_T 输入端口的选项 = 关")
    # Engine 7 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 7 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine7_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine7_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine7_Prop_T 输入端口的选项 = 关")
    # Engine 8 translation：开关量，if/else 分支
    _v = _get(values, "Engine 8 translation")
    if _v is None:
        parts.append("用于启用 Engine8_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine8_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine8_T 输入端口的选项 = 关")
    # Engine 8 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 8 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine8_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine8_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine8_Prop_T 输入端口的选项 = 关")
    # Engine 9 translation：开关量，if/else 分支
    _v = _get(values, "Engine 9 translation")
    if _v is None:
        parts.append("用于启用 Engine9_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine9_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine9_T 输入端口的选项 = 关")
    # Engine 9 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 9 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine9_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine9_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine9_Prop_T 输入端口的选项 = 关")
    # Engine 10 translation：开关量，if/else 分支
    _v = _get(values, "Engine 10 translation")
    if _v is None:
        parts.append("用于启用 Engine10_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine10_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine10_T 输入端口的选项 = 关")
    # Engine 10 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 10 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine10_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine10_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine10_Prop_T 输入端口的选项 = 关")
    # Engine 11 translation：开关量，if/else 分支
    _v = _get(values, "Engine 11 translation")
    if _v is None:
        parts.append("用于启用 Engine11_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine11_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine11_T 输入端口的选项 = 关")
    # Engine 11 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 11 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine11_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine11_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine11_Prop_T 输入端口的选项 = 关")
    # Engine 12 translation：开关量，if/else 分支
    _v = _get(values, "Engine 12 translation")
    if _v is None:
        parts.append("用于启用 Engine12_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine12_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine12_T 输入端口的选项 = 关")
    # Engine 12 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 12 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine12_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine12_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine12_Prop_T 输入端口的选项 = 关")
    # Engine 13 translation：开关量，if/else 分支
    _v = _get(values, "Engine 13 translation")
    if _v is None:
        parts.append("用于启用 Engine13_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine13_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine13_T 输入端口的选项 = 关")
    # Engine 13 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 13 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine13_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine13_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine13_Prop_T 输入端口的选项 = 关")
    # Engine 14 translation：开关量，if/else 分支
    _v = _get(values, "Engine 14 translation")
    if _v is None:
        parts.append("用于启用 Engine14_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine14_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine14_T 输入端口的选项 = 关")
    # Engine 14 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 14 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine14_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine14_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine14_Prop_T 输入端口的选项 = 关")
    # Engine 15 translation：开关量，if/else 分支
    _v = _get(values, "Engine 15 translation")
    if _v is None:
        parts.append("用于启用 Engine15_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine15_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine15_T 输入端口的选项 = 关")
    # Engine 15 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 15 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine15_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine15_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine15_Prop_T 输入端口的选项 = 关")
    # Engine 16 translation：开关量，if/else 分支
    _v = _get(values, "Engine 16 translation")
    if _v is None:
        parts.append("用于启用 Engine16_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine16_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine16_T 输入端口的选项 = 关")
    # Engine 16 propeller translation：开关量，if/else 分支
    _v = _get(values, "Engine 16 propeller translation")
    if _v is None:
        parts.append("用于启用 Engine16_Prop_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine16_Prop_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine16_Prop_T 输入端口的选项 = 关")
    # Engine 1 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 1 rotation")
    if _v is None:
        parts.append("用于启用 Engine1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine1_R 输入端口的选项 = 关")
    # Engine 1 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 1 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine1_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine1_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine1_Prop_R 输入端口的选项 = 关")
    # Engine 2 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 2 rotation")
    if _v is None:
        parts.append("用于启用 Engine2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine2_R 输入端口的选项 = 关")
    # Engine 2 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 2 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine2_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine2_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine2_Prop_R 输入端口的选项 = 关")
    # Engine 3 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 3 rotation")
    if _v is None:
        parts.append("用于启用 Engine3_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine3_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine3_R 输入端口的选项 = 关")
    # Engine 3 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 3 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine3_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine3_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine3_Prop_R 输入端口的选项 = 关")
    # Engine 4 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 4 rotation")
    if _v is None:
        parts.append("用于启用 Engine4_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine4_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine4_R 输入端口的选项 = 关")
    # Engine 4 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 4 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine4_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine4_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine4_Prop_R 输入端口的选项 = 关")
    # Engine 5 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 5 rotation")
    if _v is None:
        parts.append("用于启用 Engine5_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine5_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine5_R 输入端口的选项 = 关")
    # Engine 5 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 5 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine5_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine5_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine5_Prop_R 输入端口的选项 = 关")
    # Engine 6 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 6 rotation")
    if _v is None:
        parts.append("用于启用 Engine6_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine6_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine6_R 输入端口的选项 = 关")
    # Engine 6 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 6 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine6_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine6_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine6_Prop_R 输入端口的选项 = 关")
    # Engine 7 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 7 rotation")
    if _v is None:
        parts.append("用于启用 Engine7_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine7_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine7_R 输入端口的选项 = 关")
    # Engine 7 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 7 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine7_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine7_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine7_Prop_R 输入端口的选项 = 关")
    # Engine 8 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 8 rotation")
    if _v is None:
        parts.append("用于启用 Engine8_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine8_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine8_R 输入端口的选项 = 关")
    # Engine 8 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 8 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine8_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine8_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine8_Prop_R 输入端口的选项 = 关")
    # Engine 9 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 9 rotation")
    if _v is None:
        parts.append("用于启用 Engine9_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine9_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine9_R 输入端口的选项 = 关")
    # Engine 9 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 9 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine9_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine9_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine9_Prop_R 输入端口的选项 = 关")
    # Engine 10 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 10 rotation")
    if _v is None:
        parts.append("用于启用 Engine10_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine10_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine10_R 输入端口的选项 = 关")
    # Engine 10 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 10 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine10_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine10_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine10_Prop_R 输入端口的选项 = 关")
    # Engine 11 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 11 rotation")
    if _v is None:
        parts.append("用于启用 Engine11_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine11_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine11_R 输入端口的选项 = 关")
    # Engine 11 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 11 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine11_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine11_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine11_Prop_R 输入端口的选项 = 关")
    # Engine 12 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 12 rotation")
    if _v is None:
        parts.append("用于启用 Engine12_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine12_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine12_R 输入端口的选项 = 关")
    # Engine 12 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 12 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine12_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine12_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine12_Prop_R 输入端口的选项 = 关")
    # Engine 13 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 13 rotation")
    if _v is None:
        parts.append("用于启用 Engine13_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine13_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine13_R 输入端口的选项 = 关")
    # Engine 13 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 13 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine13_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine13_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine13_Prop_R 输入端口的选项 = 关")
    # Engine 14 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 14 rotation")
    if _v is None:
        parts.append("用于启用 Engine14_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine14_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine14_R 输入端口的选项 = 关")
    # Engine 14 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 14 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine14_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine14_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine14_Prop_R 输入端口的选项 = 关")
    # Engine 15 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 15 rotation")
    if _v is None:
        parts.append("用于启用 Engine15_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine15_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine15_R 输入端口的选项 = 关")
    # Engine 15 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 15 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine15_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine15_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine15_Prop_R 输入端口的选项 = 关")
    # Engine 16 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 16 rotation")
    if _v is None:
        parts.append("用于启用 Engine16_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine16_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine16_R 输入端口的选项 = 关")
    # Engine 16 propeller rotation：开关量，if/else 分支
    _v = _get(values, "Engine 16 propeller rotation")
    if _v is None:
        parts.append("用于启用 Engine16_Prop_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine16_Prop_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine16_Prop_R 输入端口的选项 = 关")
    # Wing 1 translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 translation")
    if _v is None:
        parts.append("用于启用 Wing1_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_T 输入端口的选项 = 关")
    # Wing 1 left flap translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 left flap translation")
    if _v is None:
        parts.append("用于启用 Wing1_Left_Flap_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Left_Flap_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Left_Flap_T 输入端口的选项 = 关")
    # Wing 1 right flap translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 right flap translation")
    if _v is None:
        parts.append("用于启用 Wing1_Right_Flap_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Right_Flap_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Right_Flap_T 输入端口的选项 = 关")
    # Wing 1 left aileron translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 left aileron translation")
    if _v is None:
        parts.append("用于启用 Wing1_Left_Aileron_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Left_Aileron_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Left_Aileron_T 输入端口的选项 = 关")
    # Wing 1 right aileron translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 right aileron translation")
    if _v is None:
        parts.append("用于启用 Wing1_Right_Aileron_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Right_Aileron_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Right_Aileron_T 输入端口的选项 = 关")
    # Wing 1 left spoiler translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 left spoiler translation")
    if _v is None:
        parts.append("用于启用 Wing1_Left_Spoiler_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Left_Spoiler_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Left_Spoiler_T 输入端口的选项 = 关")
    # Wing 1 right spoiler translation：开关量，if/else 分支
    _v = _get(values, "Wing 1 right spoiler translation")
    if _v is None:
        parts.append("用于启用 Wing1_Right_Spoiler_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Right_Spoiler_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Right_Spoiler_T 输入端口的选项 = 关")
    # Wing 2 translation：开关量，if/else 分支
    _v = _get(values, "Wing 2 translation")
    if _v is None:
        parts.append("用于启用 Wing2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing2_T 输入端口的选项 = 关")
    # Wing 2 left flap translation：开关量，if/else 分支
    _v = _get(values, "Wing 2 left flap translation")
    if _v is None:
        parts.append("用于启用 Wing2_Left_Flap_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing2_Left_Flap_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing2_Left_Flap_T 输入端口的选项 = 关")
    # Wing 2 right flap translation：开关量，if/else 分支
    _v = _get(values, "Wing 2 right flap translation")
    if _v is None:
        parts.append("用于启用 Wing2_Right_Flap_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing2_Right_Flap_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing2_Right_Flap_T 输入端口的选项 = 关")
    # Horizontal stab translation：开关量，if/else 分支
    _v = _get(values, "Horizontal stab translation")
    if _v is None:
        parts.append("用于启用 Horizontal_Stab_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Horizontal_Stab_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Horizontal_Stab_T 输入端口的选项 = 关")
    # Left elevator translation：开关量，if/else 分支
    _v = _get(values, "Left elevator translation")
    if _v is None:
        parts.append("用于启用 Left_Elevator_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Elevator_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Elevator_T 输入端口的选项 = 关")
    # Right elevator translation：开关量，if/else 分支
    _v = _get(values, "Right elevator translation")
    if _v is None:
        parts.append("用于启用 Right_Elevator_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Elevator_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Elevator_T 输入端口的选项 = 关")
    # Left rudder translation：开关量，if/else 分支
    _v = _get(values, "Left rudder translation")
    if _v is None:
        parts.append("用于启用 Left_Rudder_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Rudder_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Rudder_T 输入端口的选项 = 关")
    # Right rudder translation：开关量，if/else 分支
    _v = _get(values, "Right rudder translation")
    if _v is None:
        parts.append("用于启用 Right_Rudder_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Rudder_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Rudder_T 输入端口的选项 = 关")
    # Wing 1 rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 rotation")
    if _v is None:
        parts.append("用于启用 Wing1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_R 输入端口的选项 = 关")
    # Wing 1 left flap rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 left flap rotation")
    if _v is None:
        parts.append("用于启用 Wing1_Left_Flap_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Left_Flap_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Left_Flap_R 输入端口的选项 = 关")
    # Wing 1 right flap rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 right flap rotation")
    if _v is None:
        parts.append("用于启用 Wing1_Right_Flap_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Right_Flap_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Right_Flap_R 输入端口的选项 = 关")
    # Wing 1 left aileron rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 left aileron rotation")
    if _v is None:
        parts.append("用于启用 Wing1_Left_Aileron_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Left_Aileron_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Left_Aileron_R 输入端口的选项 = 关")
    # Wing 1 right aileron rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 right aileron rotation")
    if _v is None:
        parts.append("用于启用 Wing1_Right_Aileron_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Right_Aileron_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Right_Aileron_R 输入端口的选项 = 关")
    # Wing 1 left spoiler rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 left spoiler rotation")
    if _v is None:
        parts.append("用于启用 Wing1_Left_Spoiler_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Left_Spoiler_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Left_Spoiler_R 输入端口的选项 = 关")
    # Wing 1 right spoiler rotation：开关量，if/else 分支
    _v = _get(values, "Wing 1 right spoiler rotation")
    if _v is None:
        parts.append("用于启用 Wing1_Right_Spoiler_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing1_Right_Spoiler_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing1_Right_Spoiler_R 输入端口的选项 = 关")
    # Wing 2 rotation：开关量，if/else 分支
    _v = _get(values, "Wing 2 rotation")
    if _v is None:
        parts.append("用于启用 Wing2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing2_R 输入端口的选项 = 关")
    # Wing 2 left flap rotation：开关量，if/else 分支
    _v = _get(values, "Wing 2 left flap rotation")
    if _v is None:
        parts.append("用于启用 Wing2_Left_Flap_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing2_Left_Flap_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing2_Left_Flap_R 输入端口的选项 = 关")
    # Wing 2 right flap rotation：开关量，if/else 分支
    _v = _get(values, "Wing 2 right flap rotation")
    if _v is None:
        parts.append("用于启用 Wing2_Right_Flap_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Wing2_Right_Flap_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Wing2_Right_Flap_R 输入端口的选项 = 关")
    # Horizontal stab rotation：开关量，if/else 分支
    _v = _get(values, "Horizontal stab rotation")
    if _v is None:
        parts.append("用于启用 Horizontal_Stab_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Horizontal_Stab_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Horizontal_Stab_R 输入端口的选项 = 关")
    # Left elevator rotation：开关量，if/else 分支
    _v = _get(values, "Left elevator rotation")
    if _v is None:
        parts.append("用于启用 Left_Elevator_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Elevator_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Elevator_R 输入端口的选项 = 关")
    # Right elevator rotation：开关量，if/else 分支
    _v = _get(values, "Right elevator rotation")
    if _v is None:
        parts.append("用于启用 Right_Elevator_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Elevator_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Elevator_R 输入端口的选项 = 关")
    # Left rudder rotation：开关量，if/else 分支
    _v = _get(values, "Left rudder rotation")
    if _v is None:
        parts.append("用于启用 Left_Rudder_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Rudder_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Rudder_R 输入端口的选项 = 关")
    # Right rudder rotation：开关量，if/else 分支
    _v = _get(values, "Right rudder rotation")
    if _v is None:
        parts.append("用于启用 Right_Rudder_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Rudder_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Rudder_R 输入端口的选项 = 关")
    # Nose gear translation：开关量，if/else 分支
    _v = _get(values, "Nose gear translation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_T 输入端口的选项 = 关")
    # Nose wheel translation：开关量，if/else 分支
    _v = _get(values, "Nose wheel translation")
    if _v is None:
        parts.append("用于启用 Nose_Wheel_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Wheel_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Wheel_T 输入端口的选项 = 关")
    # Nose gear door translation：开关量，if/else 分支
    _v = _get(values, "Nose gear door translation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_Door_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_Door_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_Door_T 输入端口的选项 = 关")
    # Left gear translation：开关量，if/else 分支
    _v = _get(values, "Left gear translation")
    if _v is None:
        parts.append("用于启用 Left_Gear_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_T 输入端口的选项 = 关")
    # Left wheel translation：开关量，if/else 分支
    _v = _get(values, "Left wheel translation")
    if _v is None:
        parts.append("用于启用 Left_Wheel_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Wheel_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Wheel_T 输入端口的选项 = 关")
    # Left gear door translation：开关量，if/else 分支
    _v = _get(values, "Left gear door translation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door_T 输入端口的选项 = 关")
    # Right gear translation：开关量，if/else 分支
    _v = _get(values, "Right gear translation")
    if _v is None:
        parts.append("用于启用 Right_Gear_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_T 输入端口的选项 = 关")
    # Right wheel translation：开关量，if/else 分支
    _v = _get(values, "Right wheel translation")
    if _v is None:
        parts.append("用于启用 Right_Wheel_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Wheel_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Wheel_T 输入端口的选项 = 关")
    # Right gear door translation：开关量，if/else 分支
    _v = _get(values, "Right gear door translation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door_T 输入端口的选项 = 关")
    # Nose gear rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear rotation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_R 输入端口的选项 = 关")
    # Nose wheel rotation：开关量，if/else 分支
    _v = _get(values, "Nose wheel rotation")
    if _v is None:
        parts.append("用于启用 Nose_Wheel_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Wheel_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Wheel_R 输入端口的选项 = 关")
    # Nose gear door rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear door rotation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_Door_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_Door_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_Door_R 输入端口的选项 = 关")
    # Left gear rotation：开关量，if/else 分支
    _v = _get(values, "Left gear rotation")
    if _v is None:
        parts.append("用于启用 Left_Gear_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_R 输入端口的选项 = 关")
    # Left wheel rotation：开关量，if/else 分支
    _v = _get(values, "Left wheel rotation")
    if _v is None:
        parts.append("用于启用 Left_Wheel_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Wheel_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Wheel_R 输入端口的选项 = 关")
    # Left gear door rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door rotation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door_R 输入端口的选项 = 关")
    # Right gear rotation：开关量，if/else 分支
    _v = _get(values, "Right gear rotation")
    if _v is None:
        parts.append("用于启用 Right_Gear_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_R 输入端口的选项 = 关")
    # Right wheel rotation：开关量，if/else 分支
    _v = _get(values, "Right wheel rotation")
    if _v is None:
        parts.append("用于启用 Right_Wheel_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Wheel_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Wheel_R 输入端口的选项 = 关")
    # Right gear door rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door rotation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door_R 输入端口的选项 = 关")
    # Select input coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Select input coordinate frame")
    if _v is None:
        parts.append("输入坐标系 = NED")
    elif _same(_v, "NED"):
        parts.append("输入坐标系 = NED")
    elif _same(_v, "Fixed-frame"):
        parts.append("输入坐标系 = Fixed-frame")
    elif _same(_v, "ICRF"):
        parts.append("输入坐标系 = ICRF")
    else:
        parts.append("输入坐标系 = " + _one(_v))

