# SVF / AJE 速查

## SVF for SRAM

- 用于把位流下载到配置 RAM
- 常用于调试阶段
- 可选 `Generate AJE File`

## SVF for SPI

- 用于把位流烧写到 Flash
- 关注 `Flash Vendor`、`Flash Name`、`Start Address`
- 可组合 `Golden Lock`、`bg_mode`、`rf_mode`、`Verify`

## AJE

- GUI：勾选 `Generate AJE File`
- CLI：`svf2aje.exe -svffile V.svf -ajefile file.aje`
- 默认生成压缩版本
- 非压缩版本追加 `-full`

## Speed

- 范围：`200kHz ~ 16MHz`
- 推荐默认：`1MHz`
