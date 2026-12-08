# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Steering/Kinematic_Steering.md
"""块描述：Kinematic Steering（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Kinematic Steering"
TITLE = "Kinematic Steering"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Steering/Kinematic_Steering.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Kinematic steering for Ackerman, rack-and-pinion, and parallel steering mechanisms"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Kinematic Steering block implements a steering model to determine the left and right wheel angles for Ackerman, rack-and-pinion, and parallel steering mechanisms. The block uses the vehicle coordinate system."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("AngIn", "input", "Steering angle scalar"),
    ("PctAckIn", "input", "Ackerman percentage scalar"),
    ("Info", "output", "Bus signal bus"),
    ("AngLft", "output", "Left wheel angle scalar"),
    ("AngRght", "output", "Right wheel angle scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "Select steering type", "choice", "Ackerman"),
    ("Parametrized by", "Parametrized by", "Select parameterization", "choice", "Constant"),
    ("Location", "Location", "Select location", "choice", "Front"),
    ("Normalization factor, NrmlFctr", "Normalization factor, NrmlFctr", "Adjust the steering angle scalar", "value", None),
    ("Track width, TrckWdth", "Track width, TrckWdth", "Width", "value", "1"),
    ("Wheel base, WhlBase", "Wheel base, WhlBase", "Base", "value", "1.524"),
    ("Deadband, Db", "Deadband, Db", "Deadband", "value", "0"),
    ("Steering range, StrgRng", "Steering range, StrgRng", "Steering wheel angle input range", "value", "1.25*pi"),
    ("Steering ratio, StrgRatio", "Steering ratio, StrgRatio", "Ratio", "value", "100"),
    ("Steering angle breakpoints, StrgAngBpts", "Steering angle breakpoints, StrgAngBpts", "Breakpoints", "value", "[-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]"),
    ("Steering ratio table, StrgRatioTbl", "Steering ratio table, StrgRatioTbl", "Table", "value", "[13.5000 13.3750 13.2500 13.1250 13.0000 13.0000 13.0000 13.1250 13.2500 13.3750 13.5000]"),
    ("Steering arm length, StrgArmLngth", "Steering arm length, StrgArmLngth", "Length", "value", "0.1"),
    ("Rack casing length, RckCsLngth", "Rack casing length, RckCsLngth", "Length", "value", "0.5"),
    ("Tie rod length, TieRodLngth", "Tie rod length, TieRodLngth", "Length", "value", "0.248"),
    ("Distance between axis and rack, D", "Distance between axis and rack, D", "Distance", "value", "0.2"),
    ("Pinion radius, PnnRadius", "Pinion radius, PnnRadius", "Radius", "value", "0.0057"),
    ("Pinion radius table, PnnRadiusTbl", "Pinion radius table, PnnRadiusTbl", "Table", "value", "[0.0055 0.0055 0.0056 0.0057 0.0057 0.0057 0.0058 0.0057 0.0056 0.0055 0.0055]"),
    ("Input Percent Ackerman", "Input Percent Ackerman", "Create PctAckIn input port", "toggle", "off"),
    ("Percent Ackerman, PctAck", "Percent Ackerman, PctAck", "Percent", "value", "Ackerman constant 100"),
    ("Percent Ackerman table, PctAckTbl", "Percent Ackerman table, PctAckTbl", "Percent", "value", "Ackerman table ones(1,11)*100"),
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
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("Select steering type = Ackerman")
    elif _same(_v, "Ackerman"):
        parts.append("Select steering type = Ackerman")
    elif _same(_v, "Rack and pinion"):
        parts.append("Select steering type = Rack and pinion")
    elif _same(_v, "Parallel"):
        parts.append("Select steering type = Parallel")
    else:
        parts.append("Select steering type = " + _one(_v))
    # Parametrized by：选择量，按文档取值分支
    _v = _get(values, "Parametrized by")
    if _v is None:
        parts.append("Select parameterization = Constant")
    elif _same(_v, "Constant"):
        parts.append("Select parameterization = Constant")
    elif _same(_v, "Lookup table"):
        parts.append("Select parameterization = Lookup table")
    else:
        parts.append("Select parameterization = " + _one(_v))
    # Location：选择量，按文档取值分支
    _v = _get(values, "Location")
    if _v is None:
        parts.append("Select location = Front")
    elif _same(_v, "Front"):
        parts.append("Select location = Front")
    elif _same(_v, "Rear"):
        parts.append("Select location = Rear")
    else:
        parts.append("Select location = " + _one(_v))
    # Normalization factor, NrmlFctr：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalization factor, NrmlFctr")
    if _v not in (None, ''):
        parts.append("Adjust the steering angle scalar = " + _one(_v))
    # Track width, TrckWdth：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width, TrckWdth")
    if _v in (None, ''):
        parts.append("Width = 1")
    else:
        parts.append("Width = " + _one(_v))
    # Wheel base, WhlBase：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel base, WhlBase")
    if _v in (None, ''):
        parts.append("Base = 1.524")
    else:
        parts.append("Base = " + _one(_v))
    # Deadband, Db：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband, Db")
    if _v in (None, ''):
        parts.append("Deadband = 0")
    else:
        parts.append("Deadband = " + _one(_v))
    # Steering range, StrgRng：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering range, StrgRng")
    if _v in (None, ''):
        parts.append("Steering wheel angle input range = 1.25*pi")
    else:
        parts.append("Steering wheel angle input range = " + _one(_v))
    # Steering ratio, StrgRatio：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering ratio, StrgRatio")
    if _v in (None, ''):
        parts.append("Ratio = 100")
    else:
        parts.append("Ratio = " + _one(_v))
    # Steering angle breakpoints, StrgAngBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, StrgAngBpts")
    if _v in (None, ''):
        parts.append("Breakpoints = [-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Steering ratio table, StrgRatioTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering ratio table, StrgRatioTbl")
    if _v in (None, ''):
        parts.append("Table = [13.5000 13.3750 13.2500 13.1250 13.0000 13.0000 13.0000 13.1250 13.2500 13.3750 13.5000]")
    else:
        parts.append("Table = " + _one(_v))
    # Steering arm length, StrgArmLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering arm length, StrgArmLngth")
    if _v in (None, ''):
        parts.append("Length = 0.1")
    else:
        parts.append("Length = " + _one(_v))
    # Rack casing length, RckCsLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack casing length, RckCsLngth")
    if _v in (None, ''):
        parts.append("Length = 0.5")
    else:
        parts.append("Length = " + _one(_v))
    # Tie rod length, TieRodLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Tie rod length, TieRodLngth")
    if _v in (None, ''):
        parts.append("Length = 0.248")
    else:
        parts.append("Length = " + _one(_v))
    # Distance between axis and rack, D：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance between axis and rack, D")
    if _v in (None, ''):
        parts.append("Distance = 0.2")
    else:
        parts.append("Distance = " + _one(_v))
    # Pinion radius, PnnRadius：要填值或数据，取实例值或占位符
    _v = _get(values, "Pinion radius, PnnRadius")
    if _v in (None, ''):
        parts.append("Radius = 0.0057")
    else:
        parts.append("Radius = " + _one(_v))
    # Pinion radius table, PnnRadiusTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Pinion radius table, PnnRadiusTbl")
    if _v in (None, ''):
        parts.append("Table = [0.0055 0.0055 0.0056 0.0057 0.0057 0.0057 0.0058 0.0057 0.0056 0.0055 0.0055]")
    else:
        parts.append("Table = " + _one(_v))
    # Input Percent Ackerman：开关量，if/else 分支
    _v = _get(values, "Input Percent Ackerman")
    if _v is None:
        parts.append("Create PctAckIn input port = off")
    elif _on(_v):
        parts.append("Create PctAckIn input port = on")
    else:
        parts.append("Create PctAckIn input port = off")
    # Percent Ackerman, PctAck：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman, PctAck")
    if _v in (None, ''):
        parts.append("Percent = Ackerman constant 100")
    else:
        parts.append("Percent = " + _one(_v))
    # Percent Ackerman table, PctAckTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman table, PctAckTbl")
    if _v in (None, ''):
        parts.append("Percent = Ackerman table ones(1,11)*100")
    else:
        parts.append("Percent = " + _one(_v))

