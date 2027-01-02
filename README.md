<h1 align="center">贪吃蛇对战 · Snake Fighting</h1>

<p align="center">拖动摇杆抢食物，绕开对手的身体。经典模式守住边界，无尽模式与十条 AI 蛇同场竞技。</p>

<p align="center">
  <a href="https://github.com/xuyuanbao666/snake-fighting/releases/tag/v2.23.0">Android 下载</a> &nbsp;·&nbsp; <a href="https://github.com/xuyuanbao666/snake-fighting/actions/runs/52450334699">模拟器运行记录</a> &nbsp;·&nbsp; <a href="https://github.com/xuyuanbao666/snake-fighting/actions/workflows/checks.yml">自动检查</a> &nbsp;·&nbsp; <a href="README.en.md">English</a>
</p>

<p align="center">
  <img src="docs/lobby.webp" width="35%" alt="经典模式大厅与难度选择"> &nbsp; <img src="docs/playing.webp" width="35%" alt="对战中的摇杆、实时排名与小地图">
</p>

上图来自 Android 14 模拟器，左侧是大厅，右侧是经典模式开局。下载 [v2.23.0](https://github.com/xuyuanbao666/snake-fighting/releases/tag/v2.23.0) 中的 `app-release.apk` 可体验已发布版本。当前分支的实现与历史包可能不同。

## 选模式，控制方向

从大厅选择草地、沙滩、冰雪或太空主题，点击「开始游戏」。按住并拖动摇杆转向，右上角可暂停。避免撞上对手的身体，设法让对手撞上你来获得增益。

| 模式 | 靠近边缘时 | 挑战 |
| --- | --- | --- |
| 经典 | 没有护盾时撞墙结束 | 在大厅选难度，尽量多吃食物 |
| 无尽 | 穿过边界从另一侧出现 | 场内有 10 个 AI 对手，出局后会重新加入 |

星星得 10 分、长 1 节，苹果得 30 分、长 3 节，钻石得 50 分、长 5 节。分值与成长量都在 [食物配置](src/utils/constants.ts)。

## 在电脑上调试

使用 Node.js 22.11 或更新版本，按 [React Native 指南](https://reactnative.dev/docs/set-up-your-environment) 配置 Android SDK 和模拟器。以下检查在仓库根目录执行。

```sh
npm ci
npm run lint
npx tsc --noEmit
npm test -- --runInBand
```

在一个终端执行 `npm start`，另一个终端执行 `npm run android`。从 [GameCanvas](src/components/GameCanvas.tsx) 追踪摇杆事件，再看 [游戏循环](src/engine/GameLoop.ts)、[碰撞检测](src/engine/Collision.ts) 和 [电脑对手](src/engine/AISnake.ts)。
