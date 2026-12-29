# 玄潮 · 鲎甲卫

鲎甲卫左腕托着潮花盾，右手执枪。面甲翻起时，弯月、额饰和鳃形颌片沿同一根铰轴上抬，露出固定目灯与五道呼吸栅片。

[下载完整工程 · 11 个文件](https://github.com/3t3rn41/cedar-tideguard-23486/releases/download/v1/23486-tideguard.zip) · [打开说明](tideguard/README.md) · [三道摆姿题](tideguard/TASKS.md) · [素材与授权](tideguard/ORIGIN.md)

![全身与持握](tideguard/views/01.png)

| 盔缨、面甲和肩衬 | 盾心、放射釉瓣和嵌线 |
|:---:|:---:|
| ![面甲](tideguard/views/04.png) | ![圆盾](tideguard/views/05.png) |
| **披风和盾背** | **正交侧视** |
| ![背面](tideguard/views/02.png) | ![侧面](tideguard/views/03.png) |

## 从哪里开始

在 Blender 4.5.18 LTS 中打开 [Tideguard.blend](tideguard/Tideguard.blend)。工程按米制构建，单位比例为 1.0。切到姿态模式，打开骨骼集合 Limbs 和 Dress。先试 Visor 与 Crest，再移动左右手的 IK 控件。工程保留 49 根骨骼、16 个约束和 867 个原生修改器。

| 题目 | 调整目标 | 观察位置 |
|---|---|---|
| 警戒 | 掀起面甲，左手带盾上抬 | 04 镜位看呼吸罩，01 镜位看枪、盾和脚跟 |
| 试步 | 左脚迈步，右手改变长枪位置 | 03 镜位看脚底，01 镜位看枪杆 |
| 示意 | 左肩甲转动，盔缨俯仰，右脚移位 | 02 镜位看肩线，03 镜位看右脚 |

## 解包复验

工程包含角色、灯光、相机和程序材质。每道题从原件另存一份副本。进入解压后的 tideguard 目录运行以下命令核对原件。

```sh
blender --factory-startup --disable-autoexec -b Tideguard.blend --python-exit-code 1 -P verify.py -- 23486
```

[完整性检查](tideguard/verify.py) 读取资源路径、修改器、毛发和控制骨，依次测试七组动作并还原。[摆姿检查](tideguard/exercise.py) 对照局部骨骼矩阵与世界坐标，三题分别保存并重新打开后的结果如下。

```text
NATIVE PASS 23486
POSE PASS watch
POSE PASS step
POSE PASS signal
```

交付前另测了 13 个错误姿态，包含零姿态、单项偏差和多余动作，均被拦截。面甲从 0° 至 42° 每隔 1° 核对一次，共 43 个姿态。固定盔体和盔缨支撑结构的表面相交检查通过，活动面甲与 15,691 根盔缨的分段包围盒在这 43 个姿态都留有至少 5 毫米间隙。
