# Shizuku

页面只启用一个 Shizuku。入口位于 `_includes/footer/custom.html`，由
`assets/js/shizuku.js` 控制显隐和重试。运行库、模型、动作和语音都从本站加载。
原有的 Tororo 和 Hijiki 目录保留在 Git 中，已从 Jekyll 输出排除。

- `widget.html` 和 `widget.js` 在同源子页面内初始化模型，避免给博客正文绑定触摸事件。
- 收起或页面切入后台会停止音频并销毁子页面。重新显示时创建一个新实例。
  浏览器允许本地存储时会记住收起偏好。
- 运行库加载模型、纹理和动作后，取样检查实际绘制出的画面。画面全透明、WebGL
  上下文丢失或加载超时时，可以点“重试”单独重载组件。
- `shizuku/live2d.json` 中的路径相对于该文件。不同分组共享的动作和语音使用同一份资源。
  本地预览请使用 HTTP 服务。

模型和运行库来源见 [运行库说明](runtime/README.md)。
