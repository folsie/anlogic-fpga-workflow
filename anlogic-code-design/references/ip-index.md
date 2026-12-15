# TD IP 索引总表

## 用法

当问题是“某器件系列支持哪些 TD IP”“这类接口更像 IP 问题还是普通 RTL 问题”“应该去哪里找可支持 IP 列表”时，先查这份本地索引。

## IP 索引表

| 系列/范围 | 接口或能力 | IP 名称或 IP 组 | 典型用途 | 支持范围 | 查找路径或资料名 |
| --- | --- | --- | --- | --- | --- |
| 全系列通用 | 时钟 | `PLL` / 时钟管理 IP | 时钟生成、分频、倍频 | 依器件系列而定 | TD IP Catalog / 时钟类资料 |
| 全系列通用 | 存储 | `RAM` / FIFO / 存储控制 IP | 缓存、队列、片上存储 | 依器件资源而定 | TD IP Catalog / 存储类资料 |
| 全系列通用 | 接口桥接 | 常见总线或数据搬运 IP | 数据通路适配 | 依器件系列而定 | TD IP Catalog / 接口类资料 |
| 高速接口器件 | DDR | DDR 控制器 / PHY IP | DDR 存储接口 | 仅支持具备相关资源的器件 | TD IP Catalog / DDR 类资料 |
| 高速接口器件 | SerDes | SerDes / 收发器 IP | 高速串行收发 | 仅支持具备 SerDes 资源的器件 | TD IP Catalog / SerDes 类资料 |
| MIPI 相关器件 | MIPI | MIPI 接收/发送相关 IP | MIPI 接口实现 | 依器件硬核或软核能力而定 | TD IP Catalog / MIPI 类资料 |
