# Shizuku Live2D runtime

The browser bundle in this directory is generated from
[xiazeyu/live2d-widget.js](https://github.com/xiazeyu/live2d-widget.js),
pinned to upstream commit
`fa376e2414207e55afa1364cb430cf3553e8539c`.

The reproducible patch is maintained in this repository at
`scripts/build-shizuku-runtime.py`; the build workflow is
`.github/workflows/build-shizuku-runtime.yml`.

The Shizuku model, motions, and voice assets are provided by
[shiyuhuiya/shizuku](https://github.com/shiyuhuiya/shizuku).
The model configuration and interaction grouping are based on that
project's documented modifications.

The upstream live2d-widget.js repository is licensed under GNU Affero
General Public License v3.0 (AGPL-3.0). See the upstream LICENSE and
source repository for the full license terms. This repository publishes
the patch script and build instructions alongside the generated runtime.
