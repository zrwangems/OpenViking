# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Dashboard/Lamp.md
"""块描述：LampBlock（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LampBlock"
TITLE = "Lamp"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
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
SUMMARY = "显示反映信号灯上信号值的颜色"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Lamp 模块会显示一种颜色，用来指示其所连接的信号的值。要配置 Lamp 模块以提供仿真期间所需的信息，请指定一个或多个状态，这些状态将信号值与要显示的 Lamp 模块的颜色配对。您可以将 Lamp 模块与其他 Dashboard 模块结合使用，为您的模型构建包含各种控件和指示器的交互式仪表板。 您可以通过选择一个内置图标或上传您自己的自定义图标来更改 Lamp 模块的外观。内置图标包括基本形状、汽车指示灯和无线图标。"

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
    ("Connection", "连接", "要连接和显示的信号 信号连接选项", "value", None),
    ("States", "状态", "信号值和颜色对组 标量和 RGB 向量", "value", None),
    ("Icon", "图标", "Lamp 模块外观 SVG 图像", "value", None),
    ("Label", "标签", "模块标签位置", "choice", "Top"),
    ("Opacity", "不透明度", "模块不透明度", "value", "1"),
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
    # 连接：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("要连接和显示的信号 信号连接选项 = " + _one(_v))
    # 状态：要填值或数据，取实例值或占位符
    _v = _get(values, "States")
    if _v not in (None, ''):
        parts.append("信号值和颜色对组 标量和 RGB 向量 = " + _one(_v))
    # 图标：要填值或数据，取实例值或占位符
    _v = _get(values, "Icon")
    if _v not in (None, ''):
        parts.append("Lamp 模块外观 SVG 图像 = " + _one(_v))
    # 标签：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("模块标签位置 = Top")
    elif _same(_v, "Top"):
        parts.append("模块标签位置 = Top")
    elif _same(_v, "Bottom"):
        parts.append("模块标签位置 = Bottom")
    elif _same(_v, "Hide"):
        parts.append("模块标签位置 = Hide")
    else:
        parts.append("模块标签位置 = " + _one(_v))
    # 不透明度：要填值或数据，取实例值或占位符
    _v = _get(values, "Opacity")
    if _v in (None, ''):
        parts.append("模块不透明度 = 1")
    else:
        parts.append("模块不透明度 = " + _one(_v))

