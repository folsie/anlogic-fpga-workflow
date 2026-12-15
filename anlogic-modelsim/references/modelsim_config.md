# ModelSim 配置参考

## 路径占位符

- ModelSim 根目录：`<MODELSIM_ROOT>`
- 安路预编译库根目录：`<MODELSIM_LIB_ROOT>`
- 工程根目录：`<PROJECT_ROOT>`

使用前必须把占位符替换为本机实际路径，不要把作者机器路径写入脚本。

## 推荐目录

```text
msim/
  compile.f
  run.do
  wave.do
  modelsim.ini
  work/
```

## `run.do` 基础结构

```tcl
set THIS_DIR [file normalize [file dirname [info script]]]
cd $THIS_DIR

if {[file exists modelsim.ini]} {
    file copy -force modelsim.ini modelsim.local.ini
}

vlib work
vmap work work

# 按工程实际库名添加映射
vmap <LOGICAL_LIB> <MODELSIM_LIB_ROOT>/<PHYSICAL_LIB>

# 按依赖顺序编译
vlog -f compile.f

vsim -voptargs="+acc" -L <LOGICAL_LIB> work.<TB_TOP>
do wave.do
run -all
```

## `wave.do` 基础结构

```tcl
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -noupdate -group tb /<TB_TOP>/*
add wave -noupdate -group dut /<TB_TOP>/<DUT_INSTANCE>/*
TreeUpdate [SetDefaultTree]
configure wave -timelineunits ns
update
```

## 执行示例

```powershell
& "<MODELSIM_ROOT>/win64/vsim.exe" -do "cd <PROJECT_ROOT>/msim; do run.do"
```

## 验证清单

- 逻辑库名称与物理目录匹配；
- 源文件按依赖顺序编译；
- testbench top 能加载；
- `wave.do` 中的层级路径存在；
- pass/fail 判据来自 testbench，而不是仅凭脚本退出码；
- `work/`、transcript 和 `.wlf` 保留给本阶段复核。
