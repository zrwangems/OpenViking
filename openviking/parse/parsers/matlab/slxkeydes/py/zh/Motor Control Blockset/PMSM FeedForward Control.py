# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Control Reference/PMSM_FeedForward_Control.md
"""块描述：PMSM FeedForward Control（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PMSM FeedForward Control"
TITLE = "PMSM FeedForward Control"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Control Reference/PMSM_FeedForward_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "解耦 d 轴和 q 轴电流以消除扰动"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PMSM FeedForward Control 模块可解耦 d 轴和 q 轴电流控制，并生成对应的前馈电压增益，以启用永磁同步电机 (PMSM) 的磁场定向控制。 您可以输入 d 轴和 q 轴电流的反馈值以及转子的机械转速。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I d", "input", "D 轴电流 标量"),
    ("I q", "input", "Q 轴电流 标量"),
    ("ω m", "input", "转子的机械转速 标量"),
    ("L d", "input", "D 轴电感 标量"),
    ("L q", "input", "Q 轴电感 标量"),
    ("Flux PM", "input", "永磁磁链 标量"),
    ("V sat", "input", "输出电压饱和界限 标量"),
    ("V d FF", "output", "D 轴前馈电压增益 标量"),
    ("V q FF", "output", "Q 轴前馈电压增益 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of pole pairs", "极对数", "电机中可用的极对数", "value", "4"),
    ("Motor parameter input method", "电机参数输入方法", "电机参数的类型 具有集总参数的线性模型", "choice", "Linear model with lumped parameters"),
    ("Vsat input method", "Vsat 输入方法", "Vsat 的输入方法", "choice", "Specify via dialog"),
    ("Output saturation (V)", "输出饱和(V)", "输出值的饱和界限", "value", "24/sqrt(3)"),
    ("D-axis current breakpoint vector (A)", "D 轴电流断点矢量(A)", "D 轴电流查找矢量", "value", "[-40, -20, 0, 20]"),
    ("Q-axis current breakpoint vector (A)", "Q 轴电流断点矢量(A)", "Q 轴电流查找矢量", "value", "[-40, -20, 0, 20, 40]"),
    ("Stator d-axis inductance (H)", "定子 d 轴电感(H)", "D 轴定子绕组电感", "value", "0.2e-3"),
    ("Stator q-axis inductance (H)", "定子 q 轴电感(H)", "Q 轴定子绕组电感", "value", "0.2e-3"),
    ("Permanent magnet flux linkage (Wb)", "永磁磁链(Wb)", "PM 磁链", "value", "6.4e-3"),
    ("D-axis flux linkage LUT, FluxD(id,iq) (Wb)", "D 轴磁链 LUT，FluxD(id,iq) (Wb)", "D 轴磁链查找数据", "value", "[-1.6,-1.6,-1.6,-1.6,-1.6;2.4,2.4,2.4,2.4,2.4;6.4,6.4,6.4,6.4,6.4;10.4,10.4,10.4,10.4,10.4]*1e-3"),
    ("Q-axis flux linkage LUT, FluxQ(id,iq) (Wb)", "Q 轴磁链 LUT，FluxQ(id,iq) (Wb)", "Q 轴磁链查找数据", "value", "[-8,-4,0,4,8;-8,-4,0,4,8;-8,-4,0,4,8;-8,-4,0,4,8]*1e-3"),
    ("Ld LUT, Ld(id,iq) (H)", "Ld LUT，Ld(id,iq) (H)", "D 轴电感查找数据 0.2e-3 * ones(4", "value", "5)"),
    ("Lq LUT, Lq(id,iq) (H)", "Lq LUT，Lq(id,iq) (H)", "Q 轴电感查找数据 0.2e-3 * ones(4", "value", "5)"),
    ("PM flux linkage LUT, FluxPM(id,iq) (Wb)", "PM 磁链 LUT，FluxPM(id,iq) (Wb)", "永磁磁链查找数据 6.4e-3 * ones(4", "value", "5)"),
    ("Input units", "输入单位", "输入值的单位", "choice", "(PU)"),
    ("Base voltage (V)", "基电压(V)", "标称电压限值", "value", "24/sqrt(3)"),
    ("Base current (A)", "基电流(A)", "标称电流限值", "value", "19.3"),
    ("Base speed (rpm)", "基转速(rpm)", "标称转速限值", "value", "4107"),
    ("Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)", "允许在 CodeGen 中使用缩小的电机参数(提升定点数据类型的精度)", "按比例缩放内部参数以匹配标幺值范围", "toggle", "on"),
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
    # 极对数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("电机中可用的极对数 = 4")
    else:
        parts.append("电机中可用的极对数 = " + _one(_v))
    # 电机参数输入方法：选择量，按文档取值分支
    _v = _get(values, "Motor parameter input method")
    if _v is None:
        parts.append("电机参数的类型 具有集总参数的线性模型 = 带 D、Q 磁链 LUT 的非线性模型")
    elif _same(_v, "Linear model with lumped parameters"):
        parts.append("电机参数的类型 具有集总参数的线性模型 = Linear model with lumped parameters")
    elif _same(_v, "Non-linear model with D,Q-flux linkage LUTs"):
        parts.append("电机参数的类型 具有集总参数的线性模型 = Non-linear model with D,Q-flux linkage LUTs")
    elif _same(_v, "Non-linear model with Ld, Lq, and FluxPM LUTs"):
        parts.append("电机参数的类型 具有集总参数的线性模型 = Non-linear model with Ld, Lq, and FluxPM LUTs")
    elif _same(_v, "Input port based Ld, Lq, and FluxPM"):
        parts.append("电机参数的类型 具有集总参数的线性模型 = Input port based Ld, Lq, and FluxPM")
    else:
        parts.append("电机参数的类型 具有集总参数的线性模型 = " + _one(_v))
    # Vsat 输入方法：选择量，按文档取值分支
    _v = _get(values, "Vsat input method")
    if _v is None:
        parts.append("Vsat 的输入方法 = 通过对话框指定")
    elif _same(_v, "Specify via dialog"):
        parts.append("Vsat 的输入方法 = 通过对话框指定")
    elif _same(_v, "Input port"):
        parts.append("Vsat 的输入方法 = 输入端口")
    else:
        parts.append("Vsat 的输入方法 = " + _one(_v))
    # 输出饱和(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation (V)")
    if _v in (None, ''):
        parts.append("输出值的饱和界限 = 24/sqrt(3)")
    else:
        parts.append("输出值的饱和界限 = " + _one(_v))
    # D 轴电流断点矢量(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current breakpoint vector (A)")
    if _v in (None, ''):
        parts.append("D 轴电流查找矢量 = [-40, -20, 0, 20]")
    else:
        parts.append("D 轴电流查找矢量 = " + _one(_v))
    # Q 轴电流断点矢量(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current breakpoint vector (A)")
    if _v in (None, ''):
        parts.append("Q 轴电流查找矢量 = [-40, -20, 0, 20, 40]")
    else:
        parts.append("Q 轴电流查找矢量 = " + _one(_v))
    # 定子 d 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator d-axis inductance (H)")
    if _v in (None, ''):
        parts.append("D 轴定子绕组电感 = 0.2e-3")
    else:
        parts.append("D 轴定子绕组电感 = " + _one(_v))
    # 定子 q 轴电感(H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator q-axis inductance (H)")
    if _v in (None, ''):
        parts.append("Q 轴定子绕组电感 = 0.2e-3")
    else:
        parts.append("Q 轴定子绕组电感 = " + _one(_v))
    # 永磁磁链(Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux linkage (Wb)")
    if _v in (None, ''):
        parts.append("PM 磁链 = 6.4e-3")
    else:
        parts.append("PM 磁链 = " + _one(_v))
    # D 轴磁链 LUT，FluxD(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis flux linkage LUT, FluxD(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("D 轴磁链查找数据 = [-1.6,-1.6,-1.6,-1.6,-1.6;2.4,2.4,2.4,2.4,2.4;6.4,6.4,6.4,6.4,6.4;10.4,10.4,10.4,10.4,10.4]*1e-3")
    else:
        parts.append("D 轴磁链查找数据 = " + _one(_v))
    # Q 轴磁链 LUT，FluxQ(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis flux linkage LUT, FluxQ(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("Q 轴磁链查找数据 = [-8,-4,0,4,8;-8,-4,0,4,8;-8,-4,0,4,8;-8,-4,0,4,8]*1e-3")
    else:
        parts.append("Q 轴磁链查找数据 = " + _one(_v))
    # Ld LUT，Ld(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ld LUT, Ld(id,iq) (H)")
    if _v in (None, ''):
        parts.append("D 轴电感查找数据 0.2e-3 * ones(4 = 5)")
    else:
        parts.append("D 轴电感查找数据 0.2e-3 * ones(4 = " + _one(_v))
    # Lq LUT，Lq(id,iq) (H)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lq LUT, Lq(id,iq) (H)")
    if _v in (None, ''):
        parts.append("Q 轴电感查找数据 0.2e-3 * ones(4 = 5)")
    else:
        parts.append("Q 轴电感查找数据 0.2e-3 * ones(4 = " + _one(_v))
    # PM 磁链 LUT，FluxPM(id,iq) (Wb)：要填值或数据，取实例值或占位符
    _v = _get(values, "PM flux linkage LUT, FluxPM(id,iq) (Wb)")
    if _v in (None, ''):
        parts.append("永磁磁链查找数据 6.4e-3 * ones(4 = 5)")
    else:
        parts.append("永磁磁链查找数据 6.4e-3 * ones(4 = " + _one(_v))
    # 输入单位：选择量，按文档取值分支
    _v = _get(values, "Input units")
    if _v is None:
        parts.append("输入值的单位 = 标幺(PU)")
    elif _same(_v, "(PU)"):
        parts.append("输入值的单位 = 标幺(PU)")
    elif _same(_v, "SI Units"):
        parts.append("输入值的单位 = SI 单位")
    else:
        parts.append("输入值的单位 = " + _one(_v))
    # 基电压(V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("标称电压限值 = 24/sqrt(3)")
    else:
        parts.append("标称电压限值 = " + _one(_v))
    # 基电流(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("标称电流限值 = 19.3")
    else:
        parts.append("标称电流限值 = " + _one(_v))
    # 基转速(rpm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base speed (rpm)")
    if _v in (None, ''):
        parts.append("标称转速限值 = 4107")
    else:
        parts.append("标称转速限值 = " + _one(_v))
    # 允许在 CodeGen 中使用缩小的电机参数(提升定点数据类型的精度)：开关量，if/else 分支
    _v = _get(values, "Allow scaled-down motor parameters with CodeGen (higher precision with Fixed-Point data type)")
    if _v is None:
        parts.append("按比例缩放内部参数以匹配标幺值范围 = 开")
    elif _on(_v):
        parts.append("按比例缩放内部参数以匹配标幺值范围 = 开")
    else:
        parts.append("按比例缩放内部参数以匹配标幺值范围 = 关")

