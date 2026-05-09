# TD 物理实现高频告警分流手册

## 目录

- [使用方法](#使用方法)
- [place 或 route 直接失败类](#place-或-route-直接失败类)
- [时钟资源与容量类](#时钟资源与容量类)
- [IOCLK 与时钟引脚误用类](#ioclk-与时钟引脚误用类)
- [DPLL GCLK OSC 与约束类](#dpll-gclk-osc-与约束类)
- [严重拥塞与无法收敛类](#严重拥塞与无法收敛类)
- [分流门禁](#分流门禁)

## 使用方法

先做三件事，再决定怎么修：

1. 先确认告警发生在 `opt_place` 还是 `opt_route`
2. 再确认物理实现交付是否仍然成立
   - `route_flow.status`
   - `.opt_route.end.f`
   - `*_pr.db`
3. 最后决定问题是否还留在 place-route skill

原则：

- 告警不等于继续等待
- 告警一旦指向综合入口或 bitgen 下游，就应切换阶段
- 不要拿 bitgen 症状回头稀释 place-route 阶段的失败结论

## place 或 route 直接失败类

- `PHY-8002`
- `PHY-8148`

优先怀疑：

- 存在更具体的前置错误但被总失败码掩盖
- 旧 `gate.db`、旧约束或区域限制被错误复用
- 强制布线、固定实例、region 约束互相冲突

处理归属：

- 默认留在 `anlogic-place-route`
- 若回溯到旧 `gate.db` 或综合入口不一致，回切 `anlogic-synthesis`

## 时钟资源与容量类

- `PHY-8014`
- `PHY-8034`
- `PHY-8058`
- `PHY-8060`
- `PHY-9062`
- `PHY-9017`

优先怀疑：

- 非法时钟源或非法时钟 pin
- 全局/区域时钟资源超限
- PLL 或时钟网络层级超出器件容量

处理顺序：

1. 先统计 PLL、GCLK、LCLK、MLCLK 使用量
2. 再核对器件 family 限制和约束
3. 最后才考虑 route 参数层面的微调

分流建议：

- 时钟规划/约束问题：联动 `anlogic-timing-constraints`
- primitive/family 选型问题：联动 `anlogic-project-creation`

## IOCLK 与时钟引脚误用类

- `PHY-8046`
- `PHY-8047`
- `PHY-8098`
- `PHY-8108`

优先怀疑：

- IO 时钟输入来源不合法
- ADC 引脚定义错误
- 把普通 pin 当成高速时钟入口

不要做的事：

- 不要先在 route 参数上瞎试
- 不要把这类问题留到 bitgen 再解释

处理归属：

- 先作为 place-route 失败拦截
- 需要系统性修约束时联动 `anlogic-timing-constraints`

## DPLL GCLK OSC 与约束类

- `PHY-8071`
- `PHY-8072`
- `PHY-8073`
- `PHY-8074`
- `PHY-8110`
- `PHY-8112`
- `PHY-8113`
- `PHY-8114`
- `PHY-8115`
- `PHY-8116`
- `PHY-8117`
- `PHY-8118`
- `PHY-8127`
- `PHY-8129`
- `PHY-8130`

优先怀疑：

- DPLL / GCLK / OSC 约束与器件限制不匹配
- 时钟关系定义错误
- primitive 选型错误被推迟到物理阶段暴露

处理归属：

- 先作为 place-route 阶段失败处理
- 时钟定义问题联动 `anlogic-timing-constraints`
- primitive 代际问题联动 `anlogic-project-creation`

## 严重拥塞与无法收敛类

- `PHY-8079`
- `PHY-8080`
- `PHY-8122`

优先怀疑：

- 跨区长连线过多
- 大扇出控制或复位缺少缓冲
- region 约束过紧
- route 前 WNS/TNS 已严重恶化

不要做的事：

- 不要只因为可以继续 route 就忽略拥塞门禁
- 不要把严重拥塞问题直接拖到 bitgen

处理归属：

- 留在 `anlogic-place-route`
- 若需要更上游的时钟/分区调整，可回联 `anlogic-synthesis` 或 `anlogic-timing-constraints`

## 分流门禁

### 继续留在 `anlogic-place-route`

满足任一项即可：

- 问题仍处在 `opt_place` 或 `opt_route`
- `route_flow.status`、marker、`*_pr.db` 尚未形成有效交付
- 根因仍是入口数据库、时钟资源、拥塞、hold、异常时序或 DRC

### 切到 `anlogic-create-bitstream`

满足全部条件才切：

- `*_pr.db` 已有效生成
- `.opt_route.end.f` 已闭环
- `route_flow.status` 与关键报告支持放行
- 当前问题已变成 `bitgen`、`.bit`、`.bid`、`.bitgen_param.f`、`setup_debugger`

### 一票否决

出现下面任一项，不允许因为“bitgen 也许还能跑”而放行：

- `.opt_route.error.f`
- `route_flow.status` 明确失败
- `*_pr.db` 缺失或不是本轮产物
- 关键时序/异常报告不可接受且未被明确签收
