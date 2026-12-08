# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Control Reference/MTPA_Control_Reference.md
"""块描述：MTPA Control Reference（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MTPA Control Reference"
TITLE = "MTPA Control Reference"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Control Reference/MTPA_Control_Reference.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算最大转矩电流比 (MTPA) 和弱磁运行的参考电流"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MTPA Control Reference 模块针对最大转矩电流比 (MTPA) 和弱磁运行计算 d 轴和 q 轴参考电流值。计算得到的参考电流值可为永磁同步电动机 (PMSM) 提供有效输出。 您可以指定参考转矩和反馈机械转速，该模块会输出 MTPA 和弱磁运行的对应 d 轴和 q 轴参考电流值。对于给定的机械转速，除了可能的最高转矩值，该模块还支持小于 PMSM 额定转矩的参考转矩值。 该模块通过求解数学关系来计算参考电流值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("T ref", "input", "参考转矩值 标量"),
    ("⍵ m", "input", "机械转速 标量"),
    ("V dc", "input", "DC 总线电压 标量"),
    ("I d ref", "output", "参考 d 轴电流 标量"),
    ("I q ref", "output", "参考 q 轴电流 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Type of motor", "电机类型", "PMSM 的类型 内置式", "choice", "PMSM"),
    ("Number of pole pairs", "极对数", "可用极对数", "value", "4"),
    ("Stator resistance per phase (Ohm)", "每相定子电阻(欧姆)", "定子相绕组的电阻（欧姆）", "value", "(ohms) 0.36"),
    ("Stator d-axis inductance (H)", "定子 d 轴电感(H)", "d 轴定子绕组电感", "value", "0.2e-3"),
    ("Stator q-axis inductance (H)", "定子 q 轴电感(H)", "q 轴定子绕组电感", "value", "0.4e-3"),
    ("Permanent magnet flux linkage (Wb)", "永磁磁链(Wb)", "永磁体的磁通链", "value", "6.4e-3"),
    ("Max current (A)", "最大电流(A)", "电机的相电流最大限值（安培）", "value", "(amperes) 7.1"),
    ("Vdc input method", "Vdc 输入方法", "Vdc 的输入方法", "choice", "Specify via dialog"),
    ("DC voltage (V)", "DC 电压(V)", "DC 总线电压（伏特）", "value", "(volts) 24"),
    ("Input signal units", "输入信号单位", "模块输入值的单位", "choice", "(PU)"),
    ("Base speed (rpm)", "基转速(rpm)", "电机的基转速", "value", "(rpm) 4107"),
    ("Base current (A)", "基电流(A)", "标幺转换的基电流（安培）", "value", "(amperes) 19.3"),
    ("Base torque (Nm)", "基转矩(Nm)", "标幺转换的基转矩", "value", "(Nm) 0.74112"),
    ("Base voltage (V)", "基电压(V)", "标幺转换的基电压（伏特）", "value", "(volts) 24/sqrt(3)"),
    ("Prioritise execution time", "优先执行时间", "缩减计算量以减少算法执行时间", "toggle", "on"),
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
    # 电机类型：选择量，按文档取值分支
    _v = _get(values, "Type of motor")
    if _v is None:
        parts.append("PMSM 的类型 内置式 = PMSM")
    elif _same(_v, "PMSM"):
        parts.append("PMSM 的类型 内置式 = PMSM")
    elif _same(_v, "Surface PMSM"):
        parts.append("PMSM 的类型 内置式 = 表贴式 PMSM")
    else:
        parts.append("PMSM 的类型 内置式 = " + _one(_v))
    # 极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("可用极对数 = 4")
    else:
        parts.append("可用极对数 = " + _one(_v))
    # 每相定子电阻(欧姆)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance per phase (Ohm)")
    if _v in (None, ''):
        parts.append("定子相绕组的电阻（欧姆） = 0.36")
    else:
        parts.append("定子相绕组的电阻（欧姆） = " + _one(_v))
    # 定子 d 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("d 轴定子绕组电感 = 0.2e-3")
    else:
        parts.append("d 轴定子绕组电感 = " + _one(_v))
    # 定子 q 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("q 轴定子绕组电感 = 0.4e-3")
    else:
        parts.append("q 轴定子绕组电感 = " + _one(_v))
    # 永磁磁链(Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage (Wb)")
    if _v in (None, ''):
        parts.append("永磁体的磁通链 = 6.4e-3")
    else:
        parts.append("永磁体的磁通链 = " + _one(_v))
    # 最大电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Max current (A)")
    if _v in (None, ''):
        parts.append("电机的相电流最大限值（安培） = 7.1")
    else:
        parts.append("电机的相电流最大限值（安培） = " + _one(_v))
    # Vdc 输入方法：选择量，按文档取值分支
    _v = _get(values, "Vdc input method")
    if _v is None:
        parts.append("Vdc 的输入方法 = 通过对话框指定")
    elif _same(_v, "Specify via dialog"):
        parts.append("Vdc 的输入方法 = 通过对话框指定")
    elif _same(_v, "Input port"):
        parts.append("Vdc 的输入方法 = 输入端口")
    else:
        parts.append("Vdc 的输入方法 = " + _one(_v))
    # DC 电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC voltage (V)")
    if _v in (None, ''):
        parts.append("DC 总线电压（伏特） = 24")
    else:
        parts.append("DC 总线电压（伏特） = " + _one(_v))
    # 输入信号单位：选择量，按文档取值分支
    _v = _get(values, "Input signal units")
    if _v is None:
        parts.append("模块输入值的单位 = 标幺(PU)")
    elif _same(_v, "(PU)"):
        parts.append("模块输入值的单位 = 标幺(PU)")
    elif _same(_v, "SI Units"):
        parts.append("模块输入值的单位 = SI 单位")
    else:
        parts.append("模块输入值的单位 = " + _one(_v))
    # 基转速(rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base speed (rpm)")
    if _v in (None, ''):
        parts.append("电机的基转速 = (rpm) 4107")
    else:
        parts.append("电机的基转速 = " + _one(_v))
    # 基电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("标幺转换的基电流（安培） = 19.3")
    else:
        parts.append("标幺转换的基电流（安培） = " + _one(_v))
    # 基转矩(Nm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base torque (Nm)")
    if _v in (None, ''):
        parts.append("标幺转换的基转矩 = (Nm) 0.74112")
    else:
        parts.append("标幺转换的基转矩 = " + _one(_v))
    # 基电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("标幺转换的基电压（伏特） = 24/sqrt(3)")
    else:
        parts.append("标幺转换的基电压（伏特） = " + _one(_v))
    # 优先执行时间：开关量，if/else 分支
    _v = _get(values, "Prioritise execution time")
    if _v is None:
        parts.append("缩减计算量以减少算法执行时间 = 开")
    elif _on(_v):
        parts.append("缩减计算量以减少算法执行时间 = 开")
    else:
        parts.append("缩减计算量以减少算法执行时间 = 关")

