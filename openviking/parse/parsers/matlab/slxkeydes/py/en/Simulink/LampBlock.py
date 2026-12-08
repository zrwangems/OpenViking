# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Dashboard/Lamp.md
"""块描述：LampBlock（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LampBlock"
TITLE = "Lamp"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Dashboard/Lamp.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Adaptive_Cruise_Control.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Adaptive_Cruise_Control_Failure.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Antilock_Brake_System.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Check_Engine.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Check_Engine2.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Cruise_Control.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Eco_Mode.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Electronic_Stability.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Engine.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Engine_Coolant_Temp.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Engine_Failure.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Engine_Heating.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Engine_Oil.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Exterior_Bulb_Failure.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Front_Fog_Light.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Fuel.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Hazards.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Headlamp_Leveling.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/High_Beams.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Hill_Descent_Control.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Lighting_Switch.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Low_Beams.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Parking_Assistance.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Rear_Fog_Light.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Side_Lights.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Stability_Control.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Stability_Control_Off.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Tire_Monitor.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Traction_Control.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Traction_Control_Failure.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Traction_Control_Off.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Turn_Signal_Left.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Turn_Signal_Right.md",
    "Simulink/Dashboard/Basic Shape Icons/Check1.md",
    "Simulink/Dashboard/Basic Shape Icons/Check2.md",
    "Simulink/Dashboard/Basic Shape Icons/Check3.md",
    "Simulink/Dashboard/Basic Shape Icons/Check4.md",
    "Simulink/Dashboard/Basic Shape Icons/Circle.md",
    "Simulink/Dashboard/Basic Shape Icons/Ex1.md",
    "Simulink/Dashboard/Basic Shape Icons/Ex2.md",
    "Simulink/Dashboard/Basic Shape Icons/Ex3.md",
    "Simulink/Dashboard/Basic Shape Icons/Ex4.md",
    "Simulink/Dashboard/Basic Shape Icons/Face.md",
    "Simulink/Dashboard/Basic Shape Icons/Frown1.md",
    "Simulink/Dashboard/Basic Shape Icons/Frown2.md",
    "Simulink/Dashboard/Basic Shape Icons/Hexagon.md",
    "Simulink/Dashboard/Basic Shape Icons/Pentagon.md",
    "Simulink/Dashboard/Basic Shape Icons/Rectangle.md",
    "Simulink/Dashboard/Basic Shape Icons/Smile1.md",
    "Simulink/Dashboard/Basic Shape Icons/Smile2.md",
    "Simulink/Dashboard/Basic Shape Icons/Solid_Face.md",
    "Simulink/Dashboard/Basic Shape Icons/Solid_Frown1.md",
    "Simulink/Dashboard/Basic Shape Icons/Solid_Frown2.md",
    "Simulink/Dashboard/Basic Shape Icons/Solid_Smile1.md",
    "Simulink/Dashboard/Basic Shape Icons/Solid_Smile2.md",
    "Simulink/Dashboard/Basic Shape Icons/Square.md",
    "Simulink/Dashboard/Basic Shape Icons/Triangle.md",
    "Simulink/Dashboard/Wireless Icons/Network.md",
    "Simulink/Dashboard/Wireless Icons/Network3G.md",
    "Simulink/Dashboard/Wireless Icons/Network4G.md",
    "Simulink/Dashboard/Wireless Icons/Network5G.md",
    "Simulink/Dashboard/Wireless Icons/Network_No_Signal.md",
    "Simulink/Dashboard/Wireless Icons/Network_Transmission.md",
    "Simulink/Dashboard/Automotive Indicator Lamps/Battery.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display color that reflects signal value on lamp"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Lamp block displays a color that indicates the value of the connected signal. To configure the Lamp block to provide the information you need during simulation, specify one or more states, which pair a signal value with a color for the…"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "Connection", "Signal to connect and display signal connection options", "value", None),
    ("States", "States", "Signal value and color pairs scalar and RGB vector", "value", None),
    ("Icon", "Icon", "Lamp block appearance SVG image", "value", None),
    ("Label", "Label", "Block label position", "choice", "Top"),
    ("Opacity", "Opacity", "Block opacity", "value", "1"),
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
    # Connection：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("Signal to connect and display signal connection options = " + _one(_v))
    # States：要填值或数据，取实例值或占位符
    _v = _get(values, "States")
    if _v not in (None, ''):
        parts.append("Signal value and color pairs scalar and RGB vector = " + _one(_v))
    # Icon：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon")
    if _v not in (None, ''):
        parts.append("Lamp block appearance SVG image = " + _one(_v))
    # Label：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("Block label position = Top")
    elif _same(_v, "Top"):
        parts.append("Block label position = Top")
    elif _same(_v, "Bottom"):
        parts.append("Block label position = Bottom")
    elif _same(_v, "Hide"):
        parts.append("Block label position = Hide")
    else:
        parts.append("Block label position = " + _one(_v))
    # Opacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("Block opacity = 1")
    else:
        parts.append("Block opacity = " + _one(_v))

