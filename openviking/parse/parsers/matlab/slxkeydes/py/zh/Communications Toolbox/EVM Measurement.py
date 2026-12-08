# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Utility Blocks/EVM_Measurement.md
"""块描述：EVM Measurement（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EVM Measurement"
TITLE = "EVM Measurement"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Utility Blocks/EVM_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量误差矢量幅度（EVM）"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "EVM Measurement 模块测量接收信号的均方根（RMS）EVM、最大 EVM 和百分位 EVM。EVM 是调制器或解调器性能的指标。 此图标显示了启用所有端口时的该模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ref", "input", "参考信号 array"),
    ("Rcv", "input", "接收信号 array"),
    ("RMS", "output", "RMS EVM 百分比 scalar"),
    ("max", "output", "最大 EVM 百分比 scalar"),
    ("X%", "output", "X% 的 EVM 测量值低于的值 scalar in the range [0, 100]"),
    ("nSym", "output", "符号数 positive integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Normalize RMS error vector by", "Normalize RMS error vector by", "归一化方法", "choice", "Average reference signal power"),
    ("Average constellation power", "Average constellation power", "平均星座功率", "value", "1"),
    ("Peak constellation power", "Peak constellation power", "峰值星座功率", "value", "1"),
    ("Reference signal", "Reference signal", "参考信号源", "choice", "Input port"),
    ("Reference constellation", "Reference constellation", "参考星座", "value", "constellation(pskmod((0:3)',4,pi/4,\"bin\"))"),
    ("Measurement interval", "Measurement interval", "测量区间源", "choice", "Input length"),
    ("Custom measurement interval", "Custom measurement interval", "自定义测量区间", "value", "100"),
    ("Averaging dimensions", "Averaging dimensions", "求平均维度", "value", "1"),
    ("Output maximum EVM", "Output maximum EVM", "用于添加 max 端口以输出最大 EVM 测量值的选项", "toggle", "Off"),
    ("Output X-percentile EVM", "Output X-percentile EVM", "用于添加 X% 端口以输出 X 百分位 EVM 测量值的选项", "toggle", "Off"),
    ("X-percentile value (%)", "X-percentile value (%)", "X% 的", "value", "EVM measurements fall 95"),
    ("Output the number of symbols processed", "Output the number of symbols processed", "用于添加 nSym 端口以输出符号数的选项", "toggle", "Off"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Normalize RMS error vector by：选择量，按文档取值分支
    _v = _get(values, "Normalize RMS error vector by")
    if _v is None:
        parts.append("归一化方法 = Average reference signal power")
    elif _same(_v, "Average reference signal power"):
        parts.append("归一化方法 = Average reference signal power")
    elif _same(_v, "Average constellation power"):
        parts.append("归一化方法 = Average constellation power")
    elif _same(_v, "Peak constellation power"):
        parts.append("归一化方法 = Peak constellation power")
    else:
        parts.append("归一化方法 = " + _one(_v))
    # Average constellation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Average constellation power")
    if _v in (None, ''):
        parts.append("平均星座功率 = 1")
    else:
        parts.append("平均星座功率 = " + _one(_v))
    # Peak constellation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak constellation power")
    if _v in (None, ''):
        parts.append("峰值星座功率 = 1")
    else:
        parts.append("峰值星座功率 = " + _one(_v))
    # Reference signal：选择量，按文档取值分支
    _v = _get(values, "Reference signal")
    if _v is None:
        parts.append("参考信号源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("参考信号源 = Input port")
    elif _same(_v, "Estimated from reference constellation"):
        parts.append("参考信号源 = Estimated from reference constellation")
    else:
        parts.append("参考信号源 = " + _one(_v))
    # Reference constellation：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference constellation")
    if _v in (None, ''):
        parts.append("参考星座 = constellation(pskmod((0:3)',4,pi/4,\"bin\"))")
    else:
        parts.append("参考星座 = " + _one(_v))
    # Measurement interval：选择量，按文档取值分支
    _v = _get(values, "Measurement interval")
    if _v is None:
        parts.append("测量区间源 = Input length")
    elif _same(_v, "Input length"):
        parts.append("测量区间源 = Input length")
    elif _same(_v, "Entire history"):
        parts.append("测量区间源 = Entire history")
    elif _same(_v, "Custom"):
        parts.append("测量区间源 = Custom")
    elif _same(_v, "Custom with periodic reset"):
        parts.append("测量区间源 = Custom with periodic reset")
    else:
        parts.append("测量区间源 = " + _one(_v))
    # Custom measurement interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom measurement interval")
    if _v in (None, ''):
        parts.append("自定义测量区间 = 100")
    else:
        parts.append("自定义测量区间 = " + _one(_v))
    # Averaging dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Averaging dimensions")
    if _v in (None, ''):
        parts.append("求平均维度 = 1")
    else:
        parts.append("求平均维度 = " + _one(_v))
    # Output maximum EVM：开关量，if/else 分支
    _v = _get(values, "Output maximum EVM")
    if _v is None:
        parts.append("用于添加 max 端口以输出最大 EVM 测量值的选项 = 关")
    elif _on(_v):
        parts.append("用于添加 max 端口以输出最大 EVM 测量值的选项 = 开")
    else:
        parts.append("用于添加 max 端口以输出最大 EVM 测量值的选项 = 关")
    # Output X-percentile EVM：开关量，if/else 分支
    _v = _get(values, "Output X-percentile EVM")
    if _v is None:
        parts.append("用于添加 X% 端口以输出 X 百分位 EVM 测量值的选项 = 关")
    elif _on(_v):
        parts.append("用于添加 X% 端口以输出 X 百分位 EVM 测量值的选项 = 开")
    else:
        parts.append("用于添加 X% 端口以输出 X 百分位 EVM 测量值的选项 = 关")
    # X-percentile value (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "X-percentile value (%)")
    if _v in (None, ''):
        parts.append("X% 的 = EVM 测量值低于的值 95")
    else:
        parts.append("X% 的 = " + _one(_v))
    # Output the number of symbols processed：开关量，if/else 分支
    _v = _get(values, "Output the number of symbols processed")
    if _v is None:
        parts.append("用于添加 nSym 端口以输出符号数的选项 = 关")
    elif _on(_v):
        parts.append("用于添加 nSym 端口以输出符号数的选项 = 开")
    else:
        parts.append("用于添加 nSym 端口以输出符号数的选项 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

