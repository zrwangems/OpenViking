# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Air_Transport_Pack.md
"""块描述：Simulation 3D Air Transport Pack（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Air Transport Pack"
TITLE = "Simulation 3D Air Transport Pack"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Air_Transport_Pack.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为空中运输飞机生成平移和旋转信息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simulation 3D Air Transport Pack 模块为 Type 设置为 Air transport 的 Simulation 3D Aircraft 模块创建平移和旋转信息。使用 Simulation 3D Air Transport Pack 模块向 Simulation 3D Aircraft 模块的 Translation 和 Rotation 输入端口提供平移和旋转信息。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Body_T", "input", "机体平移 1-by-3 matrix"),
    ("Engine1_T", "input", "发动机 1 平移 1-by-3 matrix"),
    ("Engine2_T", "input", "发动机 2 平移 1-by-3 matrix"),
    ("Engine3_T", "input", "发动机 3 平移 1-by-3 matrix"),
    ("Engine4_T", "input", "发动机 4 平移 1-by-3 matrix"),
    ("Rudder_T", "input", "方向舵平移 1-by-3 matrix"),
    ("Elevator_T", "input", "升降舵平移 1-by-3 matrix"),
    ("Horizontal_Stab_T", "input", "水平安定面平移 1-by-3 matrix"),
    ("Left_Aileron_T", "input", "左副翼平移 1-by-3 matrix"),
    ("Right_Aileron_T", "input", "右副翼平移 1-by-3 matrix"),
    ("Flaps1_T", "input", "襟翼组 1 平移 1-by-3 matrix"),
    ("Flaps2_T", "input", "襟翼组 2 平移 1-by-3 matrix"),
    ("Left_Spoiler_T", "input", "左扰流板平移 1-by-3 matrix"),
    ("Right_Spoiler_T", "input", "右扰流板平移 1-by-3 matrix"),
    ("Nose_Gear_T", "input", "前起落架平移 1-by-3 matrix"),
    ("Nose_Wheel_T", "input", "前轮平移 1-by-3 matrix"),
    ("Nose_Gear_Door1_T", "input", "前起落架舱门 1 平移 1-by-3 matrix"),
    ("Nose_Gear_Door2_T", "input", "前起落架舱门 2 平移 1-by-3 matrix"),
    ("Left_Gear_T", "input", "左起落架平移 1-by-3 matrix"),
    ("Left_Wheel_T", "input", "左轮平移 1-by-3 matrix"),
    ("Left_Gear_Link_T", "input", "左起落架连杆平移 1-by-3 matrix"),
    ("Left_Gear_Door1_T", "input", "左起落架舱门 1 平移 1-by-3 matrix"),
    ("Left_Gear_Door2_T", "input", "左起落架舱门 2 平移 1-by-3 matrix"),
    ("Left_Gear_Door2_2_T", "input", "左起落架舱门 2.2 平移 1-by-3 matrix"),
    ("Right_Gear_T", "input", "右起落架平移 1-by-3 matrix"),
    ("Right_Wheel_T", "input", "右轮平移 1-by-3 matrix"),
    ("Right_Gear_Link_T", "input", "右起落架连杆平移 1-by-3 matrix"),
    ("Right_Gear_Door1_T", "input", "右起落架舱门 1 平移 1-by-3 matrix"),
    ("Right_Gear_Door2_T", "input", "右起落架舱门 2 平移 1-by-3 matrix"),
    ("Right_Gear_Door2_2_T", "input", "右起落架舱门 2.2 平移 1-by-3 matrix"),
    ("Body_R", "input", "机体旋转 1-by-3 matrix"),
    ("Engine1_R", "input", "发动机 1 旋转 1-by-3 matrix"),
    ("Engine2_R", "input", "发动机 2 旋转 1-by-3 matrix"),
    ("Engine3_R", "input", "发动机 3 旋转 1-by-3 matrix"),
    ("Engine4_R", "input", "发动机 4 旋转 1-by-3 matrix"),
    ("Rudder_R", "input", "方向舵旋转 1-by-3 matrix"),
    ("Elevator_R", "input", "升降舵旋转 1-by-3 matrix"),
    ("Horizontal_Stab_R", "input", "水平安定面旋转 1-by-3 matrix"),
    ("Left_Aileron_R", "input", "左副翼旋转 1-by-3 matrix"),
    ("Right_Aileron_R", "input", "右副翼旋转 1-by-3 matrix"),
    ("Flaps1_R", "input", "襟翼组 1 旋转 1-by-3 matrix"),
    ("Flaps2_R", "input", "襟翼组 2 旋转 1-by-3 matrix"),
    ("Left_Spoiler_R", "input", "左扰流板旋转 1-by-3 matrix"),
    ("Right_Spoiler_R", "input", "右扰流板旋转 1-by-3 matrix"),
    ("Nose_Gear_R", "input", "前起落架旋转 1-by-3 matrix"),
    ("Nose_Wheel_R", "input", "前轮旋转 1-by-3 matrix"),
    ("Nose_Gear_Door1_R", "input", "前起落架舱门 1 旋转 1-by-3 matrix"),
    ("Nose_Gear_Door2_R", "input", "前起落架舱门 2 旋转 1-by-3 matrix"),
    ("Left_Gear_R", "input", "左起落架旋转 1-by-3 matrix"),
    ("Left_Wheel_R", "input", "左轮旋转 1-by-3 matrix"),
    ("Left_Gear_Link_R", "input", "左起落架连杆旋转 1-by-3 matrix"),
    ("Left_Gear_Door1_R", "input", "左起落架舱门 1 旋转 1-by-3 matrix"),
    ("Left_Gear_Door2_R", "input", "左起落架舱门 2 旋转 1-by-3 matrix"),
    ("Left_Gear_Door2_2_R", "input", "左起落架舱门 2.2 旋转 1-by-3 matrix"),
    ("Right_Gear_R", "input", "右起落架旋转 1-by-3 matrix"),
    ("Right_Wheel_R", "input", "右轮旋转 1-by-3 matrix"),
    ("Right_Gear_Link_R", "input", "右起落架连杆旋转 1-by-3 matrix"),
    ("Right_Gear_Door1_R", "input", "右起落架舱门 1 旋转 1-by-3 matrix"),
    ("Right_Gear_Door2_R", "input", "右起落架舱门 2 旋转 1-by-3 matrix"),
    ("Right_Gear_Door2_2_R", "input", "右起落架舱门 2.2 旋转 1-by-3 matrix"),
    ("Translation", "output", "飞机平移 30 -by- 3 array"),
    ("Rotation", "output", "飞机旋转 30 -by- 3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Engine 1 translation", "Engine 1 translation", "用于启用 Engine1_T 输入端口的选项", "toggle", "off"),
    ("Engine 2 translation", "Engine 2 translation", "用于启用 Engine2_T 输入端口的选项", "toggle", "off"),
    ("Engine 3 translation", "Engine 3 translation", "用于启用 Engine3_T 输入端口的选项", "toggle", "off"),
    ("Engine 4 translation", "Engine 4 translation", "用于启用 Engine4_T 输入端口的选项", "toggle", "off"),
    ("Engine 1 rotation", "Engine 1 rotation", "用于启用 Engine1_R 输入端口的选项", "toggle", "off"),
    ("Engine 2 rotation", "Engine 2 rotation", "用于启用 Engine2_R 输入端口的选项", "toggle", "off"),
    ("Engine 3 rotation", "Engine 3 rotation", "用于启用 Engine3_R 输入端口的选项", "toggle", "off"),
    ("Engine 4 rotation", "Engine 4 rotation", "用于启用 Engine4_R 输入端口的选项", "toggle", "off"),
    ("Rudder translation", "Rudder translation", "用于启用 Rudder_T 输入端口的选项", "toggle", "off"),
    ("Elevator translation", "Elevator translation", "用于启用 Elevator_T 输入端口的选项", "toggle", "off"),
    ("Horizontal stab translation", "Horizontal stab translation", "用于启用 Horizontal_Stab_T 输入端口的选项", "toggle", "off"),
    ("Left aileron translation", "Left aileron translation", "用于启用 Left_Aileron_T 输入端口的选项", "toggle", "off"),
    ("Right aileron translation", "Right aileron translation", "用于启用 Right_Aileron_T 输入端口的选项", "toggle", "off"),
    ("Flaps set 1 translation", "Flaps set 1 translation", "用于启用 Flaps1_T 输入端口的选项", "toggle", "off"),
    ("Flaps set 2 translation", "Flaps set 2 translation", "用于启用 Flaps2_T 输入端口的选项", "toggle", "off"),
    ("Left spoiler translation", "Left spoiler translation", "用于启用 Left_Spoiler_T 输入端口的选项", "toggle", "off"),
    ("Right spoiler translation", "Right spoiler translation", "用于启用 Right_Spoiler_T 输入端口的选项", "toggle", "off"),
    ("Rudder rotation", "Rudder rotation", "用于启用 Rudder_R 输入端口的选项", "toggle", "off"),
    ("Elevator rotation", "Elevator rotation", "用于启用 Elevator_R 输入端口的选项", "toggle", "off"),
    ("Horizontal stab rotation", "Horizontal stab rotation", "用于启用 Horizontal_Stab_R 输入端口的选项", "toggle", "off"),
    ("Left aileron rotation", "Left aileron rotation", "用于启用 Left_Aileron_R 输入端口的选项", "toggle", "off"),
    ("Right aileron rotation", "Right aileron rotation", "用于启用 Right_Aileron_R 输入端口的选项", "toggle", "off"),
    ("Flaps set 1 rotation", "Flaps set 1 rotation", "用于启用 Flaps1_R 输入端口的选项", "toggle", "off"),
    ("Flaps set 2 rotation", "Flaps set 2 rotation", "用于启用 Flaps2_R 输入端口的选项", "toggle", "off"),
    ("Left spoiler rotation", "Left spoiler rotation", "用于启用 Left_Spoiler_R 输入端口的选项", "toggle", "off"),
    ("Right spoiler rotation", "Right spoiler rotation", "用于启用 Right_Spoiler_R 输入端口的选项", "toggle", "off"),
    ("Nose gear translation", "Nose gear translation", "用于启用 Nose_Gear_T 输入端口的选项", "toggle", "off"),
    ("Nose wheel translation", "Nose wheel translation", "用于启用 Nose_Wheel_T 输入端口的选项", "toggle", "off"),
    ("Nose gear door 1 translation", "Nose gear door 1 translation", "用于启用 Nose_Gear_Door1_T 输入端口的选项", "toggle", "off"),
    ("Nose gear door 2 translation", "Nose gear door 2 translation", "用于启用 Nose_Gear_Door2_T 输入端口的选项", "toggle", "off"),
    ("Left gear translation", "Left gear translation", "用于启用 Left_Gear_T 输入端口的选项", "toggle", "off"),
    ("Left wheel translation", "Left wheel translation", "用于启用 Left_Wheel_T 输入端口的选项", "toggle", "off"),
    ("Left gear link translation", "Left gear link translation", "用于启用 Left_Gear_Link_T 输入端口的选项", "toggle", "off"),
    ("Left gear door 1 translation", "Left gear door 1 translation", "用于启用 Left_Gear_Door1_T 输入端口的选项", "toggle", "off"),
    ("Left gear door 2 translation", "Left gear door 2 translation", "用于启用 Left_Gear_Door2_T 输入端口的选项", "toggle", "off"),
    ("Left gear door 2.2 translation", "Left gear door 2.2 translation", "用于启用 Left_Gear_Door2_2_T 输入端口的选项", "toggle", "off"),
    ("Right gear translation", "Right gear translation", "用于启用 Right_Gear_T 输入端口的选项", "toggle", "off"),
    ("Right wheel translation", "Right wheel translation", "用于启用 Right_Wheel_T 输入端口的选项", "toggle", "off"),
    ("Right gear link translation", "Right gear link translation", "用于启用 Right_Gear_Link_T 输入端口的选项", "toggle", "off"),
    ("Right gear door 1 translation", "Right gear door 1 translation", "用于启用 Right_Gear_Door1_T 输入端口的选项", "toggle", "off"),
    ("Right gear door 2 translation", "Right gear door 2 translation", "用于启用 Right_Gear_Door2_T 输入端口的选项", "toggle", "off"),
    ("Right gear door 2.2 translation", "Right gear door 2.2 translation", "用于启用 Right_Gear_Door2_2_T 输入端口的选项", "toggle", "off"),
    ("Nose gear rotation", "Nose gear rotation", "用于启用 Nose_Gear_R 输入端口的选项", "toggle", "off"),
    ("Nose wheel rotation", "Nose wheel rotation", "用于启用 Nose_Wheel_R 输入端口的选项", "toggle", "off"),
    ("Nose gear door 1 rotation", "Nose gear door 1 rotation", "用于启用 Nose_Gear_Door1_R 输入端口的选项", "toggle", "off"),
    ("Nose gear door 2 rotation", "Nose gear door 2 rotation", "用于启用 Nose_Gear_Door2_T 输入端口的选项", "toggle", "off"),
    ("Left gear rotation", "Left gear rotation", "用于启用 Left_Gear_R 输入端口的选项", "toggle", "off"),
    ("Left wheel rotation", "Left wheel rotation", "用于启用 Left_Wheel_R 输入端口的选项", "toggle", "off"),
    ("Left gear link rotation", "Left gear link rotation", "用于启用 Left_Gear_Link_R 输入端口的选项", "toggle", "off"),
    ("Left gear door 1 rotation", "Left gear door 1 rotation", "用于启用 Left_Gear_Door1_R 输入端口的选项", "toggle", "off"),
    ("Left gear door 2 rotation", "Left gear door 2 rotation", "用于启用 Left_Gear_Door2_R 输入端口的选项", "toggle", "off"),
    ("Left gear door 2.2 rotation", "Left gear door 2.2 rotation", "用于启用 Left_Gear_Door2_2_R 输入端口的选项", "toggle", "off"),
    ("Right gear rotation", "Right gear rotation", "用于启用 Right_Gear_R 输入端口的选项", "toggle", "off"),
    ("Right wheel rotation", "Right wheel rotation", "用于启用 Right_Wheel_R 输入端口的选项", "toggle", "off"),
    ("Right gear link rotation", "Right gear link rotation", "用于启用 Right_Gear_Link_R 输入端口的选项", "toggle", "off"),
    ("Right gear door 1 rotation", "Right gear door 1 rotation", "用于启用 Right_Gear_Door1_R 输入端口的选项", "toggle", "off"),
    ("Right gear door 2 rotation", "Right gear door 2 rotation", "用于启用 Right_Gear_Door2_R 输入端口的选项", "toggle", "off"),
    ("Right gear door 2.2 rotation", "Right gear door 2.2 rotation", "用于启用 Right_Gear_Door2_2_R 输入端口的选项", "toggle", "off"),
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
    # Engine 2 translation：开关量，if/else 分支
    _v = _get(values, "Engine 2 translation")
    if _v is None:
        parts.append("用于启用 Engine2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine2_T 输入端口的选项 = 关")
    # Engine 3 translation：开关量，if/else 分支
    _v = _get(values, "Engine 3 translation")
    if _v is None:
        parts.append("用于启用 Engine3_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine3_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine3_T 输入端口的选项 = 关")
    # Engine 4 translation：开关量，if/else 分支
    _v = _get(values, "Engine 4 translation")
    if _v is None:
        parts.append("用于启用 Engine4_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine4_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine4_T 输入端口的选项 = 关")
    # Engine 1 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 1 rotation")
    if _v is None:
        parts.append("用于启用 Engine1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine1_R 输入端口的选项 = 关")
    # Engine 2 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 2 rotation")
    if _v is None:
        parts.append("用于启用 Engine2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine2_R 输入端口的选项 = 关")
    # Engine 3 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 3 rotation")
    if _v is None:
        parts.append("用于启用 Engine3_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine3_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine3_R 输入端口的选项 = 关")
    # Engine 4 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 4 rotation")
    if _v is None:
        parts.append("用于启用 Engine4_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Engine4_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Engine4_R 输入端口的选项 = 关")
    # Rudder translation：开关量，if/else 分支
    _v = _get(values, "Rudder translation")
    if _v is None:
        parts.append("用于启用 Rudder_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Rudder_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Rudder_T 输入端口的选项 = 关")
    # Elevator translation：开关量，if/else 分支
    _v = _get(values, "Elevator translation")
    if _v is None:
        parts.append("用于启用 Elevator_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Elevator_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Elevator_T 输入端口的选项 = 关")
    # Horizontal stab translation：开关量，if/else 分支
    _v = _get(values, "Horizontal stab translation")
    if _v is None:
        parts.append("用于启用 Horizontal_Stab_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Horizontal_Stab_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Horizontal_Stab_T 输入端口的选项 = 关")
    # Left aileron translation：开关量，if/else 分支
    _v = _get(values, "Left aileron translation")
    if _v is None:
        parts.append("用于启用 Left_Aileron_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Aileron_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Aileron_T 输入端口的选项 = 关")
    # Right aileron translation：开关量，if/else 分支
    _v = _get(values, "Right aileron translation")
    if _v is None:
        parts.append("用于启用 Right_Aileron_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Aileron_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Aileron_T 输入端口的选项 = 关")
    # Flaps set 1 translation：开关量，if/else 分支
    _v = _get(values, "Flaps set 1 translation")
    if _v is None:
        parts.append("用于启用 Flaps1_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Flaps1_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Flaps1_T 输入端口的选项 = 关")
    # Flaps set 2 translation：开关量，if/else 分支
    _v = _get(values, "Flaps set 2 translation")
    if _v is None:
        parts.append("用于启用 Flaps2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Flaps2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Flaps2_T 输入端口的选项 = 关")
    # Left spoiler translation：开关量，if/else 分支
    _v = _get(values, "Left spoiler translation")
    if _v is None:
        parts.append("用于启用 Left_Spoiler_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Spoiler_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Spoiler_T 输入端口的选项 = 关")
    # Right spoiler translation：开关量，if/else 分支
    _v = _get(values, "Right spoiler translation")
    if _v is None:
        parts.append("用于启用 Right_Spoiler_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Spoiler_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Spoiler_T 输入端口的选项 = 关")
    # Rudder rotation：开关量，if/else 分支
    _v = _get(values, "Rudder rotation")
    if _v is None:
        parts.append("用于启用 Rudder_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Rudder_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Rudder_R 输入端口的选项 = 关")
    # Elevator rotation：开关量，if/else 分支
    _v = _get(values, "Elevator rotation")
    if _v is None:
        parts.append("用于启用 Elevator_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Elevator_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Elevator_R 输入端口的选项 = 关")
    # Horizontal stab rotation：开关量，if/else 分支
    _v = _get(values, "Horizontal stab rotation")
    if _v is None:
        parts.append("用于启用 Horizontal_Stab_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Horizontal_Stab_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Horizontal_Stab_R 输入端口的选项 = 关")
    # Left aileron rotation：开关量，if/else 分支
    _v = _get(values, "Left aileron rotation")
    if _v is None:
        parts.append("用于启用 Left_Aileron_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Aileron_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Aileron_R 输入端口的选项 = 关")
    # Right aileron rotation：开关量，if/else 分支
    _v = _get(values, "Right aileron rotation")
    if _v is None:
        parts.append("用于启用 Right_Aileron_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Aileron_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Aileron_R 输入端口的选项 = 关")
    # Flaps set 1 rotation：开关量，if/else 分支
    _v = _get(values, "Flaps set 1 rotation")
    if _v is None:
        parts.append("用于启用 Flaps1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Flaps1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Flaps1_R 输入端口的选项 = 关")
    # Flaps set 2 rotation：开关量，if/else 分支
    _v = _get(values, "Flaps set 2 rotation")
    if _v is None:
        parts.append("用于启用 Flaps2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Flaps2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Flaps2_R 输入端口的选项 = 关")
    # Left spoiler rotation：开关量，if/else 分支
    _v = _get(values, "Left spoiler rotation")
    if _v is None:
        parts.append("用于启用 Left_Spoiler_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Spoiler_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Spoiler_R 输入端口的选项 = 关")
    # Right spoiler rotation：开关量，if/else 分支
    _v = _get(values, "Right spoiler rotation")
    if _v is None:
        parts.append("用于启用 Right_Spoiler_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Spoiler_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Spoiler_R 输入端口的选项 = 关")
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
    # Nose gear door 1 translation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 1 translation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_Door1_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_Door1_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_Door1_T 输入端口的选项 = 关")
    # Nose gear door 2 translation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 2 translation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_Door2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_Door2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_Door2_T 输入端口的选项 = 关")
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
    # Left gear link translation：开关量，if/else 分支
    _v = _get(values, "Left gear link translation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Link_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Link_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Link_T 输入端口的选项 = 关")
    # Left gear door 1 translation：开关量，if/else 分支
    _v = _get(values, "Left gear door 1 translation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door1_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door1_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door1_T 输入端口的选项 = 关")
    # Left gear door 2 translation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2 translation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door2_T 输入端口的选项 = 关")
    # Left gear door 2.2 translation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2.2 translation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door2_2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door2_2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door2_2_T 输入端口的选项 = 关")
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
    # Right gear link translation：开关量，if/else 分支
    _v = _get(values, "Right gear link translation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Link_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Link_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Link_T 输入端口的选项 = 关")
    # Right gear door 1 translation：开关量，if/else 分支
    _v = _get(values, "Right gear door 1 translation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door1_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door1_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door1_T 输入端口的选项 = 关")
    # Right gear door 2 translation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2 translation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door2_T 输入端口的选项 = 关")
    # Right gear door 2.2 translation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2.2 translation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door2_2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door2_2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door2_2_T 输入端口的选项 = 关")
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
    # Nose gear door 1 rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 1 rotation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_Door1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_Door1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_Door1_R 输入端口的选项 = 关")
    # Nose gear door 2 rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 2 rotation")
    if _v is None:
        parts.append("用于启用 Nose_Gear_Door2_T 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Nose_Gear_Door2_T 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Nose_Gear_Door2_T 输入端口的选项 = 关")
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
    # Left gear link rotation：开关量，if/else 分支
    _v = _get(values, "Left gear link rotation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Link_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Link_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Link_R 输入端口的选项 = 关")
    # Left gear door 1 rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door 1 rotation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door1_R 输入端口的选项 = 关")
    # Left gear door 2 rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2 rotation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door2_R 输入端口的选项 = 关")
    # Left gear door 2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2.2 rotation")
    if _v is None:
        parts.append("用于启用 Left_Gear_Door2_2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Left_Gear_Door2_2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Left_Gear_Door2_2_R 输入端口的选项 = 关")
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
    # Right gear link rotation：开关量，if/else 分支
    _v = _get(values, "Right gear link rotation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Link_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Link_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Link_R 输入端口的选项 = 关")
    # Right gear door 1 rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door 1 rotation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door1_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door1_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door1_R 输入端口的选项 = 关")
    # Right gear door 2 rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2 rotation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door2_R 输入端口的选项 = 关")
    # Right gear door 2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2.2 rotation")
    if _v is None:
        parts.append("用于启用 Right_Gear_Door2_2_R 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于启用 Right_Gear_Door2_2_R 输入端口的选项 = 开")
    else:
        parts.append("用于启用 Right_Gear_Door2_2_R 输入端口的选项 = 关")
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

