# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Direction of Arrival/Beamscan_Spectrum.md
"""块描述：phased.BeamscanEstimator2D（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.BeamscanEstimator2D"
TITLE = "Beamscan Spectrum"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Direction of Arrival/Beamscan_Spectrum.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Beamscan spatial spectrum estimator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Beamscan Spectrum block estimates the 2-D spatial spectrum of incoming narrowband signals by scanning a range of azimuth and elevation angles using a narrowband conventional beamformer."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Received signal M -by- N complex-valued matrix"),
    ("Y", "output", "Beamscan 2-D spatial spectrum non-negative real-valued P -by- Q matrix"),
    ("Ang", "output", "Directions of arrival non-negative, real-valued 2-by- L matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("Operating frequency (Hz)", "Operating frequency (Hz)", "System operating frequency", "value", "3e8"),
    ("Number of bits in phase shifters", "Number of bits in phase shifters", "Number of phase shift quantization bits", "value", "0"),
    ("Forward-backward averaging", "Forward-backward averaging", "Enable forward-backward averaging", "toggle", "off"),
    ("Azimuth scan angles (deg)", "Azimuth scan angles (deg)", "Scan angles in azimuth direction", "value", "-180:180"),
    ("Elevation scan angles (deg)", "Elevation scan angles (deg)", "Scan angles in elevation direction", "value", "-90:90"),
    ("Enable DOA output", "Enable DOA output", "Output directions of arrival through output port", "toggle", "off"),
    ("Number of signals", "Number of signals", "Expected number of arriving signals", "value", "1"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
    ("Specify sensor array as", "Specify sensor array as", "Method to specify array Array", "value", "(no subarrays)"),
    ("Expression", "Expression", "MATLAB expression used to create an array Phased Array System Toolbox™ array System object", "value", None),
    ("Geometry", "Geometry", "Array geometry", "value", "ULA"),
    ("Number of elements", "Number of elements", "Number of array elements 2 for ULA arrays and 5 for", "value", "UCA arrays"),
    ("Element spacing (m)", "Element spacing (m)", "Spacing between array elements 0.5 for ULA arrays and", "value", "[0.5,0.5] for URA arrays"),
    ("Array axis", "Array axis", "Linear axis direction of", "choice", "ULA y"),
    ("Array size", "Array size", "Dimensions of URA array", "value", "[2,2]"),
    ("Element lattice", "Element lattice", "Lattice of URA element positions", "choice", "Rectangular"),
    ("Array normal", "Array normal", "Array normal direction x for URA arrays or z for", "choice", "UCA arrays"),
    ("Radius of UCA (m)", "Radius of UCA (m)", "UCA array radius", "value", "0.5"),
    ("Element positions (m)", "Element positions (m)", "Positions of conformal array elements", "value", "[0;0;0]"),
    ("Element normals (deg)", "Element normals (deg)", "Direction of conformal array element normal vectors", "value", "[0;0]"),
    ("Taper", "Taper", "Array element tapers", "value", "1"),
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
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # Operating frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency (Hz)")
    if _v in (None, ''):
        parts.append("System operating frequency = 3e8")
    else:
        parts.append("System operating frequency = " + _one(_v))
    # Number of bits in phase shifters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits in phase shifters")
    if _v in (None, ''):
        parts.append("Number of phase shift quantization bits = 0")
    else:
        parts.append("Number of phase shift quantization bits = " + _one(_v))
    # Forward-backward averaging：开关量，if/else 分支
    _v = _get(values, "Forward-backward averaging")
    if _v is None:
        parts.append("Enable forward-backward averaging = off")
    elif _on(_v):
        parts.append("Enable forward-backward averaging = on")
    else:
        parts.append("Enable forward-backward averaging = off")
    # Azimuth scan angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth scan angles (deg)")
    if _v in (None, ''):
        parts.append("Scan angles in azimuth direction = -180:180")
    else:
        parts.append("Scan angles in azimuth direction = " + _one(_v))
    # Elevation scan angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation scan angles (deg)")
    if _v in (None, ''):
        parts.append("Scan angles in elevation direction = -90:90")
    else:
        parts.append("Scan angles in elevation direction = " + _one(_v))
    # Enable DOA output：开关量，if/else 分支
    _v = _get(values, "Enable DOA output")
    if _v is None:
        parts.append("Output directions of arrival through output port = off")
    elif _on(_v):
        parts.append("Output directions of arrival through output port = on")
    else:
        parts.append("Output directions of arrival through output port = off")
    # Number of signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of signals")
    if _v in (None, ''):
        parts.append("Expected number of arriving signals = 1")
    else:
        parts.append("Expected number of arriving signals = " + _one(_v))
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
    # Specify sensor array as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify sensor array as")
    if _v in (None, ''):
        parts.append("Method to specify array Array = (no subarrays)")
    else:
        parts.append("Method to specify array Array = " + _one(_v))
    # Expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Expression")
    if _v not in (None, ''):
        parts.append("MATLAB expression used to create an array Phased Array System Toolbox™ array System object = " + _one(_v))
    # Geometry：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometry")
    if _v in (None, ''):
        parts.append("Array geometry = ULA")
    else:
        parts.append("Array geometry = " + _one(_v))
    # Number of elements：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of elements")
    if _v in (None, ''):
        parts.append("Number of array elements 2 for ULA arrays and 5 for = UCA arrays")
    else:
        parts.append("Number of array elements 2 for ULA arrays and 5 for = " + _one(_v))
    # Element spacing (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element spacing (m)")
    if _v in (None, ''):
        parts.append("Spacing between array elements 0.5 for ULA arrays and = [0.5,0.5] for URA arrays")
    else:
        parts.append("Spacing between array elements 0.5 for ULA arrays and = " + _one(_v))
    # Array axis：选择量，按文档取值分支
    _v = _get(values, "Array axis")
    if _v is None:
        parts.append("Linear axis direction of = ULA y")
    elif _same(_v, "ULA y"):
        parts.append("Linear axis direction of = ULA y")
    elif _same(_v, "x"):
        parts.append("Linear axis direction of = x")
    elif _same(_v, "z"):
        parts.append("Linear axis direction of = z")
    else:
        parts.append("Linear axis direction of = " + _one(_v))
    # Array size：要填值或数据，取实例值或占位符
    _v = _get(values, "Array size")
    if _v in (None, ''):
        parts.append("Dimensions of URA array = [2,2]")
    else:
        parts.append("Dimensions of URA array = " + _one(_v))
    # Element lattice：选择量，按文档取值分支
    _v = _get(values, "Element lattice")
    if _v is None:
        parts.append("Lattice of URA element positions = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("Lattice of URA element positions = Rectangular")
    elif _same(_v, "Triangular"):
        parts.append("Lattice of URA element positions = Triangular")
    else:
        parts.append("Lattice of URA element positions = " + _one(_v))
    # Array normal：选择量，按文档取值分支
    _v = _get(values, "Array normal")
    if _v is None:
        parts.append("Array normal direction x for URA arrays or z for = UCA arrays")
    elif _same(_v, "UCA arrays"):
        parts.append("Array normal direction x for URA arrays or z for = UCA arrays")
    elif _same(_v, "y"):
        parts.append("Array normal direction x for URA arrays or z for = y")
    else:
        parts.append("Array normal direction x for URA arrays or z for = " + _one(_v))
    # Radius of UCA (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius of UCA (m)")
    if _v in (None, ''):
        parts.append("UCA array radius = 0.5")
    else:
        parts.append("UCA array radius = " + _one(_v))
    # Element positions (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element positions (m)")
    if _v in (None, ''):
        parts.append("Positions of conformal array elements = [0;0;0]")
    else:
        parts.append("Positions of conformal array elements = " + _one(_v))
    # Element normals (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element normals (deg)")
    if _v in (None, ''):
        parts.append("Direction of conformal array element normal vectors = [0;0]")
    else:
        parts.append("Direction of conformal array element normal vectors = " + _one(_v))
    # Taper：要填值或数据，取实例值或占位符
    _v = _get(values, "Taper")
    if _v in (None, ''):
        parts.append("Array element tapers = 1")
    else:
        parts.append("Array element tapers = " + _one(_v))

