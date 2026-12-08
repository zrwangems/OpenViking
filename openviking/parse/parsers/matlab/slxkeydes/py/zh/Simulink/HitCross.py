# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Discontinuities/Hit_Crossing.md
"""块描述：HitCross（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "HitCross"
TITLE = "Hit Crossing"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Discontinuities/Hit_Crossing.md",
    "Simulink/Messages & Events/Hit_Crossing_Probe.md",
    "SimEvents/Hit_Crossing.md",
    "HDL Coder/Discontinuities/Hit_Crossing.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "检测穿越点"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Hit Crossing 模块检测输入何时在由穿越方向属性指定的方向上到达穿越偏移量参数值。 您可以将该模块配置为输出 1 或 0 信号、消息或函数调用事件。有关详细信息，请参阅输出。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量"),
    ("Port_1", "output", "输出信号 标量 | 向量 | 消息 | 函数调用事件"),
    ("CrossingType", "output", "过零的方向 None | NegativeToPositive | NegativeToZero | ZeroToPositive | PositiveToNegative | PositiveToZero | ZeroToNegative"),
    ("Index", "output", "发生穿越事件的输入信号的索引 非负整数"),
    ("Time", "output", "穿越事件的时间 有限实数"),
    ("Offset", "output", "检测的穿越值 0 | 实数值"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Hit crossing offset", "穿越偏移量", "检测的穿越值", "choice", "0"),
    ("Hit crossing direction", "穿越方向", "输入信号的穿越方向", "choice", "either"),
    ("Show output port", "显示输出端口", "显示输出端口", "toggle", "off"),
    ("Output type", "输出类型", "选择信号、消息或函数调用输出 信号 （Simulink ®", "choice", "(default for Simulink ® )"),
    ("Enable zero-crossing detection", "启用过零检测", "启用过零检测", "toggle", "on"),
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
    # 穿越偏移量：选择量，按文档取值分支
    _v = _get(values, "Hit crossing offset")
    if _v is None:
        parts.append("检测的穿越值 = 0")
    elif _same(_v, "0"):
        parts.append("检测的穿越值 = 0")
    elif _same(_v, "real values"):
        parts.append("检测的穿越值 = 实数值")
    else:
        parts.append("检测的穿越值 = " + _one(_v))
    # 穿越方向：选择量，按文档取值分支
    _v = _get(values, "Hit crossing direction")
    if _v is None:
        parts.append("输入信号的穿越方向 = 任一沿")
    elif _same(_v, "either"):
        parts.append("输入信号的穿越方向 = 任一沿")
    elif _same(_v, "falling"):
        parts.append("输入信号的穿越方向 = 下降沿")
    elif _same(_v, "rising"):
        parts.append("输入信号的穿越方向 = 上升沿")
    else:
        parts.append("输入信号的穿越方向 = " + _one(_v))
    # 显示输出端口：开关量，if/else 分支
    _v = _get(values, "Show output port")
    if _v is None:
        parts.append("显示输出端口 = 关")
    elif _on(_v):
        parts.append("显示输出端口 = 开")
    else:
        parts.append("显示输出端口 = 关")
    # 输出类型：选择量，按文档取值分支
    _v = _get(values, "Output type")
    if _v is None:
        parts.append("选择信号、消息或函数调用输出 信号 （Simulink ® = 的默认值）")
    elif _same(_v, "(default for Simulink ® )"):
        parts.append("选择信号、消息或函数调用输出 信号 （Simulink ® = 的默认值）")
    elif _same(_v, "Message (default for SimEvents)"):
        parts.append("选择信号、消息或函数调用输出 信号 （Simulink ® = 消息 （SimEvents 的默认值）")
    elif _same(_v, "Function-Call"):
        parts.append("选择信号、消息或函数调用输出 信号 （Simulink ® = 函数调用")
    else:
        parts.append("选择信号、消息或函数调用输出 信号 （Simulink ® = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 开")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")

