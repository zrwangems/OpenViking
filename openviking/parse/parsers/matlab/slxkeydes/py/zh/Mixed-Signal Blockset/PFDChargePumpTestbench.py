# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/PLL/Measurements & Testbenches/PFD_and_Charge_Pump_Testbench.md
"""块描述：PFDChargePumpTestbench（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PFDChargePumpTestbench"
TITLE = "PFD and Charge Pump Testbench"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Measurements & Testbenches/PFD_and_Charge_Pump_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于相位/频率检测器和电荷泵的通用测试环境"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PFD and Charge Pump Testbench 模块评估 PFD 和电荷泵的行为模型。单个激励发生器确定 PFD 是工作在相位偏移模式还是频率偏移模式。 PFD and Charge Pump Testbench 模块从 Stimulus 选项卡生成激励以驱动被测设备 (DUT)。用于验证 DUT 的设置参数在 Setup 选项卡中定义，目标验证指标在 Target Metrics 选项卡中定义。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("from PFD up", "input", "测量 PFD 参考频率 scalar"),
    ("from PFD down", "input", "测量 PFD 反馈频率 scalar"),
    ("from charge pump", "input", "测量电荷泵输出电流 scalar"),
    ("to PFD reference", "output", "向 PFD 提供参考频率 scalar"),
    ("to PFD feedback", "output", "向 PFD 提供反馈频率 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Phase sweep (°)", "Phase sweep (°)", "相对于相位偏移的最大相位偏移量", "value", "300"),
    ("Phase offset (°)", "Phase offset (°)", "相位扫描中心处的相对相位值", "value", "0"),
    ("Clock frequency (Hz)", "Clock frequency (Hz)", "期望参考时钟频率 2.5e9", "value", "Hz"),
    ("Number of phases in sweep", "Number of phases in sweep", "要仿真的均匀间隔相位偏移总数", "value", "2000"),
    ("Duty cycle (%)", "Duty cycle (%)", "激励时钟的占空比", "value", "50"),
    ("Plot figures on top after simulation", "Plot figures on top after simulation", "仿真后将图窗置于顶层", "toggle", "on"),
    ("Report PFD metrics", "Report PFD metrics", "报告 PFD 指标", "toggle", "on"),
    ("Report Charge Pump metrics", "Report Charge Pump metrics", "报告 Charge Pump 指标", "toggle", "on"),
    ("Logic Threshold (V)", "Logic Threshold (V)", "电荷泵输入端的开关阈值", "value", "0.5"),
    ("Enable increased buffer size", "Enable increased buffer size", "启用增加的缓冲区大小", "toggle", "off"),
    ("Buffer size", "Buffer size", "仿真期间可用的输入缓冲样本数", "value", "5"),
    ("Target deadband (°)", "Target deadband (°)", "零相位偏移附近降低灵敏度区域的最大可接受大小", "value", "0"),
    ("Target linear range (°)", "Target linear range (°)", "输出保持近似等于输入偏移时的最大相位偏移", "value", "290"),
    ("Target propagation delay (s)", "Target propagation delay (s)", "从输入到输出的最大可接受延迟", "value", "60e-12"),
    ("Target rise/fall time (s)", "Target rise/fall time (s)", "最大可接受 20% – 80% 上升/下降时间", "value", "30e-12"),
    ("Target sensitivity (A/°)", "Target sensitivity (A/°)", "电荷泵的最大可接受灵敏度", "value", "1e-9"),
    ("Target phase offset (°)", "Target phase offset (°)", "电荷泵输出端的最大可接受相位偏移", "value", "10"),
    ("Target spur current (A)", "Target spur current (A)", "电荷泵输出电流幅值 1e-7", "value", None),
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
    # Phase sweep (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase sweep (°)")
    if _v in (None, ''):
        parts.append("相对于相位偏移的最大相位偏移量 = 300")
    else:
        parts.append("相对于相位偏移的最大相位偏移量 = " + _one(_v))
    # Phase offset (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (°)")
    if _v in (None, ''):
        parts.append("相位扫描中心处的相对相位值 = 0")
    else:
        parts.append("相位扫描中心处的相对相位值 = " + _one(_v))
    # Clock frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock frequency (Hz)")
    if _v in (None, ''):
        parts.append("期望参考时钟频率 2.5e9 = Hz")
    else:
        parts.append("期望参考时钟频率 2.5e9 = " + _one(_v))
    # Number of phases in sweep：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of phases in sweep")
    if _v in (None, ''):
        parts.append("要仿真的均匀间隔相位偏移总数 = 2000")
    else:
        parts.append("要仿真的均匀间隔相位偏移总数 = " + _one(_v))
    # Duty cycle (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle (%)")
    if _v in (None, ''):
        parts.append("激励时钟的占空比 = 50")
    else:
        parts.append("激励时钟的占空比 = " + _one(_v))
    # Plot figures on top after simulation：开关量，if/else 分支
    _v = _get(values, "Plot figures on top after simulation")
    if _v is None:
        parts.append("仿真后将图窗置于顶层 = 开")
    elif _on(_v):
        parts.append("仿真后将图窗置于顶层 = 开")
    else:
        parts.append("仿真后将图窗置于顶层 = 关")
    # Report PFD metrics：开关量，if/else 分支
    _v = _get(values, "Report PFD metrics")
    if _v is None:
        parts.append("报告 PFD 指标 = 开")
    elif _on(_v):
        parts.append("报告 PFD 指标 = 开")
    else:
        parts.append("报告 PFD 指标 = 关")
    # Report Charge Pump metrics：开关量，if/else 分支
    _v = _get(values, "Report Charge Pump metrics")
    if _v is None:
        parts.append("报告 Charge Pump 指标 = 开")
    elif _on(_v):
        parts.append("报告 Charge Pump 指标 = 开")
    else:
        parts.append("报告 Charge Pump 指标 = 关")
    # Logic Threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Logic Threshold (V)")
    if _v in (None, ''):
        parts.append("电荷泵输入端的开关阈值 = 0.5")
    else:
        parts.append("电荷泵输入端的开关阈值 = " + _one(_v))
    # Enable increased buffer size：开关量，if/else 分支
    _v = _get(values, "Enable increased buffer size")
    if _v is None:
        parts.append("启用增加的缓冲区大小 = 关")
    elif _on(_v):
        parts.append("启用增加的缓冲区大小 = 开")
    else:
        parts.append("启用增加的缓冲区大小 = 关")
    # Buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size")
    if _v in (None, ''):
        parts.append("仿真期间可用的输入缓冲样本数 = 5")
    else:
        parts.append("仿真期间可用的输入缓冲样本数 = " + _one(_v))
    # Target deadband (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target deadband (°)")
    if _v in (None, ''):
        parts.append("零相位偏移附近降低灵敏度区域的最大可接受大小 = 0")
    else:
        parts.append("零相位偏移附近降低灵敏度区域的最大可接受大小 = " + _one(_v))
    # Target linear range (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target linear range (°)")
    if _v in (None, ''):
        parts.append("输出保持近似等于输入偏移时的最大相位偏移 = 290")
    else:
        parts.append("输出保持近似等于输入偏移时的最大相位偏移 = " + _one(_v))
    # Target propagation delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target propagation delay (s)")
    if _v in (None, ''):
        parts.append("从输入到输出的最大可接受延迟 = 60e-12")
    else:
        parts.append("从输入到输出的最大可接受延迟 = " + _one(_v))
    # Target rise/fall time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target rise/fall time (s)")
    if _v in (None, ''):
        parts.append("最大可接受 20% – 80% 上升/下降时间 = 30e-12")
    else:
        parts.append("最大可接受 20% – 80% 上升/下降时间 = " + _one(_v))
    # Target sensitivity (A/°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target sensitivity (A/°)")
    if _v in (None, ''):
        parts.append("电荷泵的最大可接受灵敏度 = 1e-9")
    else:
        parts.append("电荷泵的最大可接受灵敏度 = " + _one(_v))
    # Target phase offset (°)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase offset (°)")
    if _v in (None, ''):
        parts.append("电荷泵输出端的最大可接受相位偏移 = 10")
    else:
        parts.append("电荷泵输出端的最大可接受相位偏移 = " + _one(_v))
    # Target spur current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target spur current (A)")
    if _v not in (None, ''):
        parts.append("电荷泵输出电流幅值 1e-7 = " + _one(_v))

