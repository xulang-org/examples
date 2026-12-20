# 61 — Nexus 游戏引擎 Archetype SoA ECS 与多协程并行调度

演示 `nexus/ecs` 的高性能面向数据架构：

- **Archetype Chunk SoA 布局**：按 256 实体/Chunk 的连续列式数组存储战斗单位（`Transform + Velocity + Bounds + Health + Audio`）与粒子火花（`Transform + Velocity + Particle`）
- **自动无冲突波次调度器（`compile_schedule`）**：基于各系统 `read_mask / write_mask` 自动构建无数据竞争的并行 Stage 波次
- **持久化协程池（`EcsWorkerPool`）**：4 个常驻 Xu 协程在 60 帧仿真循环中零分配并行推进数千实体的运动积分、包围盒更新、3D 空间音频衰减、生命恢复与粒子阻尼衰减

## 运行

```sh
make run EXAMPLE=61_nexus_ecs_parallel
```
