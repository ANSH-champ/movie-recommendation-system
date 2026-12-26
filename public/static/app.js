const input = document.querySelector('.search input');
const list = document.querySelector('#choices');

function enableSearch() {
  let active = -1;
  let timer;
  let request;

  function close() {
    clearTimeout(timer);
    request?.abort();
    list.hidden = true;
    active = -1;
    input.setAttribute('aria-expanded', 'false');
    input.removeAttribute('aria-activedescendant');
  }

  async function suggest() {
    request = new AbortController();
    try {
      const response = await fetch('/suggest?q=' + encodeURIComponent(input.value.trim()),
        { signal: request.signal });
      if (!response.ok) return;
      const movies = await response.json();
      list.replaceChildren();
      for (const movie of movies) {
        const option = document.createElement('a');
        option.href = '/movie/' + movie.id;
        option.id = 'choice-' + movie.id;
        option.setAttribute('role', 'option');
        option.tabIndex = -1;
        if (movie.imdb) {
          const poster = new Image();
          poster.alt = '';
          poster.referrerPolicy = 'no-referrer';
          poster.src = 'https://images.metahub.space/poster/medium/tt' + movie.imdb + '/img';
          option.append(poster);
        }
        const year = document.createElement('span');
        year.textContent = movie.year;
        option.append(movie.title, year);
        list.append(option);
      }
      if (!movies.length) list.textContent = 'No matches. Try another title.';
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
    } catch (error) {
      // The regular search form still works if autocomplete is unavailable.
      if (error.name !== 'AbortError') close();
    }
  }

  function schedule() {
    close();
    if (input.value.trim()) timer = setTimeout(suggest, 170);
  }
  input.addEventListener('input', schedule);
  input.addEventListener('focus', schedule);
  input.addEventListener('keydown', event => {
    if (event.key === 'Escape' || event.key === 'Tab') close();
    if (list.hidden || !list.children.length) return;
    if (event.key === 'Enter' && active >= 0) {
      event.preventDefault();
      list.children[active].click();
    }
    if (['ArrowDown', 'ArrowUp'].includes(event.key)) {
      event.preventDefault();
      const count = list.children.length;
      active = event.key === 'ArrowDown' ? (active + 1) % count : active <= 0 ? count - 1 : active - 1;
      for (const option of list.children) {
        option.setAttribute('aria-selected', option === list.children[active]);
      }
      input.setAttribute('aria-activedescendant', list.children[active].id);
      list.children[active].scrollIntoView({ block: 'nearest' });
    }
  });
  document.addEventListener('click', event => {
    if (!input.form.contains(event.target)) close();
  });
  window.addEventListener('pagehide', close);
}
if (input) enableSearch();

document.querySelector('.filter select')?.addEventListener('change', event => {
  event.target.form.requestSubmit();
});

for (const section of document.querySelectorAll('.shelf')) {
  const rail = section.querySelector('.rail');
  const prev = section.querySelector('.prev');
  const next = section.querySelector('.next');

  function refresh() {
    prev.disabled = rail.scrollLeft < 2;
    next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 2;
  }
  function slide(direction) {
    rail.scrollBy({ left: direction * (rail.clientWidth + parseFloat(getComputedStyle(rail).columnGap)) });
  }
  prev.onclick = () => slide(-1);
  next.onclick = () => slide(1);
  rail.addEventListener('scroll', refresh);
  new ResizeObserver(refresh).observe(rail);
}

const key = 'eigalens.watchlist';
const saved = document.querySelector('#saved');
const notice = document.querySelector('#notice');
let timeout;

function announce(message) {
  clearTimeout(timeout);
  notice.textContent = message;
  timeout = setTimeout(() => { notice.textContent = ''; }, 2500);
}

function getIds() {
  try {
    // Keep bookmarks from before the rename until the next watchlist edit.
    const ids = JSON.parse(localStorage.getItem(key)
      ?? localStorage.getItem('flickfinder.watchlist')
      ?? localStorage.getItem('cinematch.watchlist'));
    if (Array.isArray(ids)) return ids.filter(Number.isInteger);
  } catch {
    announce('Browser storage unavailable.');
  }
  return [];
}

function update(ids) {
  const count = document.querySelector('#saved-count');
  count.hidden = !ids.length;
  count.textContent = ids.length;
  for (const button of document.querySelectorAll('[data-save]')) {
    const selected = ids.includes(Number(button.dataset.save));
    button.setAttribute('aria-pressed', selected);
    button.title = selected ? 'Remove from watchlist' : 'Add to watchlist';
    if (button.querySelector('span')) button.querySelector('span').textContent = selected ? 'Saved' : 'Watchlist';
  }
  if (saved) document.querySelector('.empty').hidden = !!saved.childElementCount;
}

async function sync() {
  const ids = getIds();
  if (saved) {
    try {
      const response = await fetch('/watchlist/cards', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(ids)
      });
      if (!response.ok) throw new Error();
      saved.innerHTML = await response.text();
    } catch {
      saved.textContent = 'Could not load your watchlist. Refresh to try again.';
      return;
    }
  }
  update(ids);
}

document.addEventListener('click', event => {
  const button = event.target.closest('[data-save]');
  if (!button) return;
  const id = Number(button.dataset.save);
  const ids = getIds();
  const removing = ids.includes(id);
  const next = removing ? ids.filter(i => i !== id) : [id, ...ids];
  try {
    localStorage.setItem(key, JSON.stringify(next));
  } catch {
    announce('Could not save. Check browser storage.');
    return;
  }
  if (saved && removing) button.closest('article').remove();
  update(next);
  announce(removing ? 'Removed from watchlist' : 'Added to watchlist');
});

document.addEventListener('error', event => {
  if (event.target instanceof HTMLImageElement) event.target.hidden = true;
}, true);
window.addEventListener('pageshow', sync);
window.addEventListener('storage', sync);
