# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SerDes Toolbox/Datapath Blocks/CTLE.md
"""块描述：CTLE（SerDes Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CTLE"
TITLE = "CTLE"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "SerDes Toolbox/Datapath Blocks/CTLE.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对连续时间线性均衡器 (CTLE) 进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CTLE 模块应用线性峰值滤波器来均衡逐样本输入信号的频率响应。均衡过程可减少有损信道导致的失真。除非定义增益-极点-零点 (GPZ) 矩阵，否则该滤波器为实一零点两极点 (1z/2p) 滤波器。时域滤波器系数可通过一个大型部分分式或多个级联节计算。"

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
    ("Mode", "Mode", "CTLE 工作模式", "choice", "Adapt"),
    ("Slice select", "Slice select", "选择要使用的 3D", "value", None),
    ("Configuration select", "Configuration select", "选择在固定模式下要应用的传递函数成员", "value", "0"),
    ("Specification", "Specification", "CTLE 响应的输入规格", "value", "'DC Gain and Peaking Gain'"),
    ("DC gain (dB)", "DC gain (dB)", "零频率处的增益", "value", "[0:-1:-8]"),
    ("Peaking gain (dB)", "Peaking gain (dB)", "AC 增益与 DC 增益之间的差值", "value", "[0:8]"),
    ("AC gain (dB)", "AC gain (dB)", "峰值频率处的增益", "value", "0"),
    ("Peaking frequency (Hz)", "Peaking frequency (Hz)", "CTLE 传递函数达到峰值时的近似频率", "value", "CTLE transfer function peaks 5e9"),
    ("Gain pole zero matrix", "Gain pole zero matrix", "增益极点零点 matrix", "value", None),
    ("Visualize Response", "Visualize Response", "绘制 CTLE 响应 button", "action", None),
    ("Launch CTLE Fitter App", "Launch CTLE Fitter App", "启动 CTLE Fitter 应用 button", "action", None),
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
        parts.append("CTLE 工作模式 = Adapt")
    elif _same(_v, "Adapt"):
        parts.append("CTLE 工作模式 = Adapt")
    elif _same(_v, "Off"):
        parts.append("CTLE 工作模式 = Off")
    elif _same(_v, "Fixed"):
        parts.append("CTLE 工作模式 = Fixed")
    else:
        parts.append("CTLE 工作模式 = " + _one(_v))
    # Slice select：要填值或数据，取实例值或占位符
    _v = _get(values, "Slice select")
    if _v not in (None, ''):
        parts.append("选择要使用的 3D = " + _one(_v))
    # Configuration select：要填值或数据，取实例值或占位符
    _v = _get(values, "Configuration select")
    if _v in (None, ''):
        parts.append("选择在固定模式下要应用的传递函数成员 = 0")
    else:
        parts.append("选择在固定模式下要应用的传递函数成员 = " + _one(_v))
    # Specification：要填值或数据，取实例值或占位符
    _v = _get(values, "Specification")
    if _v in (None, ''):
        parts.append("CTLE 响应的输入规格 = 'DC Gain and Peaking Gain'")
    else:
        parts.append("CTLE 响应的输入规格 = " + _one(_v))
    # DC gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC gain (dB)")
    if _v in (None, ''):
        parts.append("零频率处的增益 = [0:-1:-8]")
    else:
        parts.append("零频率处的增益 = " + _one(_v))
    # Peaking gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peaking gain (dB)")
    if _v in (None, ''):
        parts.append("AC 增益与 DC 增益之间的差值 = [0:8]")
    else:
        parts.append("AC 增益与 DC 增益之间的差值 = " + _one(_v))
    # AC gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC gain (dB)")
    if _v in (None, ''):
        parts.append("峰值频率处的增益 = 0")
    else:
        parts.append("峰值频率处的增益 = " + _one(_v))
    # Peaking frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peaking frequency (Hz)")
    if _v in (None, ''):
        parts.append("CTLE 传递函数达到峰值时的近似频率 = 5e9")
    else:
        parts.append("CTLE 传递函数达到峰值时的近似频率 = " + _one(_v))
    # Gain pole zero matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain pole zero matrix")
    if _v not in (None, ''):
        parts.append("增益极点零点 matrix = " + _one(_v))
    # Visualize Response：按钮型，只有帮助说明
    parts.append("绘制 CTLE 响应")
    # Launch CTLE Fitter App：按钮型，只有帮助说明
    parts.append("启动 CTLE Fitter 应用")

