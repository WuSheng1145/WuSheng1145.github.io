# Tororo & Hijiki model assets

Place the official runtime folders from the Live2D sample archive here:

```
assets/live2d/
  tororo/
    runtime/
      tororo.model3.json
      tororo.moc3
      tororo.physics3.json
      tororo.pose3.json
      tororo.cdi3.json
      tororo.2048/texture_00.png
      motion/*.motion3.json
  hijiki/
    runtime/
      hijiki.model3.json
      hijiki.moc3
      hijiki.physics3.json
      hijiki.pose3.json
      hijiki.cdi3.json
      hijiki.2048/texture_00.png
      motion/*.motion3.json
```

The website loader expects these exact relative paths. The original editor project files (`.cmo3`, `.can3`) are not needed for browser display.

Cubism Core is loaded from Live2D's official web-hosting endpoint; it is not copied into this repository.
