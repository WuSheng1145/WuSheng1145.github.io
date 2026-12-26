// The theme's whitespace tokenizer cannot find words inside a Chinese sentence.
// Reuse its generated store and match literal substrings, including C++ and OI IDs.
(() => {
  'use strict';
  const input = document.getElementById('search');
  const results = document.getElementById('results');
  if (!input || !results) return;

  const normalize = value => String(value || '').normalize('NFKC').toLowerCase();
  const entries = store.map(doc => ({
    doc,
    title: normalize(doc.title),
    labels: normalize([].concat(doc.categories || [], doc.tags || []).join(' ')),
    text: normalize(doc.excerpt)
  }));

  function show() {
    const query = normalize(input.value).trim();
    results.textContent = '';
    if (!query) return;
    const terms = query.split(/\s+/);
    const matches = [];
    for (const entry of entries) {
      let score = 0;
      for (const term of terms) {
        if (entry.title.includes(term)) score += 4;
        else if (entry.labels.includes(term)) score += 2;
        else if (entry.text.includes(term)) score += 1;
        else { score = 0; break; }
      }
      if (score) matches.push({ entry, score });
    }
    matches.sort((a, b) => b.score - a.score);
    const fragment = document.createDocumentFragment();
    const count = document.createElement('p');
    count.className = 'results__found';
    count.textContent = '找到 ' + matches.length + ' 篇文章';
    fragment.append(count);
    for (const { entry } of matches) {
      const { doc } = entry;
      const article = document.createElement('article');
      article.className = 'archive__item';
      const heading = document.createElement('h2');
      heading.className = 'archive__item-title';
      const link = document.createElement('a');
      link.href = doc.url;
      link.textContent = doc.title;
      heading.append(link);
      const excerpt = document.createElement('p');
      excerpt.className = 'archive__item-excerpt';
      const start = Math.max(0, entry.text.indexOf(terms[0]) - 36);
      const text = doc.excerpt || '';
      excerpt.textContent = (start ? '…' : '') + text.slice(start, start + 140) +
        (text.length > start + 140 ? '…' : '');
      article.append(heading, excerpt);
      fragment.append(article);
    }
    results.append(fragment);
  }

  input.addEventListener('input', event => { if (!event.isComposing) show(); });
  input.addEventListener('compositionend', show);
})();
