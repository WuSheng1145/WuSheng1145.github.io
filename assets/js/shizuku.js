(() => {
  'use strict';
  const url = document.currentScript.dataset.widget;
  if (!url || document.getElementById('kanban-toggle')) return;

  const toggle = document.createElement('button');
  toggle.id = 'kanban-toggle';
  toggle.type = 'button';
  toggle.className = 'kanban-toggle';
  document.body.append(toggle);

  const preference = 'shizuku-hidden';
  let hidden = false;
  try { hidden = localStorage.getItem(preference) === 'true'; } catch (_) {}
  let frame;
  let timer;
  let failed = false;

  function label() {
    const action = hidden ? '显示' : failed ? '重试' : '收起';
    toggle.textContent = action;
    toggle.setAttribute('aria-label', failed ? '重试加载看板娘' : action + '看板娘');
    toggle.setAttribute('aria-expanded', String(!!frame));
  }

  // The upstream widget owns its own WebGL loop, DOM listeners and audio.
  // Removing the child document disposes them together, including during loading.
  function unmount() {
    clearTimeout(timer);
    if (!frame) return;
    const previous = frame;
    frame = null;
    previous.dispatchEvent(new Event('shizuku:dispose'));
    previous.remove();
    toggle.removeAttribute('aria-controls');
  }

  function mount() {
    if (hidden || document.hidden || frame || failed) return;
    const child = document.createElement('iframe');
    frame = child;
    child.id = 'shizuku-frame';
    child.title = '看板娘 Shizuku';
    child.src = url;
    child.tabIndex = -1;
    child.width = 170;
    child.height = 340;
    toggle.setAttribute('aria-controls', child.id);

    function fail() {
      if (child !== frame) return;
      failed = true;
      unmount();
      label();
    }
    child.addEventListener('shizuku:ready', () => {
      if (child !== frame) return;
      clearTimeout(timer);
      child.dataset.ready = 'true';
    }, { once: true });
    child.addEventListener('shizuku:error', fail, { once: true });
    child.addEventListener('error', fail, { once: true });
    timer = setTimeout(fail, 45000);
    document.body.append(child);
  }

  function sync() {
    if (hidden || document.hidden) unmount();
    else mount();
    label();
  }

  toggle.addEventListener('click', () => {
    if (failed) failed = false;
    else {
      hidden = !hidden;
      try { localStorage.setItem(preference, String(hidden)); } catch (_) {}
    }
    sync();
  });
  document.addEventListener('visibilitychange', sync);
  window.addEventListener('pagehide', unmount);
  window.addEventListener('pageshow', sync);
  sync();
})();
