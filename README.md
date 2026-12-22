# Microduck Assembly Studio

面向初学者的七步机械模块拼装练习。下载后用现代浏览器打开 index.html，或者在项目目录运行 `python3 -m http.server 8080` 并访问 http://localhost:8080/ 。

## 练习方法

1. 拖动分离的模块到青色轮廓上，松手吸附。左右以机器人自身为准。
2. 拖动空白区域旋转，滚轮缩放。找不到模块时使用「复位视角」。
3. 「演示这一步」短暂展示安装结果，不计入进度。可撤销、重新练习。浏览器允许本地存储时自动保存。
4. 无网络或无 WebGL 时点击「二维练习」。两个模式独立保存进度。

## 范围

三维使用固定姿态和屏幕平面拖拽，靠近目标后自动修正深度。二维使用简化示意图，最后一步为胸前盖示意。课程用于学习模块位置，未验证实物装配顺序，不包含碰撞检测、螺丝、接线或舵机校准。

## 来源

- 运行时从 [fanhao375 的接线图](https://fanhao375.github.io/microduck-replica/wiring3d/) 加载 duck-mech.glb 和 duck.json。[来源说明](https://github.com/fanhao375/microduck-replica/tree/main/docs/wiring3d) 标注机械模型来自 Pollen Robotics Microduck（Apache-2.0）。保留仿真模型中的舵机和电路板占位件。
- Three.js r174（MIT）及其加载器通过 jsDelivr 加载。外部资源不可用时请使用二维练习。
