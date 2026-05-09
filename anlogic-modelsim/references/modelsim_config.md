# ModelSim 配置参考

## 用户固定配置

当用户已明确给出路径时，按以下固定值执行，不再自行覆盖：

- `modelsim.exe`：`D:/work/Modelsim/2020.4/win64/modelsim.exe`
- 安路库根目录：`D:/work/Modelsim/2020.4/anlogic/621`

说明：

- 这是当前环境的权威配置。
- 后续新工程默认直接复用该配置。
- 仅当用户再次明确指定其他路径时，才允许调整。

## 核心原则

### 1. 路径必须以本机探测结果为准

移植工程常见问题不是 RTL 本身，而是以下路径失效：

- 作者机器上的 ModelSim 安装路径
- 作者机器上的安路仿真库路径
- `$TD_SIM_MODEL` 之类的环境变量
- 历史 `compile.f`、`test.do`、`cmd.do` 中写死的绝对路径

因此生成脚本前必须先探测本机，或在用户已确认路径时直接采用固定配置：

- `vsim.exe`
- `modelsim.exe`
- 安路库根目录
- 可用逻辑库名，例如 `common`、`eg4`、`ph1`

优先复用本机已存在的预编译逻辑库。对于当前环境，默认映射 `D:/work/Modelsim/2020.4/anlogic/621` 下全部已知库，并采用统一逻辑库命名格式 `anlogic621<库名>`，例如：

```tcl
vmap anlogic621common D:/work/Modelsim/2020.4/anlogic/621/common
vmap anlogic621dr1    D:/work/Modelsim/2020.4/anlogic/621/dr1
vmap anlogic621ef2    D:/work/Modelsim/2020.4/anlogic/621/ef2
vmap anlogic621ef3    D:/work/Modelsim/2020.4/anlogic/621/ef3
vmap anlogic621ef4    D:/work/Modelsim/2020.4/anlogic/621/ef4
vmap anlogic621eg4    D:/work/Modelsim/2020.4/anlogic/621/eg4
vmap anlogic621ph1    D:/work/Modelsim/2020.4/anlogic/621/ph1
vmap anlogic621ph1p   D:/work/Modelsim/2020.4/anlogic/621/ph1p
vmap anlogic621ph2    D:/work/Modelsim/2020.4/anlogic/621/ph2
vmap anlogic621sf1    D:/work/Modelsim/2020.4/anlogic/621/sf1
vmap anlogic621sf2    D:/work/Modelsim/2020.4/anlogic/621/sf2
```

如需兼容旧工程脚本，可额外补短名映射：

```tcl
vmap common D:/work/Modelsim/2020.4/anlogic/621/common
vmap dr1    D:/work/Modelsim/2020.4/anlogic/621/dr1
vmap ef2    D:/work/Modelsim/2020.4/anlogic/621/ef2
vmap ef3    D:/work/Modelsim/2020.4/anlogic/621/ef3
vmap ef4    D:/work/Modelsim/2020.4/anlogic/621/ef4
vmap eg4    D:/work/Modelsim/2020.4/anlogic/621/eg4
vmap ph1    D:/work/Modelsim/2020.4/anlogic/621/ph1
vmap ph1p   D:/work/Modelsim/2020.4/anlogic/621/ph1p
vmap ph2    D:/work/Modelsim/2020.4/anlogic/621/ph2
vmap sf1    D:/work/Modelsim/2020.4/anlogic/621/sf1
vmap sf2    D:/work/Modelsim/2020.4/anlogic/621/sf2
```

## 推荐 msim 结构

```text
msim/
  tb/
  run.do
  wave.do
  modelsim.ini
    modelsim.local.ini
  work/
  sim_fix_record.md
```

说明：

- `tb/`：保留或桥接 tb 及其依赖数据文件
- `run.do`：主入口，负责编译、加载、波形、运行
- `wave.do`：纯波形配置
- `modelsim.local.ini`：当 `modelsim.ini` 为只读或存在写锁时，作为可写副本供 `vmap/vlog/vsim` 使用
- 不以 `.bat` 作为最终交付入口

## run.do 推荐结构

