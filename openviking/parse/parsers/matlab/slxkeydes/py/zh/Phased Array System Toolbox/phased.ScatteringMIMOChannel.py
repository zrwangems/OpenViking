# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Environment and Target/Scattering_MIMO_Channel.md
"""块描述：phased.ScatteringMIMOChannel（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.ScatteringMIMOChannel"
TITLE = "Scattering MIMO Channel"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Environment and Target/Scattering_MIMO_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "散射 MIMO 传播信道"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Scattering MIMO Channel 模块对三维多径传播信道进行建模，其中从发射阵列辐射的信号经多个散射体反射后返回接收阵列。在此信道中，传播路径是点对点的直接路径（视线）。该模块对与距离相关的时延、增益、多普勒频移、相位变化，以及由气体、雨、雾和云引起的大气损耗进行建模。您可以选择通过从发射机到接收机的直接路径传播信号。 大气气体和雨的衰减模型适用于频率范围为 1–1000 GHz 的电磁信号，但雾和云的衰减模型仅适用于 10–1000 GHz。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "发射的窄带信号 M -by- N t complex-valued matrix"),
    ("XH", "input", "发射的窄带 H 极化信号 M -by- N t complex-valued matrix"),
    ("XV", "input", "发射的窄带 V 极化信号 M -by- N t complex-valued matrix"),
    ("TxPos", "input", "发射天线阵列的位置 3-by-1 real-valued column vector"),
    ("TxVel", "input", "发射天线阵列的速度 3-by-1 real-valued column vector"),
    ("TxAxes", "input", "发射天线阵列的坐标轴方向 3-by-3 real orthonormal matrix"),
    ("RxPos", "input", "接收天线阵列的位置 3-by-1 real-valued column vector"),
    ("RxVel", "input", "接收天线阵列的速度 3-by-1 real-valued column vector"),
    ("RxAxes", "input", "接收天线阵列的坐标轴方向 3-by-3 real orthonormal matrix"),
    ("ScatPos", "input", "散射体的位置 3-by- N s real-valued matrix"),
    ("ScatVel", "input", "散射体的速度 3-by- N s real-valued matrix"),
    ("ScatCoef", "input", "散射系数 1-by- N s complex-valued row vector"),
    ("Y", "output", "接收的窄带信号 M -by- N r complex-valued matrix"),
    ("YH", "output", "接收的窄带 H 极化信号 complex-valued M -by- N r matrix"),
    ("YV", "output", "接收的窄带 V 极化信号 complex-valued M -by- N r matrix"),
    ("CS", "output", "信道响应 N t -by- N r -by- N s complex-valued MATLAB ® array"),
    ("Tau", "output", "路径延迟 1-by- N s real-valued vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Propagation speed (m/s)", "Propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Signal carrier frequency (Hz)", "Signal carrier frequency (Hz)", "信号载频", "value", "3e8"),
    ("Polarization configuration", "Polarization configuration", "极化配置", "choice", "None"),
    ("Specify atmospheric parameters", "Specify atmospheric parameters", "启用大气衰减模型", "toggle", "off"),
    ("Temperature (degrees Celsius)", "Temperature (degrees Celsius)", "环境温度", "value", "15"),
    ("Dry air pressure (Pa)", "Dry air pressure (Pa)", "大气干空气压力", "value", "101.325e3"),
    ("Water vapour density (g/m^3)", "Water vapour density (g/m^3)", "大气水蒸气密度", "value", "7.5"),
    ("Liquid water density (g/m^3)", "Liquid water density (g/m^3)", "液态水密度", "value", "0.0"),
    ("Rain rate (mm/hr)", "Rain rate (mm/hr)", "降雨率", "value", "0.0"),
    ("Inherit sample rate", "Inherit sample rate", "从上游模块继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "信号采样率", "value", "1e6"),
    ("Simulate direct path propagation", "Simulate direct path propagation", "启用沿直接路径的传播", "toggle", "off"),
    ("Maximum delay (s)", "Maximum delay (s)", "最大信号延迟", "value", "10e-6"),
    ("Output channel response", "Output channel response", "启用信道响应输出", "toggle", "off"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
    ("Specify sensor array as", "Specify sensor array as", "指定阵列的方法 Array", "value", "(no subarrays)"),
    ("Expression", "Expression", "用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object", "value", None),
    ("Element type", "Element type", "阵列阵元类型 Isotropic", "choice", "Antenna"),
    ("Operating frequency range (Hz)", "Operating frequency range (Hz)", "天线或麦克风阵元的工作频率范围", "value", "[0,1e20]"),
    ("Operating frequency vector (Hz)", "Operating frequency vector (Hz)", "自定义天线或麦克风阵元的工作频率范围", "value", "[0,1e20]"),
    ("Baffle the back of the element", "Baffle the back of the element", "将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零", "toggle", "off"),
    ("Exponent of cosine pattern", "Exponent of cosine pattern", "方位角和俯仰角余弦方向图的指数", "value", "[1.5 1.5]"),
    ("Frequency responses (dB)", "Frequency responses (dB)", "天线和麦克风频率响应", "value", "[0,0]"),
    ("Input Pattern Coordinate System", "Input Pattern Coordinate System", "自定义天线方向图的坐标系", "choice", "az-el"),
    ("Azimuth angles (deg)", "Azimuth angles (deg)", "天线辐射方向图的方位角", "value", "[-180:180]"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "天线辐射方向图的俯仰角", "value", "[-90:90]"),
    ("Phi Angles (deg)", "Phi Angles (deg)", "自定义天线辐射方向图的", "value", "0:360"),
    ("Theta Angles (deg)", "Theta Angles (deg)", "自定义天线辐射方向图的", "value", "0:180"),
    ("Magnitude pattern (dB)", "Magnitude pattern (dB)", "组合天线辐射方向图的幅值", "value", "zeros(181,361)"),
    ("Phase pattern (deg)", "Phase pattern (deg)", "自定义天线辐射相位方向图", "value", "zeros(181,361)"),
    ("MatchArrayNormal", "MatchArrayNormal", "将天线阵元旋转到阵列法向", "toggle", "on"),
    ("Polar pattern frequencies (Hz)", "Polar pattern frequencies (Hz)", "极性图麦克风响应频率", "value", "1e3"),
    ("Polar pattern angles (deg)", "Polar pattern angles (deg)", "极性图响应角度", "value", "[-180:180]"),
    ("Polar pattern (dB)", "Polar pattern (dB)", "自定义麦克风极性响应", "value", "zeros(1,361)"),
    ("Geometry", "Geometry", "阵列几何结构", "value", "ULA"),
    ("Number of elements", "Number of elements", "阵列阵元数 2 for ULA arrays and 5 for", "value", "UCA arrays"),
    ("Element spacing (m)", "Element spacing (m)", "阵列阵元间距 0.5 for ULA arrays and", "value", "[0.5,0.5] for URA arrays"),
    ("Array axis", "Array axis", "ULA 的线性轴方向", "choice", "ULA y"),
    ("Array size", "Array size", "URA 阵列的维度", "value", "[2,2]"),
    ("Element lattice", "Element lattice", "URA 阵元位置的格点", "choice", "Rectangular"),
    ("Array normal", "Array normal", "阵列法线方向 x for URA arrays or z for", "choice", "UCA arrays"),
    ("Radius of UCA (m)", "Radius of UCA (m)", "UCA 阵列半径", "value", "0.5"),
    ("Element positions (m)", "Element positions (m)", "共形阵列阵元的位置", "value", "[0;0;0]"),
    ("Element normals (deg)", "Element normals (deg)", "共形阵列阵元法向量方向", "value", "[0;0]"),
    ("Taper", "Taper", "阵列阵元渐削", "value", "1"),
    ("Source of transmit array motion", "Source of transmit array motion", "指定发射阵列运动参数的来源", "choice", "Property"),
    ("Position of the transmit array (m)", "Position of the transmit array (m)", "发射阵列的位置", "value", "[0;0;0]"),
    ("Orientation of the transmit array", "Orientation of the transmit array", "设置发射阵列轴的方向", "value", "eye(3,3)"),
    ("Source of receive array motion", "Source of receive array motion", "指定接收阵列运动参数的来源", "choice", "Property"),
    ("Position of the receive array (m)", "Position of the receive array (m)", "接收阵列的位置", "value", "[physconst('LightSpeed' )/1e5; 0;0]"),
    ("Orientation of the receive array", "Orientation of the receive array", "设置接收阵列轴的方向", "value", "eye(3,3)"),
    ("Scatterer specification", "Scatterer specification", "指定散射体参数的来源", "choice", "Auto"),
    ("Number of scatterers", "Number of scatterers", "散射体数量", "value", "1"),
    ("Boundary of scatterer positions", "Boundary of scatterer positions", "将散射体位置约束在边界内", "value", "[0,1000]"),
    ("Positions of scatterers (m)", "Positions of scatterers (m)", "散射体的位置", "value", "[physconst('LightSpeed' )*5e-6;0;0]"),
    ("ScattererCoefficient", "ScattererCoefficient", "散射系数", "value", "1"),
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
    # Propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # Signal carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("信号载频 = 3e8")
    else:
        parts.append("信号载频 = " + _one(_v))
    # Polarization configuration：选择量，按文档取值分支
    _v = _get(values, "Polarization configuration")
    if _v is None:
        parts.append("极化配置 = None")
    elif _same(_v, "None"):
        parts.append("极化配置 = None")
    elif _same(_v, "Combined"):
        parts.append("极化配置 = Combined")
    elif _same(_v, "Dual"):
        parts.append("极化配置 = Dual")
    else:
        parts.append("极化配置 = " + _one(_v))
    # Specify atmospheric parameters：开关量，if/else 分支
    _v = _get(values, "Specify atmospheric parameters")
    if _v is None:
        parts.append("启用大气衰减模型 = 关")
    elif _on(_v):
        parts.append("启用大气衰减模型 = 开")
    else:
        parts.append("启用大气衰减模型 = 关")
    # Temperature (degrees Celsius)：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature (degrees Celsius)")
    if _v in (None, ''):
        parts.append("环境温度 = 15")
    else:
        parts.append("环境温度 = " + _one(_v))
    # Dry air pressure (Pa)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dry air pressure (Pa)")
    if _v in (None, ''):
        parts.append("大气干空气压力 = 101.325e3")
    else:
        parts.append("大气干空气压力 = " + _one(_v))
    # Water vapour density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Water vapour density (g/m^3)")
    if _v in (None, ''):
        parts.append("大气水蒸气密度 = 7.5")
    else:
        parts.append("大气水蒸气密度 = " + _one(_v))
    # Liquid water density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Liquid water density (g/m^3)")
    if _v in (None, ''):
        parts.append("液态水密度 = 0.0")
    else:
        parts.append("液态水密度 = " + _one(_v))
    # Rain rate (mm/hr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rain rate (mm/hr)")
    if _v in (None, ''):
        parts.append("降雨率 = 0.0")
    else:
        parts.append("降雨率 = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("从上游模块继承采样率 = 开")
    elif _on(_v):
        parts.append("从上游模块继承采样率 = 开")
    else:
        parts.append("从上游模块继承采样率 = 关")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("信号采样率 = 1e6")
    else:
        parts.append("信号采样率 = " + _one(_v))
    # Simulate direct path propagation：开关量，if/else 分支
    _v = _get(values, "Simulate direct path propagation")
    if _v is None:
        parts.append("启用沿直接路径的传播 = 关")
    elif _on(_v):
        parts.append("启用沿直接路径的传播 = 开")
    else:
        parts.append("启用沿直接路径的传播 = 关")
    # Maximum delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum delay (s)")
    if _v in (None, ''):
        parts.append("最大信号延迟 = 10e-6")
    else:
        parts.append("最大信号延迟 = " + _one(_v))
    # Output channel response：开关量，if/else 分支
    _v = _get(values, "Output channel response")
    if _v is None:
        parts.append("启用信道响应输出 = 关")
    elif _on(_v):
        parts.append("启用信道响应输出 = 开")
    else:
        parts.append("启用信道响应输出 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))
    # Specify sensor array as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify sensor array as")
    if _v in (None, ''):
        parts.append("指定阵列的方法 Array = (no subarrays)")
    else:
        parts.append("指定阵列的方法 Array = " + _one(_v))
    # Expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Expression")
    if _v not in (None, ''):
        parts.append("用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object = " + _one(_v))
    # Element type：选择量，按文档取值分支
    _v = _get(values, "Element type")
    if _v is None:
        parts.append("阵列阵元类型 Isotropic = Antenna")
    elif _same(_v, "Antenna"):
        parts.append("阵列阵元类型 Isotropic = Antenna")
    elif _same(_v, "Cosine Antenna"):
        parts.append("阵列阵元类型 Isotropic = Cosine Antenna")
    elif _same(_v, "Custom Antenna"):
        parts.append("阵列阵元类型 Isotropic = Custom Antenna")
    elif _same(_v, "Omni Microphone"):
        parts.append("阵列阵元类型 Isotropic = Omni Microphone")
    elif _same(_v, "Custom Microphone"):
        parts.append("阵列阵元类型 Isotropic = Custom Microphone")
    else:
        parts.append("阵列阵元类型 Isotropic = " + _one(_v))
    # Operating frequency range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency range (Hz)")
    if _v in (None, ''):
        parts.append("天线或麦克风阵元的工作频率范围 = [0,1e20]")
    else:
        parts.append("天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Operating frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("自定义天线或麦克风阵元的工作频率范围 = [0,1e20]")
    else:
        parts.append("自定义天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Baffle the back of the element：开关量，if/else 分支
    _v = _get(values, "Baffle the back of the element")
    if _v is None:
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 关")
    elif _on(_v):
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 开")
    else:
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 关")
    # Exponent of cosine pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Exponent of cosine pattern")
    if _v in (None, ''):
        parts.append("方位角和俯仰角余弦方向图的指数 = [1.5 1.5]")
    else:
        parts.append("方位角和俯仰角余弦方向图的指数 = " + _one(_v))
    # Frequency responses (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency responses (dB)")
    if _v in (None, ''):
        parts.append("天线和麦克风频率响应 = [0,0]")
    else:
        parts.append("天线和麦克风频率响应 = " + _one(_v))
    # Input Pattern Coordinate System：选择量，按文档取值分支
    _v = _get(values, "Input Pattern Coordinate System")
    if _v is None:
        parts.append("自定义天线方向图的坐标系 = az-el")
    elif _same(_v, "az-el"):
        parts.append("自定义天线方向图的坐标系 = az-el")
    elif _same(_v, "phi-theta"):
        parts.append("自定义天线方向图的坐标系 = phi-theta")
    else:
        parts.append("自定义天线方向图的坐标系 = " + _one(_v))
    # Azimuth angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles (deg)")
    if _v in (None, ''):
        parts.append("天线辐射方向图的方位角 = [-180:180]")
    else:
        parts.append("天线辐射方向图的方位角 = " + _one(_v))
    # Elevation angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles (deg)")
    if _v in (None, ''):
        parts.append("天线辐射方向图的俯仰角 = [-90:90]")
    else:
        parts.append("天线辐射方向图的俯仰角 = " + _one(_v))
    # Phi Angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phi Angles (deg)")
    if _v in (None, ''):
        parts.append("自定义天线辐射方向图的 = Phi 角坐标 0:360")
    else:
        parts.append("自定义天线辐射方向图的 = " + _one(_v))
    # Theta Angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Theta Angles (deg)")
    if _v in (None, ''):
        parts.append("自定义天线辐射方向图的 = Theta 角坐标 0:180")
    else:
        parts.append("自定义天线辐射方向图的 = " + _one(_v))
    # Magnitude pattern (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude pattern (dB)")
    if _v in (None, ''):
        parts.append("组合天线辐射方向图的幅值 = zeros(181,361)")
    else:
        parts.append("组合天线辐射方向图的幅值 = " + _one(_v))
    # Phase pattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase pattern (deg)")
    if _v in (None, ''):
        parts.append("自定义天线辐射相位方向图 = zeros(181,361)")
    else:
        parts.append("自定义天线辐射相位方向图 = " + _one(_v))
    # MatchArrayNormal：开关量，if/else 分支
    _v = _get(values, "MatchArrayNormal")
    if _v is None:
        parts.append("将天线阵元旋转到阵列法向 = 开")
    elif _on(_v):
        parts.append("将天线阵元旋转到阵列法向 = 开")
    else:
        parts.append("将天线阵元旋转到阵列法向 = 关")
    # Polar pattern frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern frequencies (Hz)")
    if _v in (None, ''):
        parts.append("极性图麦克风响应频率 = 1e3")
    else:
        parts.append("极性图麦克风响应频率 = " + _one(_v))
    # Polar pattern angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern angles (deg)")
    if _v in (None, ''):
        parts.append("极性图响应角度 = [-180:180]")
    else:
        parts.append("极性图响应角度 = " + _one(_v))
    # Polar pattern (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern (dB)")
    if _v in (None, ''):
        parts.append("自定义麦克风极性响应 = zeros(1,361)")
    else:
        parts.append("自定义麦克风极性响应 = " + _one(_v))
    # Geometry：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometry")
    if _v in (None, ''):
        parts.append("阵列几何结构 = ULA")
    else:
        parts.append("阵列几何结构 = " + _one(_v))
    # Number of elements：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of elements")
    if _v in (None, ''):
        parts.append("阵列阵元数 2 for ULA arrays and 5 for = UCA arrays")
    else:
        parts.append("阵列阵元数 2 for ULA arrays and 5 for = " + _one(_v))
    # Element spacing (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element spacing (m)")
    if _v in (None, ''):
        parts.append("阵列阵元间距 0.5 for ULA arrays and = [0.5,0.5] for URA arrays")
    else:
        parts.append("阵列阵元间距 0.5 for ULA arrays and = " + _one(_v))
    # Array axis：选择量，按文档取值分支
    _v = _get(values, "Array axis")
    if _v is None:
        parts.append("ULA 的线性轴方向 = y")
    elif _same(_v, "ULA y"):
        parts.append("ULA 的线性轴方向 = y")
    elif _same(_v, "x"):
        parts.append("ULA 的线性轴方向 = x")
    elif _same(_v, "z"):
        parts.append("ULA 的线性轴方向 = z")
    else:
        parts.append("ULA 的线性轴方向 = " + _one(_v))
    # Array size：要填值或数据，取实例值或占位符
    _v = _get(values, "Array size")
    if _v in (None, ''):
        parts.append("URA 阵列的维度 = [2,2]")
    else:
        parts.append("URA 阵列的维度 = " + _one(_v))
    # Element lattice：选择量，按文档取值分支
    _v = _get(values, "Element lattice")
    if _v is None:
        parts.append("URA 阵元位置的格点 = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("URA 阵元位置的格点 = Rectangular")
    elif _same(_v, "Triangular"):
        parts.append("URA 阵元位置的格点 = Triangular")
    else:
        parts.append("URA 阵元位置的格点 = " + _one(_v))
    # Array normal：选择量，按文档取值分支
    _v = _get(values, "Array normal")
    if _v is None:
        parts.append("阵列法线方向 x for URA arrays or z for = UCA arrays")
    elif _same(_v, "UCA arrays"):
        parts.append("阵列法线方向 x for URA arrays or z for = UCA arrays")
    elif _same(_v, "y"):
        parts.append("阵列法线方向 x for URA arrays or z for = y")
    else:
        parts.append("阵列法线方向 x for URA arrays or z for = " + _one(_v))
    # Radius of UCA (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius of UCA (m)")
    if _v in (None, ''):
        parts.append("UCA 阵列半径 = 0.5")
    else:
        parts.append("UCA 阵列半径 = " + _one(_v))
    # Element positions (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element positions (m)")
    if _v in (None, ''):
        parts.append("共形阵列阵元的位置 = [0;0;0]")
    else:
        parts.append("共形阵列阵元的位置 = " + _one(_v))
    # Element normals (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element normals (deg)")
    if _v in (None, ''):
        parts.append("共形阵列阵元法向量方向 = [0;0]")
    else:
        parts.append("共形阵列阵元法向量方向 = " + _one(_v))
    # Taper：要填值或数据，取实例值或占位符
    _v = _get(values, "Taper")
    if _v in (None, ''):
        parts.append("阵列阵元渐削 = 1")
    else:
        parts.append("阵列阵元渐削 = " + _one(_v))
    # Source of transmit array motion：选择量，按文档取值分支
    _v = _get(values, "Source of transmit array motion")
    if _v is None:
        parts.append("指定发射阵列运动参数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("指定发射阵列运动参数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("指定发射阵列运动参数的来源 = Input port")
    else:
        parts.append("指定发射阵列运动参数的来源 = " + _one(_v))
    # Position of the transmit array (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position of the transmit array (m)")
    if _v in (None, ''):
        parts.append("发射阵列的位置 = [0;0;0]")
    else:
        parts.append("发射阵列的位置 = " + _one(_v))
    # Orientation of the transmit array：要填值或数据，取实例值或占位符
    _v = _get(values, "Orientation of the transmit array")
    if _v in (None, ''):
        parts.append("设置发射阵列轴的方向 = eye(3,3)")
    else:
        parts.append("设置发射阵列轴的方向 = " + _one(_v))
    # Source of receive array motion：选择量，按文档取值分支
    _v = _get(values, "Source of receive array motion")
    if _v is None:
        parts.append("指定接收阵列运动参数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("指定接收阵列运动参数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("指定接收阵列运动参数的来源 = Input port")
    else:
        parts.append("指定接收阵列运动参数的来源 = " + _one(_v))
    # Position of the receive array (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position of the receive array (m)")
    if _v in (None, ''):
        parts.append("接收阵列的位置 = [physconst('LightSpeed' )/1e5; 0;0]")
    else:
        parts.append("接收阵列的位置 = " + _one(_v))
    # Orientation of the receive array：要填值或数据，取实例值或占位符
    _v = _get(values, "Orientation of the receive array")
    if _v in (None, ''):
        parts.append("设置接收阵列轴的方向 = eye(3,3)")
    else:
        parts.append("设置接收阵列轴的方向 = " + _one(_v))
    # Scatterer specification：选择量，按文档取值分支
    _v = _get(values, "Scatterer specification")
    if _v is None:
        parts.append("指定散射体参数的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("指定散射体参数的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("指定散射体参数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("指定散射体参数的来源 = Input port")
    else:
        parts.append("指定散射体参数的来源 = " + _one(_v))
    # Number of scatterers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of scatterers")
    if _v in (None, ''):
        parts.append("散射体数量 = 1")
    else:
        parts.append("散射体数量 = " + _one(_v))
    # Boundary of scatterer positions：要填值或数据，取实例值或占位符
    _v = _get(values, "Boundary of scatterer positions")
    if _v in (None, ''):
        parts.append("将散射体位置约束在边界内 = [0,1000]")
    else:
        parts.append("将散射体位置约束在边界内 = " + _one(_v))
    # Positions of scatterers (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Positions of scatterers (m)")
    if _v in (None, ''):
        parts.append("散射体的位置 = [physconst('LightSpeed' )*5e-6;0;0]")
    else:
        parts.append("散射体的位置 = " + _one(_v))
    # ScattererCoefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "ScattererCoefficient")
    if _v in (None, ''):
        parts.append("散射系数 = 1")
    else:
        parts.append("散射系数 = " + _one(_v))

