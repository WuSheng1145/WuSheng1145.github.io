(() => {
  'use strict';

  async function copy(text) {
    if (navigator.clipboard?.writeText) {
      try {
        await navigator.clipboard.writeText(text);
        return true;
      } catch (_) { /* Try the older API when clipboard access is denied. */ }
    }
    const helper = document.createElement('textarea');
    helper.value = text;
    helper.readOnly = true;
    helper.className = 'clipboard-helper';
    helper.style.cssText = 'position:fixed;top:0;left:-9999px';
    document.body.append(helper);
    try {
      helper.select();
      return document.execCommand('copy');
    } catch (_) {
      return false;
    } finally {
      helper.remove();
    }
  }

  document.querySelectorAll('.page__content pre.highlight > code').forEach(code => {
    const pre = code.parentElement;
    if (pre.querySelector('.clipboard-copy-button')) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'clipboard-copy-button';
    button.innerHTML = '<i class="far fa-fw fa-copy" aria-hidden="true"></i><i class="fas fa-fw fa-check copied" aria-hidden="true"></i>';
    const status = document.createElement('span');
    status.className = 'sr-only';
    status.setAttribute('role', 'status');
    button.append(status);
    let timer;
    function reset() {
      button.title = '复制代码';
      button.setAttribute('aria-label', button.title);
      status.textContent = '';
      button.classList.remove('copied', 'copy-failed');
      button.firstElementChild.className = 'far fa-fw fa-copy';
    }
    reset();
    button.addEventListener('click', async () => {
      clearTimeout(timer);
      reset();
      button.disabled = true;
      const source = code.querySelector('td.code, td.rouge-code') || code;
      const success = await copy(source.innerText);
      button.disabled = false;
      button.focus({ preventScroll: true });
      button.classList.add(success ? 'copied' : 'copy-failed');
      if (!success) button.firstElementChild.className = 'fas fa-fw fa-exclamation';
      button.title = success ? '已复制' : '复制失败，请手动复制';
      status.textContent = button.title;
      timer = setTimeout(reset, 2000);
    });
    pre.prepend(button);
  });
})();
