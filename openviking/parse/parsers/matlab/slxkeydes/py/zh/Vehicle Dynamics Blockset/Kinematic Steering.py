# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Steering/Kinematic_Steering.md
"""块描述：Kinematic Steering（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Kinematic Steering"
TITLE = "Kinematic Steering"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Steering/Kinematic_Steering.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Ackerman、齿轮齿条式和平行转向机构的运动学转向"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Kinematic Steering 模块实现转向模型，用于确定 Ackerman、齿轮齿条和平行转向机构的左轮和右轮转角。该模块使用车辆坐标系。 要指定转向类型，请使用 Type 参数。 要指定转向机构的数据类型，请使用 Parametrized by 参数。 使用 Steered axle 参数指定是前轴转向还是后轴转向。 Ackerman 对于理想 Ackerman 转向，车轮转角具有共同的转弯圆。 要计算理想车轮转角，模块使用以下方程。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("AngIn", "input", "转向角 scalar"),
    ("PctAckIn", "input", "Ackerman 百分比 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("AngLft", "output", "左轮转角 scalar"),
    ("AngRght", "output", "右轮转角 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type", "Type", "选择转向类型", "choice", "Ackerman"),
    ("Parametrized by", "Parametrized by", "选择参数化", "choice", "Constant"),
    ("Location", "Location", "选择位置", "choice", "Front"),
    ("Normalization factor, NrmlFctr", "Normalization factor, NrmlFctr", "调整转向角 scalar", "value", None),
    ("Track width, TrckWdth", "Track width, TrckWdth", "宽度", "value", "1"),
    ("Wheel base, WhlBase", "Wheel base, WhlBase", "Base", "value", "1.524"),
    ("Deadband, Db", "Deadband, Db", "死区", "value", "0"),
    ("Steering range, StrgRng", "Steering range, StrgRng", "方向盘转角输入范围", "value", "1.25*pi"),
    ("Steering ratio, StrgRatio", "Steering ratio, StrgRatio", "比值", "value", "100"),
    ("Steering angle breakpoints, StrgAngBpts", "Steering angle breakpoints, StrgAngBpts", "断点", "value", "[-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]"),
    ("Steering ratio table, StrgRatioTbl", "Steering ratio table, StrgRatioTbl", "表", "value", "[13.5000 13.3750 13.2500 13.1250 13.0000 13.0000 13.0000 13.1250 13.2500 13.3750 13.5000]"),
    ("Steering arm length, StrgArmLngth", "Steering arm length, StrgArmLngth", "长度", "value", "0.1"),
    ("Rack casing length, RckCsLngth", "Rack casing length, RckCsLngth", "长度", "value", "0.5"),
    ("Tie rod length, TieRodLngth", "Tie rod length, TieRodLngth", "长度", "value", "0.248"),
    ("Distance between axis and rack, D", "Distance between axis and rack, D", "距离", "value", "0.2"),
    ("Pinion radius, PnnRadius", "Pinion radius, PnnRadius", "半径", "value", "0.0057"),
    ("Pinion radius table, PnnRadiusTbl", "Pinion radius table, PnnRadiusTbl", "表", "value", "[0.0055 0.0055 0.0056 0.0057 0.0057 0.0057 0.0058 0.0057 0.0056 0.0055 0.0055]"),
    ("Input Percent Ackerman", "Input Percent Ackerman", "创建 PctAckIn 输入端口", "toggle", "off"),
    ("Percent Ackerman, PctAck", "Percent Ackerman, PctAck", "阿克曼百分比常量", "value", "Ackerman constant 100"),
    ("Percent Ackerman table, PctAckTbl", "Percent Ackerman table, PctAckTbl", "阿克曼百分比表", "value", "Ackerman table ones(1,11)*100"),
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
        parts.append("选择转向类型 = Ackerman")
    elif _same(_v, "Ackerman"):
        parts.append("选择转向类型 = Ackerman")
    elif _same(_v, "Rack and pinion"):
        parts.append("选择转向类型 = Rack and pinion")
    elif _same(_v, "Parallel"):
        parts.append("选择转向类型 = Parallel")
    else:
        parts.append("选择转向类型 = " + _one(_v))
    # Parametrized by：选择量，按文档取值分支
    _v = _get(values, "Parametrized by")
    if _v is None:
        parts.append("选择参数化 = Constant")
    elif _same(_v, "Constant"):
        parts.append("选择参数化 = Constant")
    elif _same(_v, "Lookup table"):
        parts.append("选择参数化 = Lookup table")
    else:
        parts.append("选择参数化 = " + _one(_v))
    # Location：选择量，按文档取值分支
    _v = _get(values, "Location")
    if _v is None:
        parts.append("选择位置 = Front")
    elif _same(_v, "Front"):
        parts.append("选择位置 = Front")
    elif _same(_v, "Rear"):
        parts.append("选择位置 = Rear")
    else:
        parts.append("选择位置 = " + _one(_v))
    # Normalization factor, NrmlFctr：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalization factor, NrmlFctr")
    if _v not in (None, ''):
        parts.append("调整转向角 scalar = " + _one(_v))
    # Track width, TrckWdth：要填值或数据，取实例值或占位符
    _v = _get(values, "Track width, TrckWdth")
    if _v in (None, ''):
        parts.append("宽度 = 1")
    else:
        parts.append("宽度 = " + _one(_v))
    # Wheel base, WhlBase：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel base, WhlBase")
    if _v in (None, ''):
        parts.append("Base = 1.524")
    else:
        parts.append("Base = " + _one(_v))
    # Deadband, Db：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband, Db")
    if _v in (None, ''):
        parts.append("死区 = 0")
    else:
        parts.append("死区 = " + _one(_v))
    # Steering range, StrgRng：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering range, StrgRng")
    if _v in (None, ''):
        parts.append("方向盘转角输入范围 = 1.25*pi")
    else:
        parts.append("方向盘转角输入范围 = " + _one(_v))
    # Steering ratio, StrgRatio：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering ratio, StrgRatio")
    if _v in (None, ''):
        parts.append("比值 = 100")
    else:
        parts.append("比值 = " + _one(_v))
    # Steering angle breakpoints, StrgAngBpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle breakpoints, StrgAngBpts")
    if _v in (None, ''):
        parts.append("断点 = [-6.2832 -5.0265 -3.7699 -2.5133 -1.2566 0 1.2566 2.5133 3.7699 5.0265 6.2832]")
    else:
        parts.append("断点 = " + _one(_v))
    # Steering ratio table, StrgRatioTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering ratio table, StrgRatioTbl")
    if _v in (None, ''):
        parts.append("表 = [13.5000 13.3750 13.2500 13.1250 13.0000 13.0000 13.0000 13.1250 13.2500 13.3750 13.5000]")
    else:
        parts.append("表 = " + _one(_v))
    # Steering arm length, StrgArmLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering arm length, StrgArmLngth")
    if _v in (None, ''):
        parts.append("长度 = 0.1")
    else:
        parts.append("长度 = " + _one(_v))
    # Rack casing length, RckCsLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Rack casing length, RckCsLngth")
    if _v in (None, ''):
        parts.append("长度 = 0.5")
    else:
        parts.append("长度 = " + _one(_v))
    # Tie rod length, TieRodLngth：要填值或数据，取实例值或占位符
    _v = _get(values, "Tie rod length, TieRodLngth")
    if _v in (None, ''):
        parts.append("长度 = 0.248")
    else:
        parts.append("长度 = " + _one(_v))
    # Distance between axis and rack, D：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance between axis and rack, D")
    if _v in (None, ''):
        parts.append("距离 = 0.2")
    else:
        parts.append("距离 = " + _one(_v))
    # Pinion radius, PnnRadius：要填值或数据，取实例值或占位符
    _v = _get(values, "Pinion radius, PnnRadius")
    if _v in (None, ''):
        parts.append("半径 = 0.0057")
    else:
        parts.append("半径 = " + _one(_v))
    # Pinion radius table, PnnRadiusTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Pinion radius table, PnnRadiusTbl")
    if _v in (None, ''):
        parts.append("表 = [0.0055 0.0055 0.0056 0.0057 0.0057 0.0057 0.0058 0.0057 0.0056 0.0055 0.0055]")
    else:
        parts.append("表 = " + _one(_v))
    # Input Percent Ackerman：开关量，if/else 分支
    _v = _get(values, "Input Percent Ackerman")
    if _v is None:
        parts.append("创建 PctAckIn 输入端口 = 关")
    elif _on(_v):
        parts.append("创建 PctAckIn 输入端口 = 开")
    else:
        parts.append("创建 PctAckIn 输入端口 = 关")
    # Percent Ackerman, PctAck：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman, PctAck")
    if _v in (None, ''):
        parts.append("阿克曼百分比常量 = 100")
    else:
        parts.append("阿克曼百分比常量 = " + _one(_v))
    # Percent Ackerman table, PctAckTbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Percent Ackerman table, PctAckTbl")
    if _v in (None, ''):
        parts.append("阿克曼百分比表 = ones(1,11)*100")
    else:
        parts.append("阿克曼百分比表 = " + _one(_v))

