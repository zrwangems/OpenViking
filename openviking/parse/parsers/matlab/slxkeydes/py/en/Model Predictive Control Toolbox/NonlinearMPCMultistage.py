# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Model Predictive Control Toolbox/Multistage_Nonlinear_MPC.md
"""块描述：NonlinearMPCMultistage（Model Predictive Control Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NonlinearMPCMultistage"
TITLE = "Multistage Nonlinear MPC"
TOOLBOX = "Model Predictive Control Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Model Predictive Control Toolbox/Multistage_Nonlinear_MPC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Simulate multistage nonlinear model predictive controllers"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Multistage Nonlinear MPC Controller block simulates a multistage nonlinear model predictive controller."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "input vector"),
    ("last_mv", "input", "Control signals used in the plant at the previous control interval vector"),
    ("md", "input", "input row vector | matrix"),
    ("state.param", "input", "Optional parameters vector"),
    ("stage.param", "input", "Optional parameters vector"),
    ("mv.min", "input", "Minimum manipulated variable constraints vector | matrix"),
    ("mv.max", "input", "Maximum manipulated variable constraints vector | matrix"),
    ("dmv.min", "input", "Minimum manipulated variable rate constraints vector | matrix"),
    ("dmv.max", "input", "Maximum manipulated variable rate constraints vector | matrix"),
    ("x.min", "input", "Minimum state constraints vector | matrix"),
    ("x.max", "input", "Maximum state constraints vector | matrix"),
    ("x.terminal", "input", "Terminal state vector"),
    ("z0", "input", "Initial guesses for the decision variables vector vector"),
    ("mv", "output", "Optimal manipulated variable control action column vector"),
    ("cost", "output", "Objective function cost nonnegative scalar"),
    ("slack", "output", "Stacked slack variables vector nonnegative vector"),
    ("nlp.status", "output", "Optimization status scalar"),
    ("mv.seq", "output", "Optimal manipulated variable sequence matrix"),
    ("x.seq", "output", "Optimal prediction model state sequence matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Multistage Nonlinear MPC Controller", "Multistage Nonlinear MPC Controller", "Controller object nlmpcMultistage object name", "value", None),
    ("Use prediction model sample time", "Use prediction model sample time", "Flag for using the prediction model sample time", "toggle", "on"),
    ("Make block run at a different sample time", "Make block run at a different sample time", "Controller sample time positive finite", "value", None),
    ("Use MEX to speed up simulation", "Use MEX to speed up simulation", "Flag for simulating controller use MEX function", "toggle", "off"),
    ("Specify MEX function name", "Specify MEX function name", "Controller MEX function name string", "value", None),
    ("Measured disturbances", "Measured disturbances", "Add measured disturbance input port", "toggle", "off"),
    ("StateFcn parameter", "StateFcn parameter", "Add state function parameters input port", "toggle", "off"),
    ("Stacked stage parameters", "Stacked stage parameters", "Add stage functions parameter input port", "toggle", "off"),
    ("Optimal cost", "Optimal cost", "Add optimal cost output port", "toggle", "off"),
    ("Optimal control sequence", "Optimal control sequence", "Add optimal control sequence output port", "toggle", "off"),
    ("Optimal state sequence", "Optimal state sequence", "Add optimal state sequence output port", "toggle", "off"),
    ("Slack variable", "Slack variable", "Add slack variable output port", "toggle", "off"),
    ("Optimization status", "Optimization status", "Add optimization status output port", "toggle", "off"),
    ("Lower MV limits", "Lower MV limits", "Add minimum MV constraint input port", "toggle", "off"),
    ("Upper MV limits", "Upper MV limits", "Add maximum MV constraint input port", "toggle", "off"),
    ("Lower MVRate limits", "Lower MVRate limits", "Add minimum MV rate constraint input port", "toggle", "off"),
    ("Upper MVRate limits", "Upper MVRate limits", "Add maximum MV rate constraint input port", "toggle", "off"),
    ("Lower state limits", "Lower state limits", "Add minimum state constraint input port", "toggle", "off"),
    ("Upper state limits", "Upper state limits", "Add maximum state constraint input port", "toggle", "off"),
    ("Terminal state", "Terminal state", "Terminal State", "toggle", "off"),
    ("Initial guess", "Initial guess", "Add initial guess input port", "toggle", "off"),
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
    # Multistage Nonlinear MPC Controller：要填值或数据，取实例值或占位符
    _v = _get(values, "Multistage Nonlinear MPC Controller")
    if _v not in (None, ''):
        parts.append("Controller object nlmpcMultistage object name = " + _one(_v))
    # Use prediction model sample time：开关量，if/else 分支
    _v = _get(values, "Use prediction model sample time")
    if _v is None:
        parts.append("Flag for using the prediction model sample time = on")
    elif _on(_v):
        parts.append("Flag for using the prediction model sample time = on")
    else:
        parts.append("Flag for using the prediction model sample time = off")
    # Make block run at a different sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Make block run at a different sample time")
    if _v not in (None, ''):
        parts.append("Controller sample time positive finite = " + _one(_v))
    # Use MEX to speed up simulation：开关量，if/else 分支
    _v = _get(values, "Use MEX to speed up simulation")
    if _v is None:
        parts.append("Flag for simulating controller use MEX function = off")
    elif _on(_v):
        parts.append("Flag for simulating controller use MEX function = on")
    else:
        parts.append("Flag for simulating controller use MEX function = off")
    # Specify MEX function name：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify MEX function name")
    if _v not in (None, ''):
        parts.append("Controller MEX function name string = " + _one(_v))
    # Measured disturbances：开关量，if/else 分支
    _v = _get(values, "Measured disturbances")
    if _v is None:
        parts.append("Add measured disturbance input port = off")
    elif _on(_v):
        parts.append("Add measured disturbance input port = on")
    else:
        parts.append("Add measured disturbance input port = off")
    # StateFcn parameter：开关量，if/else 分支
    _v = _get(values, "StateFcn parameter")
    if _v is None:
        parts.append("Add state function parameters input port = off")
    elif _on(_v):
        parts.append("Add state function parameters input port = on")
    else:
        parts.append("Add state function parameters input port = off")
    # Stacked stage parameters：开关量，if/else 分支
    _v = _get(values, "Stacked stage parameters")
    if _v is None:
        parts.append("Add stage functions parameter input port = off")
    elif _on(_v):
        parts.append("Add stage functions parameter input port = on")
    else:
        parts.append("Add stage functions parameter input port = off")
    # Optimal cost：开关量，if/else 分支
    _v = _get(values, "Optimal cost")
    if _v is None:
        parts.append("Add optimal cost output port = off")
    elif _on(_v):
        parts.append("Add optimal cost output port = on")
    else:
        parts.append("Add optimal cost output port = off")
    # Optimal control sequence：开关量，if/else 分支
    _v = _get(values, "Optimal control sequence")
    if _v is None:
        parts.append("Add optimal control sequence output port = off")
    elif _on(_v):
        parts.append("Add optimal control sequence output port = on")
    else:
        parts.append("Add optimal control sequence output port = off")
    # Optimal state sequence：开关量，if/else 分支
    _v = _get(values, "Optimal state sequence")
    if _v is None:
        parts.append("Add optimal state sequence output port = off")
    elif _on(_v):
        parts.append("Add optimal state sequence output port = on")
    else:
        parts.append("Add optimal state sequence output port = off")
    # Slack variable：开关量，if/else 分支
    _v = _get(values, "Slack variable")
    if _v is None:
        parts.append("Add slack variable output port = off")
    elif _on(_v):
        parts.append("Add slack variable output port = on")
    else:
        parts.append("Add slack variable output port = off")
    # Optimization status：开关量，if/else 分支
    _v = _get(values, "Optimization status")
    if _v is None:
        parts.append("Add optimization status output port = off")
    elif _on(_v):
        parts.append("Add optimization status output port = on")
    else:
        parts.append("Add optimization status output port = off")
    # Lower MV limits：开关量，if/else 分支
    _v = _get(values, "Lower MV limits")
    if _v is None:
        parts.append("Add minimum MV constraint input port = off")
    elif _on(_v):
        parts.append("Add minimum MV constraint input port = on")
    else:
        parts.append("Add minimum MV constraint input port = off")
    # Upper MV limits：开关量，if/else 分支
    _v = _get(values, "Upper MV limits")
    if _v is None:
        parts.append("Add maximum MV constraint input port = off")
    elif _on(_v):
        parts.append("Add maximum MV constraint input port = on")
    else:
        parts.append("Add maximum MV constraint input port = off")
    # Lower MVRate limits：开关量，if/else 分支
    _v = _get(values, "Lower MVRate limits")
    if _v is None:
        parts.append("Add minimum MV rate constraint input port = off")
    elif _on(_v):
        parts.append("Add minimum MV rate constraint input port = on")
    else:
        parts.append("Add minimum MV rate constraint input port = off")
    # Upper MVRate limits：开关量，if/else 分支
    _v = _get(values, "Upper MVRate limits")
    if _v is None:
        parts.append("Add maximum MV rate constraint input port = off")
    elif _on(_v):
        parts.append("Add maximum MV rate constraint input port = on")
    else:
        parts.append("Add maximum MV rate constraint input port = off")
    # Lower state limits：开关量，if/else 分支
    _v = _get(values, "Lower state limits")
    if _v is None:
        parts.append("Add minimum state constraint input port = off")
    elif _on(_v):
        parts.append("Add minimum state constraint input port = on")
    else:
        parts.append("Add minimum state constraint input port = off")
    # Upper state limits：开关量，if/else 分支
    _v = _get(values, "Upper state limits")
    if _v is None:
        parts.append("Add maximum state constraint input port = off")
    elif _on(_v):
        parts.append("Add maximum state constraint input port = on")
    else:
        parts.append("Add maximum state constraint input port = off")
    # Terminal state：开关量，if/else 分支
    _v = _get(values, "Terminal state")
    if _v is None:
        parts.append("Terminal State = off")
    elif _on(_v):
        parts.append("Terminal State = on")
    else:
        parts.append("Terminal State = off")
    # Initial guess：开关量，if/else 分支
    _v = _get(values, "Initial guess")
    if _v is None:
        parts.append("Add initial guess input port = off")
    elif _on(_v):
        parts.append("Add initial guess input port = on")
    else:
        parts.append("Add initial guess input port = off")