```tcl
set THIS_DIR [file normalize [file dirname [info script]]]
set ROOT_DIR [file normalize [file join $THIS_DIR ..]]
set MODELSIM_INI_SRC [file normalize "D:/work/Modelsim/2020.4/modelsim.ini"]
set BASE_MODELSIM_INI [file normalize [file join $THIS_DIR modelsim.ini]]
set ACTIVE_MODELSIM_INI [file normalize [file join $THIS_DIR modelsim.local.ini]]
set LIB_ROOT [file normalize "D:/work/Modelsim/2020.4/anlogic/621"]

proc map_lib_pair {logical_name physical_dir} {
    if {[file isdirectory $physical_dir]} {
        vmap -modelsimini $::ACTIVE_MODELSIM_INI $logical_name $physical_dir
    }
}

cd $THIS_DIR

if {![file exists $BASE_MODELSIM_INI]} {
    file copy -force $MODELSIM_INI_SRC $BASE_MODELSIM_INI
}
catch {file attributes $BASE_MODELSIM_INI -readonly 0}

file copy -force $BASE_MODELSIM_INI $ACTIVE_MODELSIM_INI
catch {file attributes $ACTIVE_MODELSIM_INI -readonly 0}

if {![file exists [file join $THIS_DIR work _info]]} {
    vlib [file join $THIS_DIR work]
}

vmap -modelsimini $ACTIVE_MODELSIM_INI work [file join $THIS_DIR work]

map_lib_pair anlogic621common [file join $LIB_ROOT common]
map_lib_pair anlogic621eg4    [file join $LIB_ROOT eg4]
map_lib_pair common           [file join $LIB_ROOT common]
map_lib_pair eg4              [file join $LIB_ROOT eg4]

vlog -modelsimini $ACTIVE_MODELSIM_INI [file join $ROOT_DIR al_ip pll_generate.v]
vlog -modelsimini $ACTIVE_MODELSIM_INI [file join $ROOT_DIR code pll_top.v]
vlog -modelsimini $ACTIVE_MODELSIM_INI [file join $THIS_DIR tb pll_top_tb.v]

vsim -modelsimini $ACTIVE_MODELSIM_INI -L anlogic621common -L anlogic621eg4 -L common -L eg4 work.pll_top_tb
if {[file exists ./wave.do]} {
    do ./wave.do
}
view wave
view structure
view signals
run -all
```

要求：

- `run.do` 中不写 `quit`
- 运行结束后窗口保持打开
- 若用户已有历史波形习惯，优先继承原有信号分组风格

## wave.do 规则

`wave.do` 只放波形内容。

示例：

```tcl
quietly WaveActivateNextPane {} 0
add wave -noupdate -group tb /pll_top_tb/*
add wave -noupdate -group dut /pll_top_tb/u_pll_top_inst/*
add wave -noupdate -group pll /pll_top_tb/u_pll_top_inst/u_pll_generate_inst/*
TreeUpdate [SetDefaultTree]
configure wave -namecolwidth 240
configure wave -valuecolwidth 100
configure wave -timelineunits ns
update
WaveRestoreZoom {0 ps} {22000 ns}
```

## VS Code 终端一行命令

推荐 GUI 启动命令：

```cmd
"D:/work/Modelsim/2020.4/win64/vsim.exe" -do "cd E:/code/demo/project/msim; do run.do"
```

推荐阻塞式启动命令：

```powershell
& "D:/work/Modelsim/2020.4/win64/vsim.exe" -do "cd E:/code/demo/project/msim; do run.do"
```

## 自验证建议

虽然最终交付给用户的是 `run.do + wave.do`，但智能体在构建过程中仍应自行验证：

1. `work` 能否正确生成
2. `tb` 能否正确加载
3. 原语库能否解析
4. 数据文件路径是否可用
5. GUI 启动后波形是否能加载
6. 如果 `modelsim.ini` 为只读，`modelsim.local.ini` 方案是否工作正常

## 常见修复项

### 1. 作者路径失效

现象：

```text
Failed to open design unit file "/ef4/ef4_phy_pll.v"
```

处理：

- 不沿用 `$TD_SIM_MODEL`
- 改为使用本机安路预编译逻辑库映射

### 2. 库映射错用物理路径

现象：

- `Unknown primitive`
- `Error loading design`

处理：

- `-L` 后面必须写逻辑库名，不是目录路径
- 例如：`-L anlogic621common -L anlogic621eg4`

### 3. testbench 数据文件缺失

现象：

- `Failed to open readmem file`
- `Failed to open file`

处理：

- 复制到 `msim/tb/`
- 或修正 tb 相对路径到 `msim/tb/`

### 4. 波形脚本层级失效

现象：

- `do wave.do` 后无信号

处理：

- 依据当前 tb 实例名和层级重写分组路径
- 每个关键模块单独成组
