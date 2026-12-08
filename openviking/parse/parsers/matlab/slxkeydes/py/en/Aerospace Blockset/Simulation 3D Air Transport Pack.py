# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Air_Transport_Pack.md
"""块描述：Simulation 3D Air Transport Pack（Aerospace Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Air Transport Pack"
TITLE = "Simulation 3D Air Transport Pack"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Air_Transport_Pack.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate translation and rotation information for air transport aircraft"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Simulation 3D Air Transport Pack block creates translation and rotation information for the Simulation 3D Aircraft block with Type set to Air transport."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Body_T", "input", "Body translation 1-by-3 matrix"),
    ("Engine1_T", "input", "Engine 1 translation 1-by-3 matrix"),
    ("Engine2_T", "input", "Engine 2 translation 1-by-3 matrix"),
    ("Engine3_T", "input", "Engine 3 translation 1-by-3 matrix"),
    ("Engine4_T", "input", "Engine 4 translation 1-by-3 matrix"),
    ("Rudder_T", "input", "Rudder translation 1-by-3 matrix"),
    ("Elevator_T", "input", "Elevator translation 1-by-3 matrix"),
    ("Horizontal_Stab_T", "input", "Horizontal stab translation 1-by-3 matrix"),
    ("Left_Aileron_T", "input", "Left aileron translation 1-by-3 matrix"),
    ("Right_Aileron_T", "input", "Right aileron translation 1-by-3 matrix"),
    ("Flaps1_T", "input", "Flaps set 1 translation 1-by-3 matrix"),
    ("Flaps2_T", "input", "Flaps set 2 translation 1-by-3 matrix"),
    ("Left_Spoiler_T", "input", "Left spoiler translation 1-by-3 matrix"),
    ("Right_Spoiler_T", "input", "Right spoiler translation 1-by-3 matrix"),
    ("Nose_Gear_T", "input", "Nose gear translation 1-by-3 matrix"),
    ("Nose_Wheel_T", "input", "Nose wheel translation 1-by-3 matrix"),
    ("Nose_Gear_Door1_T", "input", "Nose gear door 1 translation 1-by-3 matrix"),
    ("Nose_Gear_Door2_T", "input", "Nose gear door 2 translation 1-by-3 matrix"),
    ("Left_Gear_T", "input", "Left gear translation 1-by-3 matrix"),
    ("Left_Wheel_T", "input", "Left wheel translation 1-by-3 matrix"),
    ("Left_Gear_Link_T", "input", "Left gear link translation 1-by-3 matrix"),
    ("Left_Gear_Door1_T", "input", "Left gear door 1 translation 1-by-3 matrix"),
    ("Left_Gear_Door2_T", "input", "Left gear door 2 translation 1-by-3 matrix"),
    ("Left_Gear_Door2_2_T", "input", "Left gear door 2.2 translation 1-by-3 matrix"),
    ("Right_Gear_T", "input", "Right gear translation 1-by-3 matrix"),
    ("Right_Wheel_T", "input", "Right wheel translation 1-by-3 matrix"),
    ("Right_Gear_Link_T", "input", "Right gear link translation 1-by-3 matrix"),
    ("Right_Gear_Door1_T", "input", "Right gear door 1 translation 1-by-3 matrix"),
    ("Right_Gear_Door2_T", "input", "Right gear door 2 translation 1-by-3 matrix"),
    ("Right_Gear_Door2_2_T", "input", "Right gear door 2.2 translation 1-by-3 matrix"),
    ("Body_R", "input", "Body rotation 1-by-3 matrix"),
    ("Engine1_R", "input", "Engine 1 rotation 1-by-3 matrix"),
    ("Engine2_R", "input", "Engine 2 rotation 1-by-3 matrix"),
    ("Engine3_R", "input", "Engine 3 rotation 1-by-3 matrix"),
    ("Engine4_R", "input", "Engine 4 rotation 1-by-3 matrix"),
    ("Rudder_R", "input", "Rudder rotation 1-by-3 matrix"),
    ("Elevator_R", "input", "Elevator rotation 1-by-3 matrix"),
    ("Horizontal_Stab_R", "input", "Horizontal stab rotation 1-by-3 matrix"),
    ("Left_Aileron_R", "input", "Left aileron rotation 1-by-3 matrix"),
    ("Right_Aileron_R", "input", "Right aileron rotation 1-by-3 matrix"),
    ("Flaps1_R", "input", "Flaps set 1 rotation 1-by-3 matrix"),
    ("Flaps2_R", "input", "Flaps set 2 rotation 1-by-3 matrix"),
    ("Left_Spoiler_R", "input", "Left spoiler rotation 1-by-3 matrix"),
    ("Right_Spoiler_R", "input", "Right spoiler rotation 1-by-3 matrix"),
    ("Nose_Gear_R", "input", "Nose gear rotation 1-by-3 matrix"),
    ("Nose_Wheel_R", "input", "Nose wheel rotation 1-by-3 matrix"),
    ("Nose_Gear_Door1_R", "input", "Nose gear door 1 rotation 1-by-3 matrix"),
    ("Nose_Gear_Door2_R", "input", "Nose gear door 2 rotation 1-by-3 matrix"),
    ("Left_Gear_R", "input", "Left gear rotation 1-by-3 matrix"),
    ("Left_Wheel_R", "input", "Left wheel rotation 1-by-3 matrix"),
    ("Left_Gear_Link_R", "input", "Left gear link rotation 1-by-3 matrix"),
    ("Left_Gear_Door1_R", "input", "Left gear door 1 rotation 1-by-3 matrix"),
    ("Left_Gear_Door2_R", "input", "Left gear door 2 rotation 1-by-3 matrix"),
    ("Left_Gear_Door2_2_R", "input", "Left gear door 2.2 rotation 1-by-3 matrix"),
    ("Right_Gear_R", "input", "Right gear rotation 1-by-3 matrix"),
    ("Right_Wheel_R", "input", "Right wheel rotation 1-by-3 matrix"),
    ("Right_Gear_Link_R", "input", "Right gear link rotation 1-by-3 matrix"),
    ("Right_Gear_Door1_R", "input", "Right gear door 1 rotation 1-by-3 matrix"),
    ("Right_Gear_Door2_R", "input", "Right gear door 2 rotation 1-by-3 matrix"),
    ("Right_Gear_Door2_2_R", "input", "Right gear door 2.2 rotation 1-by-3 matrix"),
    ("Translation", "output", "Aircraft translation 30 -by- 3 array"),
    ("Rotation", "output", "Aircraft rotation 30 -by- 3 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Engine 1 translation", "Engine 1 translation", "Option to enable Engine1_T input port", "toggle", "off"),
    ("Engine 2 translation", "Engine 2 translation", "Option to enable Engine2_T input port", "toggle", "off"),
    ("Engine 3 translation", "Engine 3 translation", "Option to enable Engine3_T input port", "toggle", "off"),
    ("Engine 4 translation", "Engine 4 translation", "Option to enable Engine4_T input port", "toggle", "off"),
    ("Engine 1 rotation", "Engine 1 rotation", "Option to enable Engine1_R input port", "toggle", "off"),
    ("Engine 2 rotation", "Engine 2 rotation", "Option to enable Engine2_R input port", "toggle", "off"),
    ("Engine 3 rotation", "Engine 3 rotation", "Option to enable Engine3_R input port", "toggle", "off"),
    ("Engine 4 rotation", "Engine 4 rotation", "Option to enable Engine4_R input port", "toggle", "off"),
    ("Rudder translation", "Rudder translation", "Option to enable Rudder_T input port", "toggle", "off"),
    ("Elevator translation", "Elevator translation", "Option to enable Elevator_T input port", "toggle", "off"),
    ("Horizontal stab translation", "Horizontal stab translation", "Option to enable Horizontal_Stab_T input port", "toggle", "off"),
    ("Left aileron translation", "Left aileron translation", "Option to enable Left_Aileron_T input port", "toggle", "off"),
    ("Right aileron translation", "Right aileron translation", "Option to enable Right_Aileron_T input port", "toggle", "off"),
    ("Flaps set 1 translation", "Flaps set 1 translation", "Option to enable Flaps1_T input port", "toggle", "off"),
    ("Flaps set 2 translation", "Flaps set 2 translation", "Option to enable Flaps2_T input port", "toggle", "off"),
    ("Left spoiler translation", "Left spoiler translation", "Option to enable Left_Spoiler_T input port", "toggle", "off"),
    ("Right spoiler translation", "Right spoiler translation", "Option to enable Right_Spoiler_T input port", "toggle", "off"),
    ("Rudder rotation", "Rudder rotation", "Option to enable Rudder_R input port", "toggle", "off"),
    ("Elevator rotation", "Elevator rotation", "Option to enable Elevator_R input port", "toggle", "off"),
    ("Horizontal stab rotation", "Horizontal stab rotation", "Option to enable Horizontal_Stab_R input port", "toggle", "off"),
    ("Left aileron rotation", "Left aileron rotation", "Option to enable Left_Aileron_R input port", "toggle", "off"),
    ("Right aileron rotation", "Right aileron rotation", "Option to enable Right_Aileron_R input port", "toggle", "off"),
    ("Flaps set 1 rotation", "Flaps set 1 rotation", "Option to enable Flaps1_R input port", "toggle", "off"),
    ("Flaps set 2 rotation", "Flaps set 2 rotation", "Option to enable Flaps2_R input port", "toggle", "off"),
    ("Left spoiler rotation", "Left spoiler rotation", "Option to enable Left_Spoiler_R input port", "toggle", "off"),
    ("Right spoiler rotation", "Right spoiler rotation", "Option to enable Right_Spoiler_R input port", "toggle", "off"),
    ("Nose gear translation", "Nose gear translation", "Option to enable Nose_Gear_T input port", "toggle", "off"),
    ("Nose wheel translation", "Nose wheel translation", "Option to enable Nose_Wheel_T input port", "toggle", "off"),
    ("Nose gear door 1 translation", "Nose gear door 1 translation", "Option to enable Nose_Gear_Door1_T input port", "toggle", "off"),
    ("Nose gear door 2 translation", "Nose gear door 2 translation", "Option to enable Nose_Gear_Door2_T input port", "toggle", "off"),
    ("Left gear translation", "Left gear translation", "Option to enable Left_Gear_T input port", "toggle", "off"),
    ("Left wheel translation", "Left wheel translation", "Option to enable Left_Wheel_T input port", "toggle", "off"),
    ("Left gear link translation", "Left gear link translation", "Option to enable Left_Gear_Link_T input port", "toggle", "off"),
    ("Left gear door 1 translation", "Left gear door 1 translation", "Option to enable Left_Gear_Door1_T input port", "toggle", "off"),
    ("Left gear door 2 translation", "Left gear door 2 translation", "Option to enable Left_Gear_Door2_T input port", "toggle", "off"),
    ("Left gear door 2.2 translation", "Left gear door 2.2 translation", "Option to enable Left_Gear_Door2_2_T input port", "toggle", "off"),
    ("Right gear translation", "Right gear translation", "Option to enable Right_Gear_T input port", "toggle", "off"),
    ("Right wheel translation", "Right wheel translation", "Option to enable Right_Wheel_T input port", "toggle", "off"),
    ("Right gear link translation", "Right gear link translation", "Option to enable Right_Gear_Link_T input port", "toggle", "off"),
    ("Right gear door 1 translation", "Right gear door 1 translation", "Option to enable Right_Gear_Door1_T input port", "toggle", "off"),
    ("Right gear door 2 translation", "Right gear door 2 translation", "Option to enable Right_Gear_Door2_T input port", "toggle", "off"),
    ("Right gear door 2.2 translation", "Right gear door 2.2 translation", "Option to enable Right_Gear_Door2_2_T input port", "toggle", "off"),
    ("Nose gear rotation", "Nose gear rotation", "Option to enable Nose_Gear_R input port", "toggle", "off"),
    ("Nose wheel rotation", "Nose wheel rotation", "Option to enable Nose_Wheel_R input port", "toggle", "off"),
    ("Nose gear door 1 rotation", "Nose gear door 1 rotation", "Option to enable Nose_Gear_Door1_R input port", "toggle", "off"),
    ("Nose gear door 2 rotation", "Nose gear door 2 rotation", "Option to enable Nose_Gear_Door2_T input port", "toggle", "off"),
    ("Left gear rotation", "Left gear rotation", "Option to enable Left_Gear_R input port", "toggle", "off"),
    ("Left wheel rotation", "Left wheel rotation", "Option to enable Left_Wheel_R input port", "toggle", "off"),
    ("Left gear link rotation", "Left gear link rotation", "Option to enable Left_Gear_Link_R input port", "toggle", "off"),
    ("Left gear door 1 rotation", "Left gear door 1 rotation", "Option to enable Left_Gear_Door1_R input port", "toggle", "off"),
    ("Left gear door 2 rotation", "Left gear door 2 rotation", "Option to enable Left_Gear_Door2_R input port", "toggle", "off"),
    ("Left gear door 2.2 rotation", "Left gear door 2.2 rotation", "Option to enable Left_Gear_Door2_2_R input port", "toggle", "off"),
    ("Right gear rotation", "Right gear rotation", "Option to enable Right_Gear_R input port", "toggle", "off"),
    ("Right wheel rotation", "Right wheel rotation", "Option to enable Right_Wheel_R input port", "toggle", "off"),
    ("Right gear link rotation", "Right gear link rotation", "Option to enable Right_Gear_Link_R input port", "toggle", "off"),
    ("Right gear door 1 rotation", "Right gear door 1 rotation", "Option to enable Right_Gear_Door1_R input port", "toggle", "off"),
    ("Right gear door 2 rotation", "Right gear door 2 rotation", "Option to enable Right_Gear_Door2_R input port", "toggle", "off"),
    ("Right gear door 2.2 rotation", "Right gear door 2.2 rotation", "Option to enable Right_Gear_Door2_2_R input port", "toggle", "off"),
    ("Select input coordinate frame", "Select input coordinate frame", "Input coordinate frame", "choice", "NED"),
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
        parts.append("Option to enable Engine1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine1_T input port = on")
    else:
        parts.append("Option to enable Engine1_T input port = off")
    # Engine 2 translation：开关量，if/else 分支
    _v = _get(values, "Engine 2 translation")
    if _v is None:
        parts.append("Option to enable Engine2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine2_T input port = on")
    else:
        parts.append("Option to enable Engine2_T input port = off")
    # Engine 3 translation：开关量，if/else 分支
    _v = _get(values, "Engine 3 translation")
    if _v is None:
        parts.append("Option to enable Engine3_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine3_T input port = on")
    else:
        parts.append("Option to enable Engine3_T input port = off")
    # Engine 4 translation：开关量，if/else 分支
    _v = _get(values, "Engine 4 translation")
    if _v is None:
        parts.append("Option to enable Engine4_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine4_T input port = on")
    else:
        parts.append("Option to enable Engine4_T input port = off")
    # Engine 1 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 1 rotation")
    if _v is None:
        parts.append("Option to enable Engine1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine1_R input port = on")
    else:
        parts.append("Option to enable Engine1_R input port = off")
    # Engine 2 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 2 rotation")
    if _v is None:
        parts.append("Option to enable Engine2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine2_R input port = on")
    else:
        parts.append("Option to enable Engine2_R input port = off")
    # Engine 3 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 3 rotation")
    if _v is None:
        parts.append("Option to enable Engine3_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine3_R input port = on")
    else:
        parts.append("Option to enable Engine3_R input port = off")
    # Engine 4 rotation：开关量，if/else 分支
    _v = _get(values, "Engine 4 rotation")
    if _v is None:
        parts.append("Option to enable Engine4_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Engine4_R input port = on")
    else:
        parts.append("Option to enable Engine4_R input port = off")
    # Rudder translation：开关量，if/else 分支
    _v = _get(values, "Rudder translation")
    if _v is None:
        parts.append("Option to enable Rudder_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Rudder_T input port = on")
    else:
        parts.append("Option to enable Rudder_T input port = off")
    # Elevator translation：开关量，if/else 分支
    _v = _get(values, "Elevator translation")
    if _v is None:
        parts.append("Option to enable Elevator_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Elevator_T input port = on")
    else:
        parts.append("Option to enable Elevator_T input port = off")
    # Horizontal stab translation：开关量，if/else 分支
    _v = _get(values, "Horizontal stab translation")
    if _v is None:
        parts.append("Option to enable Horizontal_Stab_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Horizontal_Stab_T input port = on")
    else:
        parts.append("Option to enable Horizontal_Stab_T input port = off")
    # Left aileron translation：开关量，if/else 分支
    _v = _get(values, "Left aileron translation")
    if _v is None:
        parts.append("Option to enable Left_Aileron_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Aileron_T input port = on")
    else:
        parts.append("Option to enable Left_Aileron_T input port = off")
    # Right aileron translation：开关量，if/else 分支
    _v = _get(values, "Right aileron translation")
    if _v is None:
        parts.append("Option to enable Right_Aileron_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Aileron_T input port = on")
    else:
        parts.append("Option to enable Right_Aileron_T input port = off")
    # Flaps set 1 translation：开关量，if/else 分支
    _v = _get(values, "Flaps set 1 translation")
    if _v is None:
        parts.append("Option to enable Flaps1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Flaps1_T input port = on")
    else:
        parts.append("Option to enable Flaps1_T input port = off")
    # Flaps set 2 translation：开关量，if/else 分支
    _v = _get(values, "Flaps set 2 translation")
    if _v is None:
        parts.append("Option to enable Flaps2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Flaps2_T input port = on")
    else:
        parts.append("Option to enable Flaps2_T input port = off")
    # Left spoiler translation：开关量，if/else 分支
    _v = _get(values, "Left spoiler translation")
    if _v is None:
        parts.append("Option to enable Left_Spoiler_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Spoiler_T input port = on")
    else:
        parts.append("Option to enable Left_Spoiler_T input port = off")
    # Right spoiler translation：开关量，if/else 分支
    _v = _get(values, "Right spoiler translation")
    if _v is None:
        parts.append("Option to enable Right_Spoiler_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Spoiler_T input port = on")
    else:
        parts.append("Option to enable Right_Spoiler_T input port = off")
    # Rudder rotation：开关量，if/else 分支
    _v = _get(values, "Rudder rotation")
    if _v is None:
        parts.append("Option to enable Rudder_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Rudder_R input port = on")
    else:
        parts.append("Option to enable Rudder_R input port = off")
    # Elevator rotation：开关量，if/else 分支
    _v = _get(values, "Elevator rotation")
    if _v is None:
        parts.append("Option to enable Elevator_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Elevator_R input port = on")
    else:
        parts.append("Option to enable Elevator_R input port = off")
    # Horizontal stab rotation：开关量，if/else 分支
    _v = _get(values, "Horizontal stab rotation")
    if _v is None:
        parts.append("Option to enable Horizontal_Stab_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Horizontal_Stab_R input port = on")
    else:
        parts.append("Option to enable Horizontal_Stab_R input port = off")
    # Left aileron rotation：开关量，if/else 分支
    _v = _get(values, "Left aileron rotation")
    if _v is None:
        parts.append("Option to enable Left_Aileron_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Aileron_R input port = on")
    else:
        parts.append("Option to enable Left_Aileron_R input port = off")
    # Right aileron rotation：开关量，if/else 分支
    _v = _get(values, "Right aileron rotation")
    if _v is None:
        parts.append("Option to enable Right_Aileron_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Aileron_R input port = on")
    else:
        parts.append("Option to enable Right_Aileron_R input port = off")
    # Flaps set 1 rotation：开关量，if/else 分支
    _v = _get(values, "Flaps set 1 rotation")
    if _v is None:
        parts.append("Option to enable Flaps1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Flaps1_R input port = on")
    else:
        parts.append("Option to enable Flaps1_R input port = off")
    # Flaps set 2 rotation：开关量，if/else 分支
    _v = _get(values, "Flaps set 2 rotation")
    if _v is None:
        parts.append("Option to enable Flaps2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Flaps2_R input port = on")
    else:
        parts.append("Option to enable Flaps2_R input port = off")
    # Left spoiler rotation：开关量，if/else 分支
    _v = _get(values, "Left spoiler rotation")
    if _v is None:
        parts.append("Option to enable Left_Spoiler_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Spoiler_R input port = on")
    else:
        parts.append("Option to enable Left_Spoiler_R input port = off")
    # Right spoiler rotation：开关量，if/else 分支
    _v = _get(values, "Right spoiler rotation")
    if _v is None:
        parts.append("Option to enable Right_Spoiler_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Spoiler_R input port = on")
    else:
        parts.append("Option to enable Right_Spoiler_R input port = off")
    # Nose gear translation：开关量，if/else 分支
    _v = _get(values, "Nose gear translation")
    if _v is None:
        parts.append("Option to enable Nose_Gear_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Gear_T input port = on")
    else:
        parts.append("Option to enable Nose_Gear_T input port = off")
    # Nose wheel translation：开关量，if/else 分支
    _v = _get(values, "Nose wheel translation")
    if _v is None:
        parts.append("Option to enable Nose_Wheel_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Wheel_T input port = on")
    else:
        parts.append("Option to enable Nose_Wheel_T input port = off")
    # Nose gear door 1 translation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 1 translation")
    if _v is None:
        parts.append("Option to enable Nose_Gear_Door1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Gear_Door1_T input port = on")
    else:
        parts.append("Option to enable Nose_Gear_Door1_T input port = off")
    # Nose gear door 2 translation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 2 translation")
    if _v is None:
        parts.append("Option to enable Nose_Gear_Door2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Gear_Door2_T input port = on")
    else:
        parts.append("Option to enable Nose_Gear_Door2_T input port = off")
    # Left gear translation：开关量，if/else 分支
    _v = _get(values, "Left gear translation")
    if _v is None:
        parts.append("Option to enable Left_Gear_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_T input port = on")
    else:
        parts.append("Option to enable Left_Gear_T input port = off")
    # Left wheel translation：开关量，if/else 分支
    _v = _get(values, "Left wheel translation")
    if _v is None:
        parts.append("Option to enable Left_Wheel_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Wheel_T input port = on")
    else:
        parts.append("Option to enable Left_Wheel_T input port = off")
    # Left gear link translation：开关量，if/else 分支
    _v = _get(values, "Left gear link translation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Link_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Link_T input port = on")
    else:
        parts.append("Option to enable Left_Gear_Link_T input port = off")
    # Left gear door 1 translation：开关量，if/else 分支
    _v = _get(values, "Left gear door 1 translation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Door1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Door1_T input port = on")
    else:
        parts.append("Option to enable Left_Gear_Door1_T input port = off")
    # Left gear door 2 translation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2 translation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Door2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Door2_T input port = on")
    else:
        parts.append("Option to enable Left_Gear_Door2_T input port = off")
    # Left gear door 2.2 translation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2.2 translation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Door2_2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Door2_2_T input port = on")
    else:
        parts.append("Option to enable Left_Gear_Door2_2_T input port = off")
    # Right gear translation：开关量，if/else 分支
    _v = _get(values, "Right gear translation")
    if _v is None:
        parts.append("Option to enable Right_Gear_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_T input port = on")
    else:
        parts.append("Option to enable Right_Gear_T input port = off")
    # Right wheel translation：开关量，if/else 分支
    _v = _get(values, "Right wheel translation")
    if _v is None:
        parts.append("Option to enable Right_Wheel_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Wheel_T input port = on")
    else:
        parts.append("Option to enable Right_Wheel_T input port = off")
    # Right gear link translation：开关量，if/else 分支
    _v = _get(values, "Right gear link translation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Link_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Link_T input port = on")
    else:
        parts.append("Option to enable Right_Gear_Link_T input port = off")
    # Right gear door 1 translation：开关量，if/else 分支
    _v = _get(values, "Right gear door 1 translation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Door1_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Door1_T input port = on")
    else:
        parts.append("Option to enable Right_Gear_Door1_T input port = off")
    # Right gear door 2 translation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2 translation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Door2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Door2_T input port = on")
    else:
        parts.append("Option to enable Right_Gear_Door2_T input port = off")
    # Right gear door 2.2 translation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2.2 translation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Door2_2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Door2_2_T input port = on")
    else:
        parts.append("Option to enable Right_Gear_Door2_2_T input port = off")
    # Nose gear rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear rotation")
    if _v is None:
        parts.append("Option to enable Nose_Gear_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Gear_R input port = on")
    else:
        parts.append("Option to enable Nose_Gear_R input port = off")
    # Nose wheel rotation：开关量，if/else 分支
    _v = _get(values, "Nose wheel rotation")
    if _v is None:
        parts.append("Option to enable Nose_Wheel_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Wheel_R input port = on")
    else:
        parts.append("Option to enable Nose_Wheel_R input port = off")
    # Nose gear door 1 rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 1 rotation")
    if _v is None:
        parts.append("Option to enable Nose_Gear_Door1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Gear_Door1_R input port = on")
    else:
        parts.append("Option to enable Nose_Gear_Door1_R input port = off")
    # Nose gear door 2 rotation：开关量，if/else 分支
    _v = _get(values, "Nose gear door 2 rotation")
    if _v is None:
        parts.append("Option to enable Nose_Gear_Door2_T input port = off")
    elif _on(_v):
        parts.append("Option to enable Nose_Gear_Door2_T input port = on")
    else:
        parts.append("Option to enable Nose_Gear_Door2_T input port = off")
    # Left gear rotation：开关量，if/else 分支
    _v = _get(values, "Left gear rotation")
    if _v is None:
        parts.append("Option to enable Left_Gear_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_R input port = on")
    else:
        parts.append("Option to enable Left_Gear_R input port = off")
    # Left wheel rotation：开关量，if/else 分支
    _v = _get(values, "Left wheel rotation")
    if _v is None:
        parts.append("Option to enable Left_Wheel_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Wheel_R input port = on")
    else:
        parts.append("Option to enable Left_Wheel_R input port = off")
    # Left gear link rotation：开关量，if/else 分支
    _v = _get(values, "Left gear link rotation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Link_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Link_R input port = on")
    else:
        parts.append("Option to enable Left_Gear_Link_R input port = off")
    # Left gear door 1 rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door 1 rotation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Door1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Door1_R input port = on")
    else:
        parts.append("Option to enable Left_Gear_Door1_R input port = off")
    # Left gear door 2 rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2 rotation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Door2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Door2_R input port = on")
    else:
        parts.append("Option to enable Left_Gear_Door2_R input port = off")
    # Left gear door 2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Left gear door 2.2 rotation")
    if _v is None:
        parts.append("Option to enable Left_Gear_Door2_2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Left_Gear_Door2_2_R input port = on")
    else:
        parts.append("Option to enable Left_Gear_Door2_2_R input port = off")
    # Right gear rotation：开关量，if/else 分支
    _v = _get(values, "Right gear rotation")
    if _v is None:
        parts.append("Option to enable Right_Gear_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_R input port = on")
    else:
        parts.append("Option to enable Right_Gear_R input port = off")
    # Right wheel rotation：开关量，if/else 分支
    _v = _get(values, "Right wheel rotation")
    if _v is None:
        parts.append("Option to enable Right_Wheel_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Wheel_R input port = on")
    else:
        parts.append("Option to enable Right_Wheel_R input port = off")
    # Right gear link rotation：开关量，if/else 分支
    _v = _get(values, "Right gear link rotation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Link_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Link_R input port = on")
    else:
        parts.append("Option to enable Right_Gear_Link_R input port = off")
    # Right gear door 1 rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door 1 rotation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Door1_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Door1_R input port = on")
    else:
        parts.append("Option to enable Right_Gear_Door1_R input port = off")
    # Right gear door 2 rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2 rotation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Door2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Door2_R input port = on")
    else:
        parts.append("Option to enable Right_Gear_Door2_R input port = off")
    # Right gear door 2.2 rotation：开关量，if/else 分支
    _v = _get(values, "Right gear door 2.2 rotation")
    if _v is None:
        parts.append("Option to enable Right_Gear_Door2_2_R input port = off")
    elif _on(_v):
        parts.append("Option to enable Right_Gear_Door2_2_R input port = on")
    else:
        parts.append("Option to enable Right_Gear_Door2_2_R input port = off")
    # Select input coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Select input coordinate frame")
    if _v is None:
        parts.append("Input coordinate frame = NED")
    elif _same(_v, "NED"):
        parts.append("Input coordinate frame = NED")
    elif _same(_v, "Fixed-frame"):
        parts.append("Input coordinate frame = Fixed-frame")
    elif _same(_v, "ICRF"):
        parts.append("Input coordinate frame = ICRF")
    else:
        parts.append("Input coordinate frame = " + _one(_v))

