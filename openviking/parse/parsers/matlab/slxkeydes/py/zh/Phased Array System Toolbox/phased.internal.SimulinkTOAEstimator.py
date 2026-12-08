# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Direction of Arrival/TOA_Estimator.md
"""块描述：phased.internal.SimulinkTOAEstimator（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkTOAEstimator"
TITLE = "TOA Estimator"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Direction of Arrival/TOA_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计到达时间、到达时间差和位置"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "TOA Estimator 模块 Simulink® 估计多个设备处的到达时间 (TOA) 或到达时间差 (TDOA)。该模块估计从有源设备到多个无源锚点或从多个有源锚点到无源设备的 TOA 或 TDOA。TOA 和 TDOA 基于频域信道估计进行估计。然后，该模块使用 TOA 估计目标位置。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "信道估计矩阵 N -by- M complex-valued matrix | N -by- M -by- L complex-valued array | 1-by- L cell array"),
    ("FreqSpacing", "input", "信道估计的频率间隔 900000"),
    ("DelayOffset", "input", "已知延迟偏移 scalar | real-valued 1-by- L vector"),
    ("NPow", "input", "高斯白噪声功率 scalar | positive real-valued 1-by- L vector"),
    ("AnchorPos", "input", "锚点位置 Q -by- L real-valued matrix"),
    ("Y", "output", "TOA 和 TDOA 估计结果 1-by- L real-valued vector | 1-by-( L -1) real-valued vector"),
    ("Var", "output", "测量方差 1-by- L vector | 1-by-( L -1) vector"),
    ("TgtPosEst", "output", "目标位置估计 real-valued Q -by-1 vector"),
    ("TgtPosCov", "output", "目标位置协方差估计 Q -by- Q real positive semi-definite symmetric matrix"),
    ("TOAResp", "output", "基于 FFT 的 TOA 响应 P -by- M -by- L matrix | 1-by- L cell array"),
    ("TOAGrid", "output", "TOA 网格 P -by- L matrix | 1-by- L cell array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("TOA/TDOA measurement", "TOA/TDOA measurement", "测量类型", "choice", "TOA"),
    ("TOA spectrum analysis method", "TOA spectrum analysis method", "频谱分析方法", "choice", "FFT"),
    ("Enable known delay offset input", "Enable known delay offset input", "启用延迟偏移输入", "choice", "0"),
    ("Output variance of TOA/TDOA estimates", "Output variance of TOA/TDOA estimates", "启用", "choice", "TOA/TDOA estimates 0"),
    ("Output FFT-based TOA response", "Output FFT-based TOA response", "启用基于 FFT 的", "choice", "TOA response 0"),
    ("Enable forward-backward averaging", "Enable forward-backward averaging", "启用前向-后向平均", "choice", "0"),
    ("Spatial smoothing", "Spatial smoothing", "空间平滑参数", "value", "0"),
    ("Output estimated target position", "Output estimated target position", "启用估计的目标位置输出", "choice", "0"),
    ("Source of noise power", "Source of noise power", "噪声功率源", "choice", "Property"),
    ("Noise power (W)", "Noise power (W)", "高斯白噪声功率 positive", "value", None),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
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
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # TOA/TDOA measurement：选择量，按文档取值分支
    _v = _get(values, "TOA/TDOA measurement")
    if _v is None:
        parts.append("测量类型 = TOA")
    elif _same(_v, "TOA"):
        parts.append("测量类型 = TOA")
    elif _same(_v, "TDOA"):
        parts.append("测量类型 = TDOA")
    else:
        parts.append("测量类型 = " + _one(_v))
    # TOA spectrum analysis method：选择量，按文档取值分支
    _v = _get(values, "TOA spectrum analysis method")
    if _v is None:
        parts.append("频谱分析方法 = FFT")
    elif _same(_v, "FFT"):
        parts.append("频谱分析方法 = FFT")
    elif _same(_v, "MUSIC"):
        parts.append("频谱分析方法 = MUSIC")
    else:
        parts.append("频谱分析方法 = " + _one(_v))
    # Enable known delay offset input：选择量，按文档取值分支
    _v = _get(values, "Enable known delay offset input")
    if _v is None:
        parts.append("启用延迟偏移输入 = 0")
    elif _same(_v, "0"):
        parts.append("启用延迟偏移输入 = 0")
    elif _same(_v, "1"):
        parts.append("启用延迟偏移输入 = 1")
    else:
        parts.append("启用延迟偏移输入 = " + _one(_v))
    # Output variance of TOA/TDOA estimates：选择量，按文档取值分支
    _v = _get(values, "Output variance of TOA/TDOA estimates")
    if _v is None:
        parts.append("启用 = TOA/TDOA 估计的方差输出 0")
    elif _same(_v, "TOA/TDOA estimates 0"):
        parts.append("启用 = TOA/TDOA 估计的方差输出 0")
    elif _same(_v, "1"):
        parts.append("启用 = 1")
    else:
        parts.append("启用 = " + _one(_v))
    # Output FFT-based TOA response：选择量，按文档取值分支
    _v = _get(values, "Output FFT-based TOA response")
    if _v is None:
        parts.append("启用基于 FFT 的 = TOA 响应输出 0")
    elif _same(_v, "TOA response 0"):
        parts.append("启用基于 FFT 的 = TOA 响应输出 0")
    elif _same(_v, "1"):
        parts.append("启用基于 FFT 的 = 1")
    else:
        parts.append("启用基于 FFT 的 = " + _one(_v))
    # Enable forward-backward averaging：选择量，按文档取值分支
    _v = _get(values, "Enable forward-backward averaging")
    if _v is None:
        parts.append("启用前向-后向平均 = 0")
    elif _same(_v, "0"):
        parts.append("启用前向-后向平均 = 0")
    elif _same(_v, "1"):
        parts.append("启用前向-后向平均 = 1")
    else:
        parts.append("启用前向-后向平均 = " + _one(_v))
    # Spatial smoothing：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial smoothing")
    if _v in (None, ''):
        parts.append("空间平滑参数 = 0")
    else:
        parts.append("空间平滑参数 = " + _one(_v))
    # Output estimated target position：选择量，按文档取值分支
    _v = _get(values, "Output estimated target position")
    if _v is None:
        parts.append("启用估计的目标位置输出 = 0")
    elif _same(_v, "0"):
        parts.append("启用估计的目标位置输出 = 0")
    elif _same(_v, "1"):
        parts.append("启用估计的目标位置输出 = 1")
    else:
        parts.append("启用估计的目标位置输出 = " + _one(_v))
    # Source of noise power：选择量，按文档取值分支
    _v = _get(values, "Source of noise power")
    if _v is None:
        parts.append("噪声功率源 = Property")
    elif _same(_v, "Property"):
        parts.append("噪声功率源 = Property")
    elif _same(_v, "Input port"):
        parts.append("噪声功率源 = Input port")
    else:
        parts.append("噪声功率源 = " + _one(_v))
    # Noise power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise power (W)")
    if _v not in (None, ''):
        parts.append("高斯白噪声功率 positive = " + _one(_v))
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

