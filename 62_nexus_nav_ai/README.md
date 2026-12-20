# 62 — Nexus 3D NavMesh 寻路、ORCA 人群避障与行为树 AI

演示 `nexus/navigation` 与 `nexus/ai/bt` 的完整游戏 AI 决策与运动控制闭环：

- **3D 坡度过滤导航网格（`build_navmesh`）**：自动过滤不可行走的陡坡几何体，构建带区域权重（石板走廊 vs 高代价泥沼区）的可行走三角网格拓扑与 CSR 空间加速网格
- **A* + 3D Funnel 拉绳平滑寻路（`find_path`）**：对比普通低代价路径与高泥沼惩罚下的绕行路径
- **ORCA / RVO2 多智能体双向避障（`CrowdSolver3D`）**：对向穿过走廊的多名智能体在线性规划速度障碍约束下零碰撞交汇并抵达各自目标
- **战术行为树（`BehaviorTree` + `Blackboard`）**：按生命值与弹药状态在战术撤退、换弹与追击开火分支间响应式切换

## 运行

```sh
make run EXAMPLE=62_nexus_nav_ai
```
