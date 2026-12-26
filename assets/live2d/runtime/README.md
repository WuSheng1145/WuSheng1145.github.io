# Shizuku Live2D runtime

The two browser bundles are based on
[xiazeyu/live2d-widget.js](https://github.com/xiazeyu/live2d-widget.js/tree/fa376e2414207e55afa1364cb430cf3553e8539c).
The Shizuku resources and interaction approach come from
[shiyuhuiya/shizuku](https://github.com/shiyuhuiya/shizuku).

Local changes in `L2Dwidget.0.min.js` retain the upstream model and renderer.
The canvas handles one click per tap. Head taps choose an expression or
a voiced motion, and body taps use the expanded motion set. The motion
groups share a cache of downloaded bytes. Each play creates a fresh motion,
and a shared recent-file list avoids repeats between head and body taps.

The audio player uses preloaded MP3 bytes when available. A voiced motion
starts on the player's first playing event. A rejected or stalled play
falls back to silent motion. Superseded playback is cancelled and its Blob
URL is revoked. Resource failures notify the embedding page.

The integration lives in [widget.js](../widget.js) and
[shizuku.js](../../js/shizuku.js). Keep these changes when updating the
bundles. The runtime's upstream license is [AGPL-3.0](LICENSE).
