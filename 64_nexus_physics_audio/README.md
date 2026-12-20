# 64 — Nexus 3D 连续碰撞物理与多总线 DSP 混音器

演示 `nexus/physics3d`、`nexus/resources/audio` 与 `nexus/audio/mixer` 的物理触发音效离线渲染闭环：

- **3D 连续碰撞与贴墙滑动（`physics3d.move_and_slide`）**：角色包围盒在对角运动 + 重力下落中精确贴地与沿墙面切向滑行，零穿透触发碰撞事件
- **多目标排序射线检测（`physics3d.raycast_all`）**：按距离从近到远穿透式返回命中墙体、立柱与靶标以及法线方向
- **32 声道分层 DSP 混音器（`mixer.Mixer`）**：为碰撞与命中事件合成冲击与金属共鸣 PCM16 采样，挂载 **RBJ Biquad 低通滤波**、**立体声回声延迟（Delay）**、**Schroeder/Moorer 混响（Reverb）** 与 **前瞻软拐点总线限幅器（Lookahead Soft-Knee Limiter）** 离线渲染 48 kHz 立体声块

## 运行

```sh
make run EXAMPLE=64_nexus_physics_audio
```
