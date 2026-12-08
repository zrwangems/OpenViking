# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SerDes Toolbox/Datapath Blocks/DFECDR.md
"""块描述：DFECDR（SerDes Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DFECDR"
TITLE = "DFECDR"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "SerDes Toolbox/Datapath Blocks/DFECDR.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "带时钟和数据恢复 (CDR) 的判决反馈均衡器 (DFE)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "DFECDR 模块可自适应地处理逐采样输入信号，或分析式处理冲激响应向量输入信号，以消除后游标抽头处的失真。 DFE 修改基带信号，以最小化时钟采样时刻的符号间干扰 (ISI)。DFE 在每个时钟采样时间对数据采样，并通过校正电压调整波形幅度。 对于冲激响应处理，使用 hula-hoop 算法查找时钟采样位置。然后使用迫零算法确定所需的 N 个校正因子，以使后续 N 个采样位置处无 ISI，其中 N 是 DFE 抽头数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WaveIn", "input", "输入基带信号 scalar | vector"),
    ("WaveOut", "output", "估计的信道输出 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mode", "Mode", "DFE 工作模式", "choice", "Adapt"),
    ("Initial tap weights (V)", "Initial tap weights (V)", "初始 DFE 抽头权重", "value", "[0 0 0 0]"),
    ("Adaptive gain", "Adaptive gain", "控制", "value", "DFE tap weight update rate 9.6e-5"),
    ("Adaptive step size (V)", "Adaptive step size (V)", "DFE 自适应步进分辨率", "value", "1e-06"),
    ("Minimum DFE tap value (V)", "Minimum DFE tap value (V)", "自适应抽头的最小值", "value", "-1"),
    ("Maximum DFE tap value (V)", "Maximum DFE tap value (V)", "自适应抽头的最大值", "value", "1"),
    ("2x tap weights", "2x tap weights", "将 DFE 抽头权重乘以二", "toggle", "off"),
    ("CDR Mode", "CDR Mode", "确定", "choice", "CDR order 1st order"),
    ("Phase Detector", "Phase Detector", "时钟相位检测器选项", "choice", "BangBang"),
    ("Phase Offset (symbol time)", "Phase Offset (symbol time)", "时钟相位偏移", "value", "0"),
    ("Reference offset (ppm)", "Reference offset (ppm)", "参考时钟偏移损伤", "value", "0"),
    ("Early/late count threshold", "Early/late count threshold", "触发相位更新的早/晚", "value", "CDR count threshold to trigger phase update 16"),
    ("Step (symbol time)", "Step (symbol time)", "时钟相位分辨率", "value", "0.0078"),
    ("Frequency tracking gain", "Frequency tracking gain", "频率跟踪的内部增益", "value", "0.00048828125"),
    ("Frequency tracking update", "Frequency tracking update", "频率跟踪更新", "value", "16"),
    ("Frequency step ramp", "Frequency step ramp", "初始内部频率跟踪增益达到指定值所需的符号时间数", "value", "3000"),
    ("Sensitivity (V)", "Sensitivity (V)", "采样锁存器亚稳态电压", "value", "0"),
    ("Tap weights", "Tap weights", "在 IBIS-AMI 模型中包含 Tap weights 参数", "toggle", "on"),
    ("Phase Offset", "Phase Offset", "在 IBIS-AMI 模型中包含 Phase Offset 参数", "toggle", "on"),
    ("Reference offset", "Reference offset", "在 IBIS-AMI 模型中包含 Reference offset 参数", "toggle", "on"),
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
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("DFE 工作模式 = Adapt")
    elif _same(_v, "Adapt"):
        parts.append("DFE 工作模式 = Adapt")
    elif _same(_v, "Off"):
        parts.append("DFE 工作模式 = Off")
    elif _same(_v, "Fixed"):
        parts.append("DFE 工作模式 = Fixed")
    else:
        parts.append("DFE 工作模式 = " + _one(_v))
    # Initial tap weights (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial tap weights (V)")
    if _v in (None, ''):
        parts.append("初始 DFE 抽头权重 = [0 0 0 0]")
    else:
        parts.append("初始 DFE 抽头权重 = " + _one(_v))
    # Adaptive gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive gain")
    if _v in (None, ''):
        parts.append("控制 = DFE 抽头权重更新速率 9.6e-5")
    else:
        parts.append("控制 = " + _one(_v))
    # Adaptive step size (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive step size (V)")
    if _v in (None, ''):
        parts.append("DFE 自适应步进分辨率 = 1e-06")
    else:
        parts.append("DFE 自适应步进分辨率 = " + _one(_v))
    # Minimum DFE tap value (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum DFE tap value (V)")
    if _v in (None, ''):
        parts.append("自适应抽头的最小值 = -1")
    else:
        parts.append("自适应抽头的最小值 = " + _one(_v))
    # Maximum DFE tap value (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum DFE tap value (V)")
    if _v in (None, ''):
        parts.append("自适应抽头的最大值 = 1")
    else:
        parts.append("自适应抽头的最大值 = " + _one(_v))
    # 2x tap weights：开关量，if/else 分支
    _v = _get(values, "2x tap weights")
    if _v is None:
        parts.append("将 DFE 抽头权重乘以二 = 关")
    elif _on(_v):
        parts.append("将 DFE 抽头权重乘以二 = 开")
    else:
        parts.append("将 DFE 抽头权重乘以二 = 关")
    # CDR Mode：选择量，按文档取值分支
    _v = _get(values, "CDR Mode")
    if _v is None:
        parts.append("确定 = CDR 阶数 1st order")
    elif _same(_v, "CDR order 1st order"):
        parts.append("确定 = CDR 阶数 1st order")
    elif _same(_v, "2nd order"):
        parts.append("确定 = 2nd order")
    else:
        parts.append("确定 = " + _one(_v))
    # Phase Detector：选择量，按文档取值分支
    _v = _get(values, "Phase Detector")
    if _v is None:
        parts.append("时钟相位检测器选项 = BangBang")
    elif _same(_v, "BangBang"):
        parts.append("时钟相位检测器选项 = BangBang")
    elif _same(_v, "BaudRateTypeA"):
        parts.append("时钟相位检测器选项 = BaudRateTypeA")
    else:
        parts.append("时钟相位检测器选项 = " + _one(_v))
    # Phase Offset (symbol time)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase Offset (symbol time)")
    if _v in (None, ''):
        parts.append("时钟相位偏移 = 0")
    else:
        parts.append("时钟相位偏移 = " + _one(_v))
    # Reference offset (ppm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference offset (ppm)")
    if _v in (None, ''):
        parts.append("参考时钟偏移损伤 = 0")
    else:
        parts.append("参考时钟偏移损伤 = " + _one(_v))
    # Early/late count threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Early/late count threshold")
    if _v in (None, ''):
        parts.append("触发相位更新的早/晚 = CDR 计数阈值 16")
    else:
        parts.append("触发相位更新的早/晚 = " + _one(_v))
    # Step (symbol time)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step (symbol time)")
    if _v in (None, ''):
        parts.append("时钟相位分辨率 = 0.0078")
    else:
        parts.append("时钟相位分辨率 = " + _one(_v))
    # Frequency tracking gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency tracking gain")
    if _v in (None, ''):
        parts.append("频率跟踪的内部增益 = 0.00048828125")
    else:
        parts.append("频率跟踪的内部增益 = " + _one(_v))
    # Frequency tracking update：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency tracking update")
    if _v in (None, ''):
        parts.append("频率跟踪更新 = 16")
    else:
        parts.append("频率跟踪更新 = " + _one(_v))
    # Frequency step ramp：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency step ramp")
    if _v in (None, ''):
        parts.append("初始内部频率跟踪增益达到指定值所需的符号时间数 = 3000")
    else:
        parts.append("初始内部频率跟踪增益达到指定值所需的符号时间数 = " + _one(_v))
    # Sensitivity (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensitivity (V)")
    if _v in (None, ''):
        parts.append("采样锁存器亚稳态电压 = 0")
    else:
        parts.append("采样锁存器亚稳态电压 = " + _one(_v))
    # Tap weights：开关量，if/else 分支
    _v = _get(values, "Tap weights")
    if _v is None:
        parts.append("在 IBIS-AMI 模型中包含 Tap weights 参数 = 开")
    elif _on(_v):
        parts.append("在 IBIS-AMI 模型中包含 Tap weights 参数 = 开")
    else:
        parts.append("在 IBIS-AMI 模型中包含 Tap weights 参数 = 关")
    # Phase Offset：开关量，if/else 分支
    _v = _get(values, "Phase Offset")
    if _v is None:
        parts.append("在 IBIS-AMI 模型中包含 Phase Offset 参数 = 开")
    elif _on(_v):
        parts.append("在 IBIS-AMI 模型中包含 Phase Offset 参数 = 开")
    else:
        parts.append("在 IBIS-AMI 模型中包含 Phase Offset 参数 = 关")
    # Reference offset：开关量，if/else 分支
    _v = _get(values, "Reference offset")
    if _v is None:
        parts.append("在 IBIS-AMI 模型中包含 Reference offset 参数 = 开")
    elif _on(_v):
        parts.append("在 IBIS-AMI 模型中包含 Reference offset 参数 = 开")
    else:
        parts.append("在 IBIS-AMI 模型中包含 Reference offset 参数 = 关")

