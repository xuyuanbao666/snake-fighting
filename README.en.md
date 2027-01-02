<h1 align="center">Snake Fighting</h1>

<p align="center">Steer through four themes in Classic mode or share the endless arena with ten AI snakes.</p>

<p align="center">
  <a href="https://github.com/xuyuanbao666/snake-fighting/releases/tag/v2.23.0">Android release</a> &nbsp;·&nbsp; <a href="https://github.com/xuyuanbao666/snake-fighting/actions/runs/52450334699">Emulator run</a> &nbsp;·&nbsp; <a href="https://github.com/xuyuanbao666/snake-fighting/actions/workflows/checks.yml">Checks</a> &nbsp;·&nbsp; <a href="README.md">简体中文</a>
</p>

<p align="center">
  <img src="docs/lobby.webp" width="35%" alt="Classic lobby and difficulty settings"> &nbsp; <img src="docs/playing.webp" width="35%" alt="Live game with virtual joystick, leaderboard and minimap">
</p>

The two frames show the lobby and Classic mode on an Android 14 emulator. Download `app-release.apk` from [v2.23.0](https://github.com/xuyuanbao666/snake-fighting/releases/tag/v2.23.0) for the published Android build. The source branch can include later changes.

## Pick a mode

Drag the floating joystick to steer. Avoid rival bodies and use the pause control in the upper right.

| Mode | Edge behavior | Goal |
| --- | --- | --- |
| Classic | A collision ends the run unless shielded | Choose difficulty in the lobby and chase a high score |
| Endless | Wrap around to the opposite side | Navigate ten computer rivals that rejoin after elimination |

Stars award 10 points and one segment, apples 30 and three, diamonds 50 and five. See the [food configuration](src/utils/constants.ts).

## Development

Use Node.js 22.11 or later and a [React Native Android environment](https://reactnative.dev/docs/set-up-your-environment).

```sh
npm ci
npm run lint
npx tsc --noEmit
npm test -- --runInBand
```

Run `npm start` and `npm run android` in separate terminals. Follow input from [GameCanvas](src/components/GameCanvas.tsx) into the [game loop](src/engine/GameLoop.ts) and [collision rules](src/engine/Collision.ts).
