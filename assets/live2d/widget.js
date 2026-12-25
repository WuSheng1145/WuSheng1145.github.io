(() => {
  'use strict';
  const host = window.frameElement;
  const widget = window.L2Dwidget;
  let disposed = false;

  function fail() {
    if (host && !disposed) host.dispatchEvent(new Event('shizuku:error'));
  }

  if (!widget || typeof widget.init !== 'function') return fail();
  if (host) host.addEventListener('shizuku:dispose', () => {
    disposed = true;
    const model = widget.live2DMgr?.getModel(0);
    if (model?._shizukuStopAudio) model._shizukuStopAudio();
    const canvas = document.querySelector('canvas');
    const gl = canvas && (canvas.getContext('webgl2') || canvas.getContext('webgl'));
    if (gl && !gl.isContextLost()) gl.getExtension('WEBGL_lose_context')?.loseContext();
  }, { once: true });

  window.addEventListener('shizuku:load-error', fail);
  widget.on('create-canvas', canvas => {
    canvas.addEventListener('webglcontextlost', fail, { once: true });
    queueMicrotask(() => {
      if (!canvas.getContext('webgl2') && !canvas.getContext('webgl')) fail();
    });
  });

  // A valid GL context can still draw a fully transparent frame. Inspect a
  // small copy of an actual draw before enabling the widget's hit targets.
  window.addEventListener('shizuku:model-ready', () => {
    const canvas = document.getElementById('shizuku-live2d-canvas');
    if (!canvas || !canvas.clientWidth || !canvas.clientHeight) return fail();
    const sample = document.createElement('canvas');
    sample.width = 16;
    sample.height = 32;
    const ctx = sample.getContext('2d');
    let attempts = 0;
    function check() {
      if (disposed) return;
      widget.captureFrame(src => {
        const image = new Image();
        image.onerror = fail;
        image.onload = () => {
          if (disposed) return;
          ctx.drawImage(image, 0, 0, 16, 32);
          const pixels = ctx.getImageData(0, 0, 16, 32).data;
          if (pixels.some((value, index) => index % 4 === 3 && value > 32)) {
            if (host) host.dispatchEvent(new Event('shizuku:ready'));
          } else if (++attempts < 5) setTimeout(check, 120);
          else fail();
        };
        image.src = src;
      });
    }
    check();
  }, { once: true });

  widget.init({
    name: { div: 'shizuku-live2d-widget', canvas: 'shizuku-live2d-canvas' },
    model: { jsonPath: 'shizuku/live2d.json', scale: 0.9, hHeadPos: 0.5, vHeadPos: 0.618 },
    display: { superSample: 2, width: 170, height: 340, position: 'right', hOffset: 0, vOffset: 0 },
    mobile: { show: true, scale: 0.9, motion: true },
    react: { opacity: 1 },
    dialog: {
      enable: true,
      script: {
        'every idle 10s': '欢迎来到这里。今天也要把问题想清楚呀。',
        'tap body': '诶？是在叫我吗？',
        'tap face': '被发现啦……请多指教！'
      }
    }
  });
})();
