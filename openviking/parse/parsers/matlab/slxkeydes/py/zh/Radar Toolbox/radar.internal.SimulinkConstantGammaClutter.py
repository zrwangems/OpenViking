# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Radar Toolbox/Constant_Gamma_Clutter.md
"""块描述：radar.internal.SimulinkConstantGammaClutter（Radar Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "radar.internal.SimulinkConstantGammaClutter"
TITLE = "Constant Gamma Clutter"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Radar Toolbox/Constant_Gamma_Clutter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "恒定伽马杂波仿真"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Constant Gamma Clutter 模块生成由均匀地形反射的恒定伽马杂波，适用于向自由空间发射窄带信号的单基地雷达。假设雷达处于恒定高度并以恒定速度运动。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PRFIdx", "input", "PRF 索引 positive integer"),
    ("W", "input", "阵元权重 length- N complex-valued vector"),
    ("WS", "input", "子阵阵元权重 N E -by- N S complex-valued matrix"),
    ("Steer", "input", "导向角输入 scalar | 2-by-1 real-valued vector"),
    ("Out", "output", "仿真杂波 N -by- M complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Terrain gamma value (dB)", "Terrain gamma value (dB)", "杂波模型参数", "value", "0"),
    ("Earth model", "Earth model", "地球形状", "choice", "Flat"),
    ("Minimum range of clutter region (m)", "Minimum range of clutter region (m)", "杂波区域最小距离", "value", "0"),
    ("Maximum range of clutter region (m)", "Maximum range of clutter region (m)", "杂波区域最大距离", "value", "5000"),
    ("Azimuth center of clutter region (deg)", "Azimuth center of clutter region (deg)", "杂波区域方位角中心", "value", "0"),
    ("Azimuth span of clutter region (deg)", "Azimuth span of clutter region (deg)", "杂波区域方位角跨度", "value", "60"),
    ("Azimuth span of clutter patches (deg)", "Azimuth span of clutter patches (deg)", "杂波块方位角跨度", "value", "1"),
    ("Clutter coherence time (s)", "Clutter coherence time (s)", "杂波仿真相干时间", "value", "Inf"),
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "杂波采样率", "value", "1e6"),
    ("Pulse repetition frequency (Hz)", "Pulse repetition frequency (Hz)", "脉冲重复频率", "value", "1e4"),
    ("Enable PRF selection input", "Enable PRF selection input", "选择预定义 PRF", "toggle", "off"),
    ("Source of simulation sample time", "Source of simulation sample time", "仿真采样时间的来源", "choice", "Derive from waveform parameters"),
    ("Output signal format", "Output signal format", "输出信号的格式", "choice", "Pulses"),
    ("Number of samples in output", "Number of samples in output", "输出中的样本数", "value", "100"),
    ("Number of pulses in output", "Number of pulses in output", "输出中的脉冲数", "value", "1"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
    ("Operating frequency (Hz)", "Operating frequency (Hz)", "系统工作频率", "value", "3.0e8"),
    ("Effective transmitted power (W)", "Effective transmitted power (W)", "雷达系统有效发射功率", "value", "5000"),
    ("Radar height (m)", "Radar height (m)", "雷达高于表面的高度", "value", "0"),
    ("Radar speed (m/s)", "Radar speed (m/s)", "雷达平台速度", "value", "0"),
    ("Radar motion direction (deg)", "Radar motion direction (deg)", "雷达平台运动方向", "value", "[90;0]"),
    ("Sensor mounting angles sensor (deg)", "Sensor mounting angles sensor (deg)", "传感器安装角", "value", "[0 0 0]"),
    ("Enable weights input", "Enable weights input", "启用天线阵元权重输入端口", "choice", "unchecked"),
    ("Specify sensor array as", "Specify sensor array as", "指定阵列的方法 Array", "value", "(no subarrays)"),
    ("Expression", "Expression", "用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object", "value", None),
    ("Element type", "Element type", "阵列阵元类型 Isotropic", "choice", "Antenna"),
    ("Operating frequency range (Hz)", "Operating frequency range (Hz)", "天线或麦克风阵元的工作频率范围", "value", "[0,1.0e20]"),
    ("Operating frequency vector (Hz)", "Operating frequency vector (Hz)", "自定义天线或麦克风阵元的工作频率范围", "value", "[0,1.0e20]"),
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
    ("Subarray definition matrix", "Subarray definition matrix", "定义属于子阵的元素 logical matrix", "value", None),
    ("Subarray steering method", "Subarray steering method", "指定子阵导向方法", "choice", "None"),
    ("Phase shifter frequency (Hz)", "Phase shifter frequency (Hz)", "子阵相移频率", "value", "3.0e8"),
    ("Number of bits in phase shifters", "Number of bits in phase shifters", "子阵导向相移量化位数", "value", "0"),
    ("Subarrays layout", "Subarrays layout", "子阵位置指定", "choice", "Rectangular"),
    ("Grid size", "Grid size", "矩形子阵网格的维度 [1,2]", "value", None),
    ("Grid spacing (m)", "Grid spacing (m)", "矩形网格上子阵之间的间距", "value", "Auto"),
    ("Subarray positions (m)", "Subarray positions (m)", "子阵的位置", "value", "[0,0;0.5,0.5;0,0]"),
    ("Subarray normals", "Subarray normals", "子阵法向量的方向", "value", "[0,0;0,0]"),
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
    # Terrain gamma value (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Terrain gamma value (dB)")
    if _v in (None, ''):
        parts.append("杂波模型参数 = 0")
    else:
        parts.append("杂波模型参数 = " + _one(_v))
    # Earth model：选择量，按文档取值分支
    _v = _get(values, "Earth model")
    if _v is None:
        parts.append("地球形状 = Flat")
    elif _same(_v, "Flat"):
        parts.append("地球形状 = Flat")
    elif _same(_v, "Curved"):
        parts.append("地球形状 = Curved")
    else:
        parts.append("地球形状 = " + _one(_v))
    # Minimum range of clutter region (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum range of clutter region (m)")
    if _v in (None, ''):
        parts.append("杂波区域最小距离 = 0")
    else:
        parts.append("杂波区域最小距离 = " + _one(_v))
    # Maximum range of clutter region (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum range of clutter region (m)")
    if _v in (None, ''):
        parts.append("杂波区域最大距离 = 5000")
    else:
        parts.append("杂波区域最大距离 = " + _one(_v))
    # Azimuth center of clutter region (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth center of clutter region (deg)")
    if _v in (None, ''):
        parts.append("杂波区域方位角中心 = 0")
    else:
        parts.append("杂波区域方位角中心 = " + _one(_v))
    # Azimuth span of clutter region (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth span of clutter region (deg)")
    if _v in (None, ''):
        parts.append("杂波区域方位角跨度 = 60")
    else:
        parts.append("杂波区域方位角跨度 = " + _one(_v))
    # Azimuth span of clutter patches (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth span of clutter patches (deg)")
    if _v in (None, ''):
        parts.append("杂波块方位角跨度 = 1")
    else:
        parts.append("杂波块方位角跨度 = " + _one(_v))
    # Clutter coherence time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutter coherence time (s)")
    if _v in (None, ''):
        parts.append("杂波仿真相干时间 = Inf")
    else:
        parts.append("杂波仿真相干时间 = " + _one(_v))
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("杂波采样率 = 1e6")
    else:
        parts.append("杂波采样率 = " + _one(_v))
    # Pulse repetition frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse repetition frequency (Hz)")
    if _v in (None, ''):
        parts.append("脉冲重复频率 = 1e4")
    else:
        parts.append("脉冲重复频率 = " + _one(_v))
    # Enable PRF selection input：开关量，if/else 分支
    _v = _get(values, "Enable PRF selection input")
    if _v is None:
        parts.append("选择预定义 PRF = 关")
    elif _on(_v):
        parts.append("选择预定义 PRF = 开")
    else:
        parts.append("选择预定义 PRF = 关")
    # Source of simulation sample time：选择量，按文档取值分支
    _v = _get(values, "Source of simulation sample time")
    if _v is None:
        parts.append("仿真采样时间的来源 = Derive from waveform parameters")
    elif _same(_v, "Derive from waveform parameters"):
        parts.append("仿真采样时间的来源 = Derive from waveform parameters")
    elif _same(_v, "Inherit from Simulink engine"):
        parts.append("仿真采样时间的来源 = Inherit from Simulink engine")
    else:
        parts.append("仿真采样时间的来源 = " + _one(_v))
    # Output signal format：选择量，按文档取值分支
    _v = _get(values, "Output signal format")
    if _v is None:
        parts.append("输出信号的格式 = Pulses")
    elif _same(_v, "Pulses"):
        parts.append("输出信号的格式 = Pulses")
    elif _same(_v, "Samples"):
        parts.append("输出信号的格式 = Samples")
    else:
        parts.append("输出信号的格式 = " + _one(_v))
    # Number of samples in output：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples in output")
    if _v in (None, ''):
        parts.append("输出中的样本数 = 100")
    else:
        parts.append("输出中的样本数 = " + _one(_v))
    # Number of pulses in output：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pulses in output")
    if _v in (None, ''):
        parts.append("输出中的脉冲数 = 1")
    else:
        parts.append("输出中的脉冲数 = " + _one(_v))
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
    # Operating frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency (Hz)")
    if _v in (None, ''):
        parts.append("系统工作频率 = 3.0e8")
    else:
        parts.append("系统工作频率 = " + _one(_v))
    # Effective transmitted power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective transmitted power (W)")
    if _v in (None, ''):
        parts.append("雷达系统有效发射功率 = 5000")
    else:
        parts.append("雷达系统有效发射功率 = " + _one(_v))
    # Radar height (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar height (m)")
    if _v in (None, ''):
        parts.append("雷达高于表面的高度 = 0")
    else:
        parts.append("雷达高于表面的高度 = " + _one(_v))
    # Radar speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar speed (m/s)")
    if _v in (None, ''):
        parts.append("雷达平台速度 = 0")
    else:
        parts.append("雷达平台速度 = " + _one(_v))
    # Radar motion direction (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar motion direction (deg)")
    if _v in (None, ''):
        parts.append("雷达平台运动方向 = [90;0]")
    else:
        parts.append("雷达平台运动方向 = " + _one(_v))
    # Sensor mounting angles sensor (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor mounting angles sensor (deg)")
    if _v in (None, ''):
        parts.append("传感器安装角 = [0 0 0]")
    else:
        parts.append("传感器安装角 = " + _one(_v))
    # Enable weights input：选择量，按文档取值分支
    _v = _get(values, "Enable weights input")
    if _v is None:
        parts.append("启用天线阵元权重输入端口 = unchecked")
    elif _same(_v, "unchecked"):
        parts.append("启用天线阵元权重输入端口 = unchecked")
    elif _same(_v, "checked"):
        parts.append("启用天线阵元权重输入端口 = checked")
    else:
        parts.append("启用天线阵元权重输入端口 = " + _one(_v))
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
        parts.append("天线或麦克风阵元的工作频率范围 = [0,1.0e20]")
    else:
        parts.append("天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Operating frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("自定义天线或麦克风阵元的工作频率范围 = [0,1.0e20]")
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
    # Subarray definition matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Subarray definition matrix")
    if _v not in (None, ''):
        parts.append("定义属于子阵的元素 logical matrix = " + _one(_v))
    # Subarray steering method：选择量，按文档取值分支
    _v = _get(values, "Subarray steering method")
    if _v is None:
        parts.append("指定子阵导向方法 = None")
    elif _same(_v, "None"):
        parts.append("指定子阵导向方法 = None")
    elif _same(_v, "Phase"):
        parts.append("指定子阵导向方法 = Phase")
    elif _same(_v, "Time"):
        parts.append("指定子阵导向方法 = Time")
    else:
        parts.append("指定子阵导向方法 = " + _one(_v))
    # Phase shifter frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase shifter frequency (Hz)")
    if _v in (None, ''):
        parts.append("子阵相移频率 = 3.0e8")
    else:
        parts.append("子阵相移频率 = " + _one(_v))
    # Number of bits in phase shifters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits in phase shifters")
    if _v in (None, ''):
        parts.append("子阵导向相移量化位数 = 0")
    else:
        parts.append("子阵导向相移量化位数 = " + _one(_v))
    # Subarrays layout：选择量，按文档取值分支
    _v = _get(values, "Subarrays layout")
    if _v is None:
        parts.append("子阵位置指定 = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("子阵位置指定 = Rectangular")
    elif _same(_v, "Custom"):
        parts.append("子阵位置指定 = Custom")
    else:
        parts.append("子阵位置指定 = " + _one(_v))
    # Grid size：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid size")
    if _v not in (None, ''):
        parts.append("矩形子阵网格的维度 [1,2] = " + _one(_v))
    # Grid spacing (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid spacing (m)")
    if _v in (None, ''):
        parts.append("矩形网格上子阵之间的间距 = Auto")
    else:
        parts.append("矩形网格上子阵之间的间距 = " + _one(_v))
    # Subarray positions (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Subarray positions (m)")
    if _v in (None, ''):
        parts.append("子阵的位置 = [0,0;0.5,0.5;0,0]")
    else:
        parts.append("子阵的位置 = " + _one(_v))
    # Subarray normals：要填值或数据，取实例值或占位符
    _v = _get(values, "Subarray normals")
    if _v in (None, ''):
        parts.append("子阵法向量的方向 = [0,0;0,0]")
    else:
        parts.append("子阵法向量的方向 = " + _one(_v))

