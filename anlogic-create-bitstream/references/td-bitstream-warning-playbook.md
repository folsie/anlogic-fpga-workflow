# TD bitstream 高频告警分流手册

## 目录

- [使用方法](#使用方法)
- [输入文件与权限类](#输入文件与权限类)
- [设备数据库与交付文件类](#设备数据库与交付文件类)
- [顶层 IO PLL 遗留类](#顶层-io-pll-遗留类)
- [RAM ERAM 初始化类](#ram-eram-初始化类)
- [bitgen 参数与 PCIe 配置类](#bitgen-参数与-pcie-配置类)
- [分流门禁](#分流门禁)

## 使用方法

先做三件事，再决定怎么修：

1. 先确认问题发生在 `bitgen` 本体还是 debugger/probe 收尾
2. 再确认 bitstream 交付是否仍然成立
   - `.bitgen.end.f`
   - `.bit`
   - `.bitgen_param.f`
3. 最后决定问题是否还留在 bitstream skill

原则：

- 告警不等于继续等待
- 告警一旦指向 route 上游或下载下游，就应切换阶段
- 不要拿板上症状回头稀释 bitgen 阶段结论

## 输入文件与权限类

- `BIT-8007`
- `BIT-8401`
- `BIT-8404`
- `BIT-8407`
- `BIT-8436`

优先怀疑：

- 路径错误
- 读写权限错误
- 输出目录或日志目录不可写

处理归属：

- 默认留在 `anlogic-create-bitstream`
- 不要先怀疑器件算法或 route 质量

## 设备数据库与交付文件类

- `BIT-8001`
- `BIT-8002`
- `BIT-8003`
- `BIT-8004`
- `BIT-8006`
- `BIT-8008`
- `BIT-8009`
- `BIT-8201`
- `BIT-8202`
- `BIT-8205`
- `BIT-8206`
- `BIT-5207`
- `BIT-5208`
- `BIT-5402`
- `BIT-5403`
- `BIT-5405`
- `BIT-5408`

优先怀疑：

- `*_pr.db` 不是本轮有效 route 结果
- 外部导入文件与当前器件/版本不匹配
- device db 或相关交付文件来源混乱

处理归属：

- 若是本阶段文件组织或版本问题，留在 `anlogic-create-bitstream`
- 若回溯到 route 交付不一致，回切 `anlogic-place-route`

## 顶层 IO PLL 遗留类

- `BIT-8120`
- `BIT-8123`
- `BIT-8204`

本质上通常不是 bitgen 新引入的问题，而是上游漏放行：

- `BIT-8204`：回查顶层设置
- `BIT-8123`：补 IO 位置约束后重跑实现
- `BIT-8120`：PLL 位置或规划非法，回到 place-route / primitive 规划

处理归属：

- 不要在 bitgen 阶段死磕参数
- 优先回切 `anlogic-place-route` 或更上游 skill

## RAM ERAM 初始化类

- `BIT-8114`
- `BIT-8115`
- `BIT-8116`
- `BIT-8118`
- `BIT-8419`
- `BIT-8409`
- `BIT-8410`
- `BIT-8411`
- `BIT-5701`

优先怀疑：

- init/initp 格式错误
- instruct/data RAM 文件大小不匹配
- 数据文件与器件容量不匹配

处理归属：

- 默认留在 `anlogic-create-bitstream`
- 同时核对外部数据文件来源

## bitgen 参数与 PCIe 配置类

- `BIT-8422`
- `BIT-8423`
- `BIT-8426`
- `BIT-8427`
- `BIT-8428`
- `BIT-8429`
- `BIT-8430`
- `BIT-8431`
- `BIT-8432`
- `BIT-8433`
- `BIT-8434`
- `BIT-8435`

优先怀疑：

- `-g` 参数名或值错误
- `-compress`、`-security`、`-cfg_file`、`-dispersed` 使用不当
- 当前器件或版本不支持该模式
- PCIe bit 模式或配置文件不匹配

不要做的事：

- 不要凭历史习惯假设选项已启用
- 不要因为命令行里写过类似参数就忽略当前 run 的真实参数

处理归属：

- 默认留在 `anlogic-create-bitstream`
- 若本质是下载格式选择，再切到 `anlogic-download`

## 分流门禁

### 继续留在 `anlogic-create-bitstream`

满足任一项即可：

- 问题仍处在 bitgen、`setup_debugger`、`export_bitgen_param`
- `.bitgen.end.f`、`.bit`、`.bitgen_param.f` 尚未形成有效交付
- 根因仍是参数、权限、probe/debugger、RAM 初始化或本阶段输入文件

### 切到 `anlogic-download`

满足全部条件才切：

- `.bit` 已有效生成
- `.bitgen.end.f` 已闭环
- `.bitgen_param.f` 与必要交付齐全
- 当前问题已变成 SVF、AJE、Flash/SRAM、BitWriter/ChipLinker 下载

### 切到 `anlogic-debug`

满足全部条件才切：

- bitstream 阶段交付已完整
- 当前问题已变成板级下载、在线调试或板上现象

### 一票否决

出现下面任一项，不允许因为“下载也许还能试”而放行：

- `.bitgen.error.f`
- `.bit` 缺失或不是本轮产物
- `.bitgen_param.f` 缺失
- probe/debugger 是目标能力但收尾产物缺失
