# dsh-debug-loop

通用调试规程：先造对的反馈回路再动手改，造不出最小重现就禁入下一阶段，三次修不好就怀疑架构。触发词：调 bug / 排查 / 报错 / 结果不对。

把 `debug-loop` 技能打包成 DSH bundle：装一次，技能自动注册进你的 DSH 会话。

## 安装

```
dsh plugin install dsh-debug-loop
```

## 包内有什么

- `skills/debug-loop/SKILL.md` — 操作规程正文（中文，带触发词）
- `index.js` — 插件加载时通过 `ctx.skills.register()` 注册技能
- MIT 许可。无遥测、无网络调用。

## 作者

ZZR-rui-997
