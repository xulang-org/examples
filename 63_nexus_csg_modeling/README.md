# 63 — Nexus 程序化 3D CSG 布尔建模与 STL / GLB 2.0 导出

演示 `nexus/modeling`、`nexus/formats/stl` 与 `nexus/formats/gltf` 的无头 3D 几何建构与资产管线：

- **BSP 3D CSG 布尔白盒建模（`evaluate_csg_tree`）**：用外墙体（`UNION`）减去内部房间空腔（`SUBTRACT`）与贯穿拱门通道（`SUBTRACT`），自动完成 T-junction 缝合与加权法线重建
- **三平面盒式 UV 投影与 MikkTSpace 切线空间编译（`project_uv_box_all` + `compile_single_mesh`）**
- **工业与游戏标准格式导出**：同时导出 Binary STL 3D 打印网格与带 PBR 材质的二进制 **GLB 2.0** 资产（内置自校验解码器）

## 运行

```sh
make run EXAMPLE=63_nexus_csg_modeling
```
