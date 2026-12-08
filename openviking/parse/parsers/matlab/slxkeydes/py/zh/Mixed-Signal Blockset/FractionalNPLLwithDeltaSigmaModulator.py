# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/PLL/Architectures/Fractional_N_PLL_with_Delta_Sigma_Modulator.md
"""块描述：FractionalNPLLwithDeltaSigmaModulator（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FractionalNPLLwithDeltaSigmaModulator"
TITLE = "Fractional N PLL with Delta Sigma Modulator"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Architectures/Fractional_N_PLL_with_Delta_Sigma_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于 Delta Sigma 调制器的分数 N PLL 架构的频率合成器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Fractional N PLL with Delta Sigma Modulator 参考架构使用带有 DSM 的 Fractional Clock Divider 模块作为 PLL 系统中的分频器。该分频器使用 delta sigma 调制技术将 VCO 输出信号的频率除以一个分数值，使其可与 PFD 参考信号频率相比较。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("clk in", "input", "输入时钟信号 scalar"),
    ("clk out", "output", "输出时钟信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Edit System", "Edit System", "断开库模块链接并用适当的值替换内部变量 button", "action", None),
    ("Enable increased buffer size", "Enable increased buffer size", "启用增加的缓冲区大小 button", "action", None),
    ("Buffer size for loop filter", "Buffer size for loop filter", "环路滤波器缓冲区大小", "value", "1000"),
    ("Buffer size for PFD, charge pump, VCO, prescaler", "Buffer size for PFD, charge pump, VCO, prescaler", "PFD、电荷泵、VCO 和预分频器的缓冲区大小", "value", "VCO, and prescaler 10"),
    ("Deadband compensation (s)", "Deadband compensation (s)", "在零相位偏移附近为有效输出添加的延迟", "value", "40e-12"),
    ("Enable impairments", "Enable impairments", "向仿真添加电路损伤", "toggle", "off"),
    ("Output step size calculation", "Output step size calculation", "确定如何计算输出步长", "choice", "Default"),
    ("Maximum frequency of interest (Hz)", "Maximum frequency of interest (Hz)", "输出端感兴趣的最大频率", "value", "10e9"),
    ("Rise/fall time (s)", "Rise/fall time (s)", "PFD 的 up 输出端口的 20% – 80% 上升/下降时间", "value", "PFD 3e-11"),
    ("Propagation Delay (s)", "Propagation Delay (s)", "PFD 从输入端口到输出端口的延迟", "value", "PFD 50e-12"),
    ("Output current (A)", "Output current (A)", "设计输出电流", "value", "1e-3"),
    ("Input threshold (V)", "Input threshold (V)", "输入端口处的逻辑切换阈值", "value", "0.5"),
    ("Enable current impairments", "Enable current impairments", "向仿真添加电流损伤", "toggle", "off"),
    ("Current imbalance (A)", "Current imbalance (A)", "满量程正电流与负电流之间的差值", "value", "1e-7"),
    ("Leakage current (A)", "Leakage current (A)", "无任何输入时的输出电流", "value", "1e-8"),
    ("Enable timing impairments", "Enable timing impairments", "向仿真添加时序损伤", "toggle", "off"),
    ("Propagation delay (s)", "Propagation delay (s)", "从电荷泵的 up 输入端口到输出端口的总传播延迟", "value", "6e-9"),
    ("Rise/fall time", "Rise/fall time", "down 输入端口的 20% – 80% 上升/下降时间", "value", "2e-9"),
    ("Specify using", "Specify using", "定义如何指定 VCO 输出频率", "choice", "Voltage sensitivity"),
    ("Voltage sensitivity (Hz/V)", "Voltage sensitivity (Hz/V)", "VCO 输出频率变化的度量", "value", "VCO 100e6"),
    ("Free running frequency (Hz)", "Free running frequency (Hz)", "无控制电压时的", "value", "1.8e9"),
    ("Control voltage (V)", "Control voltage (V)", "控制电压值", "value", "[-5 0 5]"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "VCO 输出频率值", "value", "[2e9 2.5e9 3e9]"),
    ("Output amplitude", "Output amplitude", "VCO 输出电压的最大幅度", "value", "VCO output voltage 1"),
    ("Add phase noise", "Add phase noise", "添加作为频率函数的相位噪声", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声相对于载波频率的频率偏移", "value", "[10e3 100e3 1e6 3e6 10e6]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "在相对于载波的指定频率偏移处的相位噪声功率", "value", "[-77 -108 -134 -145 -154]"),
    ("Estimate phase noise parameters", "Estimate phase noise parameters", "自动估计相位噪声参数", "toggle", "on"),
    ("Period jitter (S)", "Period jitter (S)", "周期抖动的标准差", "value", "2.6794e-15"),
    ("Flicker corner frequency (Hz)", "Flicker corner frequency (Hz)", "闪烁噪声的转角频率", "value", "517103.8168"),
    ("Plot fit", "Plot fit", "绘制指定的和预期的 VCO 输出相位噪声密度 button", "action", None),
    ("Fractional clock divider value", "Fractional clock divider value", "时钟分频器对输入频率进行分频的值", "value", "70.20"),
    ("Delta Sigma Modulator order", "Delta Sigma Modulator order", "Delta Sigma", "choice", "Modulator 3rd order"),
    ("Min clock divider value", "Min clock divider value", "时钟分频器可对输入频率进行分频的最小值", "value", "70"),
    ("Filter component values", "Filter component values", "确定滤波器元件的计算方式", "choice", "Automatic"),
    ("Loop bandwidth (Hz)", "Loop bandwidth (Hz)", "开环传递函数幅度变为 1 时的频率", "value", "0.5e6"),
    ("Phase margin (degrees)", "Phase margin (degrees)", "从 180° 中减去在环路带宽处开环传递函数的相位", "value", "45"),
    ("Loop filter type", "Loop filter type", "环路滤波器的阶数 3rd Order", "choice", "Passive"),
    ("C1 (F)", "C1 (F)", "电容 1", "value", "3e-11"),
    ("C2 (F)", "C2 (F)", "电容 2", "value", "3.3e-10"),
    ("C3 (F)", "C3 (F)", "电容 3", "value", "2.15e-12"),
    ("C4 (F)", "C4 (F)", "电容 4", "value", "1e-12"),
    ("R2 (ohms)", "R2 (ohms)", "电阻 2", "value", "2.33e+03"),
    ("R3 (ohms)", "R3 (ohms)", "电阻 3", "value", "2.98e+04"),
    ("R4 (ohms)", "R4 (ohms)", "电阻 4", "value", "12e3"),
    ("Operating temperature (℃)", "Operating temperature (℃)", "用于确定热噪声水平的温度", "value", "30"),
    ("Export Loop Filter Component Values", "Export Loop Filter Component Values", "导出环路滤波器组件值 button", "action", None),
    ("PFD up and PFD down (pfd_up and pfd_down)", "PFD up and PFD down (pfd_up and pfd_down)", "选择以探测 PFD 输出", "toggle", "off"),
    ("Charge pump output (cp_out)", "Charge pump output (cp_out)", "选择以探测电荷泵输出", "toggle", "off"),
    ("Loop filter output (lf_out)", "Loop filter output (lf_out)", "选择以探测环路滤波器输出", "toggle", "off"),
    ("Prescaler output (ps_out)", "Prescaler output (ps_out)", "选择以探测预分频器输出", "toggle", "off"),
    ("Open Loop Analysis", "Open Loop Analysis", "绘制仿真前开环分析图", "toggle", "on"),
    ("Closed Loop Analysis", "Closed Loop Analysis", "绘制仿真前闭环分析图", "toggle", "off"),
    ("Plot Loop Dynamics", "Plot Loop Dynamics", "绘制 PLL 系统的环路动态 button", "action", None),
    ("Estimate phase noise", "Estimate phase noise", "根据输入时钟估计相位噪声", "toggle", "off"),
    ("Reference frequency (Hz)", "Reference frequency (Hz)", "输入时钟的参考频率", "value", "10e6"),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "可分辨的最小正频率", "value", "10e3"),
    ("Frequency offset vector (Hz)", "Frequency offset vector (Hz)", "相对于基频计算相位噪声的频率点", "value", "[10e3 100e3 1e6 3e6 10e6]"),
    ("Target phase-noise levels (dBc/Hz)", "Target phase-noise levels (dBc/Hz)", "给定频率偏移向量对应的目标相位噪声曲线", "value", "-inf"),
    ("Plot estimated phase noise", "Plot estimated phase noise", "绘制估计的输入时钟相位噪声 button", "action", None),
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
    # Edit System：按钮型，只有帮助说明
    parts.append("断开库模块链接并用适当的值替换内部变量")
    # Enable increased buffer size：按钮型，只有帮助说明
    parts.append("启用增加的缓冲区大小")
    # Buffer size for loop filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size for loop filter")
    if _v in (None, ''):
        parts.append("环路滤波器缓冲区大小 = 1000")
    else:
        parts.append("环路滤波器缓冲区大小 = " + _one(_v))
    # Buffer size for PFD, charge pump, VCO, prescaler：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size for PFD, charge pump, VCO, prescaler")
    if _v in (None, ''):
        parts.append("PFD、电荷泵、VCO 和预分频器的缓冲区大小 = 10")
    else:
        parts.append("PFD、电荷泵、VCO 和预分频器的缓冲区大小 = " + _one(_v))
    # Deadband compensation (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband compensation (s)")
    if _v in (None, ''):
        parts.append("在零相位偏移附近为有效输出添加的延迟 = 40e-12")
    else:
        parts.append("在零相位偏移附近为有效输出添加的延迟 = " + _one(_v))
    # Enable impairments：开关量，if/else 分支
    _v = _get(values, "Enable impairments")
    if _v is None:
        parts.append("向仿真添加电路损伤 = 关")
    elif _on(_v):
        parts.append("向仿真添加电路损伤 = 开")
    else:
        parts.append("向仿真添加电路损伤 = 关")
    # Output step size calculation：选择量，按文档取值分支
    _v = _get(values, "Output step size calculation")
    if _v is None:
        parts.append("确定如何计算输出步长 = Default")
    elif _same(_v, "Default"):
        parts.append("确定如何计算输出步长 = Default")
    elif _same(_v, "Advanced"):
        parts.append("确定如何计算输出步长 = Advanced")
    else:
        parts.append("确定如何计算输出步长 = " + _one(_v))
    # Maximum frequency of interest (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum frequency of interest (Hz)")
    if _v in (None, ''):
        parts.append("输出端感兴趣的最大频率 = 10e9")
    else:
        parts.append("输出端感兴趣的最大频率 = " + _one(_v))
    # Rise/fall time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time (s)")
    if _v in (None, ''):
        parts.append("PFD 的 up 输出端口的 20% – 80% 上升/下降时间 = 3e-11")
    else:
        parts.append("PFD 的 up 输出端口的 20% – 80% 上升/下降时间 = " + _one(_v))
    # Propagation Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation Delay (s)")
    if _v in (None, ''):
        parts.append("PFD 从输入端口到输出端口的延迟 = 50e-12")
    else:
        parts.append("PFD 从输入端口到输出端口的延迟 = " + _one(_v))
    # Output current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output current (A)")
    if _v in (None, ''):
        parts.append("设计输出电流 = 1e-3")
    else:
        parts.append("设计输出电流 = " + _one(_v))
    # Input threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input threshold (V)")
    if _v in (None, ''):
        parts.append("输入端口处的逻辑切换阈值 = 0.5")
    else:
        parts.append("输入端口处的逻辑切换阈值 = " + _one(_v))
    # Enable current impairments：开关量，if/else 分支
    _v = _get(values, "Enable current impairments")
    if _v is None:
        parts.append("向仿真添加电流损伤 = 关")
    elif _on(_v):
        parts.append("向仿真添加电流损伤 = 开")
    else:
        parts.append("向仿真添加电流损伤 = 关")
    # Current imbalance (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current imbalance (A)")
    if _v in (None, ''):
        parts.append("满量程正电流与负电流之间的差值 = 1e-7")
    else:
        parts.append("满量程正电流与负电流之间的差值 = " + _one(_v))
    # Leakage current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Leakage current (A)")
    if _v in (None, ''):
        parts.append("无任何输入时的输出电流 = 1e-8")
    else:
        parts.append("无任何输入时的输出电流 = " + _one(_v))
    # Enable timing impairments：开关量，if/else 分支
    _v = _get(values, "Enable timing impairments")
    if _v is None:
        parts.append("向仿真添加时序损伤 = 关")
    elif _on(_v):
        parts.append("向仿真添加时序损伤 = 开")
    else:
        parts.append("向仿真添加时序损伤 = 关")
    # Propagation delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation delay (s)")
    if _v in (None, ''):
        parts.append("从电荷泵的 up 输入端口到输出端口的总传播延迟 = 6e-9")
    else:
        parts.append("从电荷泵的 up 输入端口到输出端口的总传播延迟 = " + _one(_v))
    # Rise/fall time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time")
    if _v in (None, ''):
        parts.append("down 输入端口的 20% – 80% 上升/下降时间 = 2e-9")
    else:
        parts.append("down 输入端口的 20% – 80% 上升/下降时间 = " + _one(_v))
    # Specify using：选择量，按文档取值分支
    _v = _get(values, "Specify using")
    if _v is None:
        parts.append("定义如何指定 VCO 输出频率 = Voltage sensitivity")
    elif _same(_v, "Voltage sensitivity"):
        parts.append("定义如何指定 VCO 输出频率 = Voltage sensitivity")
    elif _same(_v, "Output frequency vs. control voltage"):
        parts.append("定义如何指定 VCO 输出频率 = Output frequency vs. control voltage")
    else:
        parts.append("定义如何指定 VCO 输出频率 = " + _one(_v))
    # Voltage sensitivity (Hz/V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sensitivity (Hz/V)")
    if _v in (None, ''):
        parts.append("VCO 输出频率变化的度量 = 100e6")
    else:
        parts.append("VCO 输出频率变化的度量 = " + _one(_v))
    # Free running frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Free running frequency (Hz)")
    if _v in (None, ''):
        parts.append("无控制电压时的 = VCO 输出频率 1.8e9")
    else:
        parts.append("无控制电压时的 = " + _one(_v))
    # Control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control voltage (V)")
    if _v in (None, ''):
        parts.append("控制电压值 = [-5 0 5]")
    else:
        parts.append("控制电压值 = " + _one(_v))
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("VCO 输出频率值 = [2e9 2.5e9 3e9]")
    else:
        parts.append("VCO 输出频率值 = " + _one(_v))
    # Output amplitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Output amplitude")
    if _v in (None, ''):
        parts.append("VCO 输出电压的最大幅度 = 1")
    else:
        parts.append("VCO 输出电压的最大幅度 = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("添加作为频率函数的相位噪声 = 关")
    elif _on(_v):
        parts.append("添加作为频率函数的相位噪声 = 开")
    else:
        parts.append("添加作为频率函数的相位噪声 = 关")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("相位噪声相对于载波频率的频率偏移 = [10e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("相位噪声相对于载波频率的频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("在相对于载波的指定频率偏移处的相位噪声功率 = [-77 -108 -134 -145 -154]")
    else:
        parts.append("在相对于载波的指定频率偏移处的相位噪声功率 = " + _one(_v))
    # Estimate phase noise parameters：开关量，if/else 分支
    _v = _get(values, "Estimate phase noise parameters")
    if _v is None:
        parts.append("自动估计相位噪声参数 = 开")
    elif _on(_v):
        parts.append("自动估计相位噪声参数 = 开")
    else:
        parts.append("自动估计相位噪声参数 = 关")
    # Period jitter (S)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period jitter (S)")
    if _v in (None, ''):
        parts.append("周期抖动的标准差 = 2.6794e-15")
    else:
        parts.append("周期抖动的标准差 = " + _one(_v))
    # Flicker corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("闪烁噪声的转角频率 = 517103.8168")
    else:
        parts.append("闪烁噪声的转角频率 = " + _one(_v))
    # Plot fit：按钮型，只有帮助说明
    parts.append("绘制指定的和预期的 VCO 输出相位噪声密度")
    # Fractional clock divider value：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional clock divider value")
    if _v in (None, ''):
        parts.append("时钟分频器对输入频率进行分频的值 = 70.20")
    else:
        parts.append("时钟分频器对输入频率进行分频的值 = " + _one(_v))
    # Delta Sigma Modulator order：选择量，按文档取值分支
    _v = _get(values, "Delta Sigma Modulator order")
    if _v is None:
        parts.append("Delta Sigma = Modulator 的阶数 3rd order")
    elif _same(_v, "Modulator 3rd order"):
        parts.append("Delta Sigma = Modulator 的阶数 3rd order")
    elif _same(_v, "1st order"):
        parts.append("Delta Sigma = 1st order")
    elif _same(_v, "2nd order"):
        parts.append("Delta Sigma = 2nd order")
    elif _same(_v, "4th order"):
        parts.append("Delta Sigma = 4th order")
    else:
        parts.append("Delta Sigma = " + _one(_v))
    # Min clock divider value：要填值或数据，取实例值或占位符
    _v = _get(values, "Min clock divider value")
    if _v in (None, ''):
        parts.append("时钟分频器可对输入频率进行分频的最小值 = 70")
    else:
        parts.append("时钟分频器可对输入频率进行分频的最小值 = " + _one(_v))
    # Filter component values：选择量，按文档取值分支
    _v = _get(values, "Filter component values")
    if _v is None:
        parts.append("确定滤波器元件的计算方式 = Automatic")
    elif _same(_v, "Automatic"):
        parts.append("确定滤波器元件的计算方式 = Automatic")
    elif _same(_v, "Manual"):
        parts.append("确定滤波器元件的计算方式 = Manual")
    else:
        parts.append("确定滤波器元件的计算方式 = " + _one(_v))
    # Loop bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Loop bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("开环传递函数幅度变为 1 时的频率 = 0.5e6")
    else:
        parts.append("开环传递函数幅度变为 1 时的频率 = " + _one(_v))
    # Phase margin (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase margin (degrees)")
    if _v in (None, ''):
        parts.append("从 180° 中减去在环路带宽处开环传递函数的相位 = 45")
    else:
        parts.append("从 180° 中减去在环路带宽处开环传递函数的相位 = " + _one(_v))
    # Loop filter type：选择量，按文档取值分支
    _v = _get(values, "Loop filter type")
    if _v is None:
        parts.append("环路滤波器的阶数 3rd Order = Passive")
    elif _same(_v, "Passive"):
        parts.append("环路滤波器的阶数 3rd Order = Passive")
    elif _same(_v, "2nd Order Passive"):
        parts.append("环路滤波器的阶数 3rd Order = 2nd Order Passive")
    elif _same(_v, "4th Order Passive"):
        parts.append("环路滤波器的阶数 3rd Order = 4th Order Passive")
    else:
        parts.append("环路滤波器的阶数 3rd Order = " + _one(_v))
    # C1 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C1 (F)")
    if _v in (None, ''):
        parts.append("电容 1 = 3e-11")
    else:
        parts.append("电容 1 = " + _one(_v))
    # C2 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C2 (F)")
    if _v in (None, ''):
        parts.append("电容 2 = 3.3e-10")
    else:
        parts.append("电容 2 = " + _one(_v))
    # C3 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C3 (F)")
    if _v in (None, ''):
        parts.append("电容 3 = 2.15e-12")
    else:
        parts.append("电容 3 = " + _one(_v))
    # C4 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C4 (F)")
    if _v in (None, ''):
        parts.append("电容 4 = 1e-12")
    else:
        parts.append("电容 4 = " + _one(_v))
    # R2 (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "R2 (ohms)")
    if _v in (None, ''):
        parts.append("电阻 2 = 2.33e+03")
    else:
        parts.append("电阻 2 = " + _one(_v))
    # R3 (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "R3 (ohms)")
    if _v in (None, ''):
        parts.append("电阻 3 = 2.98e+04")
    else:
        parts.append("电阻 3 = " + _one(_v))
    # R4 (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "R4 (ohms)")
    if _v in (None, ''):
        parts.append("电阻 4 = 12e3")
    else:
        parts.append("电阻 4 = " + _one(_v))
    # Operating temperature (℃)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating temperature (℃)")
    if _v in (None, ''):
        parts.append("用于确定热噪声水平的温度 = 30")
    else:
        parts.append("用于确定热噪声水平的温度 = " + _one(_v))
    # Export Loop Filter Component Values：按钮型，只有帮助说明
    parts.append("导出环路滤波器组件值")
    # PFD up and PFD down (pfd_up and pfd_down)：开关量，if/else 分支
    _v = _get(values, "PFD up and PFD down (pfd_up and pfd_down)")
    if _v is None:
        parts.append("选择以探测 PFD 输出 = 关")
    elif _on(_v):
        parts.append("选择以探测 PFD 输出 = 开")
    else:
        parts.append("选择以探测 PFD 输出 = 关")
    # Charge pump output (cp_out)：开关量，if/else 分支
    _v = _get(values, "Charge pump output (cp_out)")
    if _v is None:
        parts.append("选择以探测电荷泵输出 = 关")
    elif _on(_v):
        parts.append("选择以探测电荷泵输出 = 开")
    else:
        parts.append("选择以探测电荷泵输出 = 关")
    # Loop filter output (lf_out)：开关量，if/else 分支
    _v = _get(values, "Loop filter output (lf_out)")
    if _v is None:
        parts.append("选择以探测环路滤波器输出 = 关")
    elif _on(_v):
        parts.append("选择以探测环路滤波器输出 = 开")
    else:
        parts.append("选择以探测环路滤波器输出 = 关")
    # Prescaler output (ps_out)：开关量，if/else 分支
    _v = _get(values, "Prescaler output (ps_out)")
    if _v is None:
        parts.append("选择以探测预分频器输出 = 关")
    elif _on(_v):
        parts.append("选择以探测预分频器输出 = 开")
    else:
        parts.append("选择以探测预分频器输出 = 关")
    # Open Loop Analysis：开关量，if/else 分支
    _v = _get(values, "Open Loop Analysis")
    if _v is None:
        parts.append("绘制仿真前开环分析图 = 开")
    elif _on(_v):
        parts.append("绘制仿真前开环分析图 = 开")
    else:
        parts.append("绘制仿真前开环分析图 = 关")
    # Closed Loop Analysis：开关量，if/else 分支
    _v = _get(values, "Closed Loop Analysis")
    if _v is None:
        parts.append("绘制仿真前闭环分析图 = 关")
    elif _on(_v):
        parts.append("绘制仿真前闭环分析图 = 开")
    else:
        parts.append("绘制仿真前闭环分析图 = 关")
    # Plot Loop Dynamics：按钮型，只有帮助说明
    parts.append("绘制 PLL 系统的环路动态")
    # Estimate phase noise：开关量，if/else 分支
    _v = _get(values, "Estimate phase noise")
    if _v is None:
        parts.append("根据输入时钟估计相位噪声 = 关")
    elif _on(_v):
        parts.append("根据输入时钟估计相位噪声 = 开")
    else:
        parts.append("根据输入时钟估计相位噪声 = 关")
    # Reference frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference frequency (Hz)")
    if _v in (None, ''):
        parts.append("输入时钟的参考频率 = 10e6")
    else:
        parts.append("输入时钟的参考频率 = " + _one(_v))
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("可分辨的最小正频率 = 10e3")
    else:
        parts.append("可分辨的最小正频率 = " + _one(_v))
    # Frequency offset vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency offset vector (Hz)")
    if _v in (None, ''):
        parts.append("相对于基频计算相位噪声的频率点 = [10e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("相对于基频计算相位噪声的频率点 = " + _one(_v))
    # Target phase-noise levels (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase-noise levels (dBc/Hz)")
    if _v in (None, ''):
        parts.append("给定频率偏移向量对应的目标相位噪声曲线 = -inf")
    else:
        parts.append("给定频率偏移向量对应的目标相位噪声曲线 = " + _one(_v))
    # Plot estimated phase noise：按钮型，只有帮助说明
    parts.append("绘制估计的输入时钟相位噪声")

