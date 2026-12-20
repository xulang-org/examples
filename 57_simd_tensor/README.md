# 57 — 128-bit SIMD 向量与 Tensor 大模型算子

演示 Xu 标准库 `#simd`（ARM64 NEON / x86_64 SSE2 硬件加速与向量值类型）与 `#tensor`（大模型推理及微调核心算子）：

- `#simd`：`F32x4` 融合乘加（FMA）、`U8x16` 饱和加法与块匹配绝对误差和（SAD）、像素级 `psnr_u8` 以及双精度 `dot_f64`
- `#tensor`：`RMSNorm`、`RoPE` 旋转位置编码、因果掩码多头注意力 `mha_sdpa_f32`、`SwiGLU` 门控激活、`Q8_0` 块量化、`LoRA` 低秩适配器增量与 `AdamW` 参数更新步

## 运行

```sh
make run EXAMPLE=57_simd_tensor
```
