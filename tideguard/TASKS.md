# 从《玄潮 · 鲎甲卫》拆出三道可复测的摆姿题

每题从原始 Tideguard.blend **单独**开局。先另存副本，确保当前帧未插入关键帧，骨架以“姿态位置”显示。选择 Tideguard 骨架，进入姿态模式。打开骨架数据下的 Limbs 和 Dress 骨骼集合。用 N 面板的“项”输入下表所列的**姿态通道值**，位移可直接键入带 mm 的数值，旋转使用 XYZ 欧拉角。每一题都以零姿态为起点。L 和 R 以角色自己的左右为准。

## A　警戒 / watch

左手带盾抬起，同时将带弯月饰的面甲向上翻 40°。盔体、盔缨与持枪手维持原位。用 04 镜位查看目灯和内层呼吸罩，用 01 镜位观察持盾手。

| 控制骨 | 输入 | 世界空间测点 | 行程 |
|---|---|---|---|
| Hand IK.L | 位置 X −10，Y 9，Z 20 mm | Wavecatcher / boss | 24.104 mm |
| Visor | X 旋转 −40° | Visor assembly | 45.343 mm |

## B　试步 / step

移左脚，同时调整右手长枪。圆盾和右脚保持静止，脚靴和枪各随自身控制骨运动。用 03 镜位看脚跟，再以 01 镜位查看枪身。

| 控制骨 | 输入 | 世界空间测点 | 行程 |
|---|---|---|---|
| Foot IK.L | 位置 X 0，Y −9，Z 16 mm | Boot / anchor.L | 18.358 mm |
| Hand IK.R | 位置 X 14，Y −19，Z 18 mm | Long tide / grip | 29.681 mm |

## C　示意 / signal

将左肩甲单独转动，让红色盔缨改变俯仰，同时挪动右脚。面甲、右肩甲、左脚和两件武器保持原位。先检查 02 视角的肩线和盔缨，再从 03 视角检查右脚。

| 控制骨 | 输入 | 世界空间测点 | 行程 |
|---|---|---|---|
| Pauldron.L | X 旋转 11° | Dorsal shell.L | 5.591 mm |
| Crest | X 旋转 −8° | Crest / pivot | 21.398 mm |
| Foot IK.R | 位置 X 0，Y −14，Z 16 mm | Boot / anchor.R | 21.260 mm |

## 复核与评分

示例以 A 题副本 watch.blend 为准。把副本保存在与原文件相同的目录。在此目录启动命令，B、C 两题替换文件名和最后的英文题号。

```
blender --factory-startup --disable-autoexec -b watch.blend --python-exit-code 1 -P exercise.py -- watch
blender --factory-startup --disable-autoexec -b step.blend --python-exit-code 1 -P exercise.py -- step
blender --factory-startup --disable-autoexec -b signal.blend --python-exit-code 1 -P exercise.py -- signal
```

脚本在内存中分别求出零姿态与参考姿态，逐骨比较通道矩阵，随后逐点比较物体原点的世界坐标，最后恢复输入姿态。POINT 行显示从原位起的位移长度和相对目标的误差，正确副本最后显示 POSE PASS 与题号。手动复测可在两个姿态下读取各对象的 matrix_world.translation，两坐标向量相减后取长度并乘 1000，结果以毫米计。表中距离为原点位移，尖端的行程随杠杆长度变化。

每题单独计 100 分。控制骨及输入轴正确占 30 分，骨骼局部矩阵逐元素误差须小于 0.00008。目标测点到参考位置的误差小于 0.10 mm 占 30 分。其余指定测点位移小于 0.10 mm 占 20 分。最后 20 分在 Blender 中人工复核原生骨架与约束可编辑，切换相机后造型完整，装甲部件随骨架联动。脚本执行前请用原工程完成 README 中的完整性检查。
