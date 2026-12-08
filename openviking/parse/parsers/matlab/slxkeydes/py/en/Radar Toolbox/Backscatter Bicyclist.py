# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Radar Toolbox/Backscatter_Bicyclist.md
"""块描述：Backscatter Bicyclist（Radar Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Backscatter Bicyclist"
TITLE = "Backscatter Bicyclist"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Radar Toolbox/Backscatter_Bicyclist.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Backscatter signals from bicyclist"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Backscatter Bicyclist block simulates backscattered radar signals reflected from a moving bicyclist. The bicyclist consists of the bicycle and its rider."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Incident radar signals complex-valued M -by- N matrix"),
    ("AngH", "input", "Bicyclist heading 0.0 | scalar"),
    ("Ang", "input", "Directions of incident signals real-valued 2-by- N vector"),
    ("Speed", "input", "Bicyclist speed nonnegative scalar"),
    ("Coast", "input", "Bicyclist coasting state false | true"),
    ("Y", "output", "Combined reflected radar signals complex-valued M -by-1 column vector"),
    ("Pos", "output", "Positions of scatterers real-valued 3-by- N matrix"),
    ("Vel", "output", "Velocity scatterers real-valued 3-by- N matrix"),
    ("Ax", "output", "Orientation of scatterers real-valued 3-by-3 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of wheel spokes", "Number of wheel spokes", "Number of spokes per wheel", "value", "20"),
    ("Gear transmission ratio", "Gear transmission ratio", "Ratio of wheel rotations to pedal rotations", "value", "1.5"),
    ("Signal carrier frequency (Hz)", "Signal carrier frequency (Hz)", "Carrier frequency", "value", "77e9"),
    ("Initial position (m)", "Initial position (m)", "Initial position of bicyclist", "value", "[0;0;0]"),
    ("Initial heading direction (deg)", "Initial heading direction (deg)", "Initial heading of bicyclist", "value", "0"),
    ("Initial bicyclist speed (m/s)", "Initial bicyclist speed (m/s)", "Initial speed of bicyclist", "value", "4"),
    ("Propagation speed (m/s)", "Propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("RCS pattern", "RCS pattern", "Source of RCS pattern", "choice", "Auto"),
    ("Azimuth angles (deg)", "Azimuth angles (deg)", "Azimuth angles", "value", "[-180:180]"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "Elevation angles", "value", "[-90:90]"),
    ("Radar cross section pattern (square meters)", "Radar cross section pattern (square meters)", "Radar cross-section pattern 1-by-361 real-valued", "value", None),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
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
    # Number of wheel spokes：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of wheel spokes")
    if _v in (None, ''):
        parts.append("Number of spokes per wheel = 20")
    else:
        parts.append("Number of spokes per wheel = " + _one(_v))
    # Gear transmission ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear transmission ratio")
    if _v in (None, ''):
        parts.append("Ratio of wheel rotations to pedal rotations = 1.5")
    else:
        parts.append("Ratio of wheel rotations to pedal rotations = " + _one(_v))
    # Signal carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("Carrier frequency = 77e9")
    else:
        parts.append("Carrier frequency = " + _one(_v))
    # Initial position (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position (m)")
    if _v in (None, ''):
        parts.append("Initial position of bicyclist = [0;0;0]")
    else:
        parts.append("Initial position of bicyclist = " + _one(_v))
    # Initial heading direction (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial heading direction (deg)")
    if _v in (None, ''):
        parts.append("Initial heading of bicyclist = 0")
    else:
        parts.append("Initial heading of bicyclist = " + _one(_v))
    # Initial bicyclist speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial bicyclist speed (m/s)")
    if _v in (None, ''):
        parts.append("Initial speed of bicyclist = 4")
    else:
        parts.append("Initial speed of bicyclist = " + _one(_v))
    # Propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # RCS pattern：选择量，按文档取值分支
    _v = _get(values, "RCS pattern")
    if _v is None:
        parts.append("Source of RCS pattern = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of RCS pattern = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of RCS pattern = Property")
    else:
        parts.append("Source of RCS pattern = " + _one(_v))
    # Azimuth angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles (deg)")
    if _v in (None, ''):
        parts.append("Azimuth angles = [-180:180]")
    else:
        parts.append("Azimuth angles = " + _one(_v))
    # Elevation angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles (deg)")
    if _v in (None, ''):
        parts.append("Elevation angles = [-90:90]")
    else:
        parts.append("Elevation angles = " + _one(_v))
    # Radar cross section pattern (square meters)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar cross section pattern (square meters)")
    if _v not in (None, ''):
        parts.append("Radar cross-section pattern 1-by-361 real-valued = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))

