# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Logic and Bit Operations/Shift_Arithmetic.md
"""块描述：ArithShift（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ArithShift"
TITLE = "Shift Arithmetic"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Logic and Bit Operations/Shift_Arithmetic.md",
    "HDL Coder/Logic and Bit Operations/Shift_Arithmetic.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "移动信号的位或二进制小数点"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Shift Arithmetic 模块可以移动输入信号中的数位和/或二进制小数点。 例如，将 sfix(8) 数据类型的输入信号中的二进制小数点向右和向左移动两位，将得到以下小数值。 此模块对有符号数字执行算术移位。因此，模块为每一次移位回收最高有效位。将 sfix(8) 数据类型的输入信号中的数位向右和向左移动两位，将得到以下小数值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "要对其执行运算的数 标量 | 向量 | 数组"),
    ("s", "input", "要移位的位数 标量"),
    ("Port_1", "output", "运算结果 标量 | 向量 | 数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Bits to shift: Source", "二进制位移位数:源", "要移位的位的源", "choice", "Dialog"),
    ("Bits to shift: Direction", "二进制位移位数:方向", "移位的方向", "choice", "Bidirectional"),
    ("Bits to shift: Number", "二进制位移位数:数量", "二进制位移位数", "value", "8"),
    ("Binary points to shift: Number", "二进制小数点移位数:数量", "二进制小数点移位的位数", "value", "0"),
    ("Diagnostic for out of range shift value", "超范围移位值的诊断", "诊断操作", "choice", "None"),
    ("Check for out-of-range 'Bits to shift' in generated code", "检查生成代码中是否有超出范围的 '二进制位移位数'", "检查生成代码中是否有超出范围的二进制位移位数", "toggle", "off"),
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
    # 二进制位移位数:源：选择量，按文档取值分支
    _v = _get(values, "Bits to shift: Source")
    if _v is None:
        parts.append("要移位的位的源 = 对话框")
    elif _same(_v, "Dialog"):
        parts.append("要移位的位的源 = 对话框")
    elif _same(_v, "Input port"):
        parts.append("要移位的位的源 = 输入端口")
    else:
        parts.append("要移位的位的源 = " + _one(_v))
    # 二进制位移位数:方向：选择量，按文档取值分支
    _v = _get(values, "Bits to shift: Direction")
    if _v is None:
        parts.append("移位的方向 = 双向")
    elif _same(_v, "Bidirectional"):
        parts.append("移位的方向 = 双向")
    elif _same(_v, "Left"):
        parts.append("移位的方向 = 左侧")
    elif _same(_v, "Right"):
        parts.append("移位的方向 = 右侧")
    else:
        parts.append("移位的方向 = " + _one(_v))
    # 二进制位移位数:数量：要填值或数据，取实例值或占位符
    _v = _get(values, "Bits to shift: Number")
    if _v in (None, ''):
        parts.append("二进制位移位数 = 8")
    else:
        parts.append("二进制位移位数 = " + _one(_v))
    # 二进制小数点移位数:数量：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary points to shift: Number")
    if _v in (None, ''):
        parts.append("二进制小数点移位的位数 = 0")
    else:
        parts.append("二进制小数点移位的位数 = " + _one(_v))
    # 超范围移位值的诊断：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for out of range shift value")
    if _v is None:
        parts.append("诊断操作 = 无")
    elif _same(_v, "None"):
        parts.append("诊断操作 = 无")
    elif _same(_v, "Warning"):
        parts.append("诊断操作 = 警告")
    elif _same(_v, "Error"):
        parts.append("诊断操作 = 错误")
    else:
        parts.append("诊断操作 = " + _one(_v))
    # 检查生成代码中是否有超出范围的 '二进制位移位数'：开关量，if/else 分支
    _v = _get(values, "Check for out-of-range 'Bits to shift' in generated code")
    if _v is None:
        parts.append("检查生成代码中是否有超出范围的二进制位移位数 = 关")
    elif _on(_v):
        parts.append("检查生成代码中是否有超出范围的二进制位移位数 = 开")
    else:
        parts.append("检查生成代码中是否有超出范围的二进制位移位数 = 关")

