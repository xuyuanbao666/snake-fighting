# Snake Fighting · 贪吃蛇对战

用浮动摇杆控制小蛇，抢食物、躲开对手，挑战自己的最高分。大厅可切换草地、沙滩、冰雪和太空主题。

<p align="center">
  <img src="docs/lobby.webp" width="31%" alt="经典模式大厅与难度选择">
  <img src="docs/playing.webp" width="31%" alt="开局后的摇杆区域、长度排名及小地图">
</p>

[Android 14 模拟器实录](https://github.com/xuyuanbao666/snake-fighting/actions/runs/52450334699) · 从大厅点击「开始游戏」进入经典模式。

## 怎么玩

1. 选择模式后点击「开始游戏」。按住画面并拖动摇杆改变方向，右上角可以暂停。
2. 吃星星、苹果、钻石分别得 10、30、50 分，蛇身分别增长 1、3、5 节。
3. 避开对手的身体。让对手撞上你的蛇身可以获取增益。无尽模式中，出局的 AI 会重新入场。

| 模式 | 碰到边界 | 对手与目标 |
| --- | --- | --- |
| 经典 | 无护盾时撞墙结束本局 | 在大厅选择难度，尽量存活并得分 |
| 无尽 | 从对侧出现 | 与 10 个 AI 对手同场，挑战最高分 |

## Android 下载

从 [GitHub Releases](https://github.com/xuyuanbao666/snake-fighting/releases/latest) 下载已发布的 Android APK。发布页与开发分支构建记录分开管理。

## 开发环境与检查

使用 Node.js 22.11.0 或更新版本。在仓库根目录安装锁定的依赖并运行检查：

```sh
npm ci
npm run lint
npx tsc --noEmit
npm test -- --runInBand
```

## 本地调试

按 [React Native 环境指南](https://reactnative.dev/docs/set-up-your-environment) 配好 Android SDK 和模拟器，或连接开启 USB 调试的设备。在两个终端分别运行 `npm start` 和 `npm run android`。

游戏循环与摇杆在 [GameCanvas](src/components/GameCanvas.tsx)，[引擎](src/engine/) 负责移动、碰撞和渲染，[食物配置](src/utils/constants.ts) 定义分值与增长量。
