const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const finePointer = window.matchMedia('(any-hover: hover) and (any-pointer: fine)');

function enableScenes(hero) {
  const scenes = hero.querySelectorAll('.scene');
  const links = hero.querySelectorAll('.credit');
  const choices = hero.querySelectorAll('.scene-choice');
  const playback = hero.querySelector('.playback');
  const dust = hero.querySelector('.dust');
  const pauseKey = 'eigalens.pauseScenes';
  let current = 0;
  let visible = true;
  let paused = false;
  try {
    paused = localStorage.getItem(pauseKey) === 'true';
  } catch { /* The pause control also works without browser storage. */ }

  function updatePlayback() {
    const busy = hero.querySelector('.search:focus-within, .credit:focus, .credit:hover');
    hero.classList.toggle('still', paused || reducedMotion.matches || document.hidden || !visible || !!busy);
    hero.classList.toggle('paused', paused);
    const label = paused ? 'Resume slideshow' : 'Pause slideshow';
    playback.setAttribute('aria-label', label);
    playback.title = label;
  }

  function show(next) {
    scenes[current].classList.remove('current');
    links[current].hidden = true;
    choices[current].setAttribute('aria-pressed', 'false');
    current = next;
    scenes[current].classList.add('current');
    links[current].hidden = false;
    choices[current].setAttribute('aria-pressed', 'true');
  }

  // The animated progress bar is the clock, so pausing preserves the time left.
  choices.forEach((button, index) => {
    button.addEventListener('click', () => show(index));
    button.addEventListener('animationend', event => {
      if (event.animationName === 'fill-track' && current === index) {
        show((index + 1) % scenes.length);
      }
    });
  });
  playback.addEventListener('click', () => {
    paused = !paused;
    updatePlayback();
    try {
      localStorage.setItem(pauseKey, String(paused));
    } catch { /* Use the current page's setting. */ }
  });
  for (const link of links) {
    link.addEventListener('pointerenter', updatePlayback);
    link.addEventListener('pointerleave', updatePlayback);
  }
  hero.addEventListener('focusin', updatePlayback);
  hero.addEventListener('focusout', () => requestAnimationFrame(updatePlayback));
  document.addEventListener('visibilitychange', updatePlayback);
  reducedMotion.addEventListener('change', updatePlayback);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    updatePlayback();
  }).observe(hero);

  // Independently drifting points of light leave the film artwork untouched.
  for (let i = 0; i < 36; i++) {
    const point = document.createElement('i');
    point.style.left = 34 + Math.random() * 66 + '%';
    point.style.top = 15 + Math.random() * 95 + '%';
    point.style.setProperty('--size', 1 + Math.random() * 2.4 + 'px');
    point.style.setProperty('--duration', 5 + Math.random() * 8 + 's');
    point.style.setProperty('--drift', Math.random() * 96 - 48 + 'px');
    point.style.animationDelay = -Math.random() * 12 + 's';
    dust.append(point);
  }
  updatePlayback();
  hero.querySelector('.scene-controls').hidden = false;
}

const hero = document.querySelector('.hero');
if (hero) enableScenes(hero);

// Adapted from David Haz's React Bits SpotlightCard (see react-bits-license.txt).
// One tracker covers both server-rendered posters and dynamically saved cards.
function enablePosterSpotlight() {
  let active;
  let pointer;
  let frame = 0;
  let last = 0;
  let x, y;

  function clear() {
    active?.classList.remove('lit');
    active = pointer = null;
    cancelAnimationFrame(frame);
    frame = 0;
  }

  function paint(now) {
    frame = 0;
    const target = document.elementFromPoint(pointer.x, pointer.y);
    const light = target?.closest('article')?.querySelector('.spotlight');
    if (!light) {
      active?.classList.remove('lit');
      active = null;
      return;
    }
    const bounds = light.getBoundingClientRect();
    const tx = pointer.x - bounds.left;
    const ty = pointer.y - bounds.top;
    if (active !== light) {
      active?.classList.remove('lit');
      active = light;
      active.classList.add('lit');
      x = tx;
      y = ty;
    }
    const follow = 1 - Math.exp(-(now - last) / 65);
    last = now;
    x += (tx - x) * follow;
    y += (ty - y) * follow;
    light.style.setProperty('--spot-x', x.toFixed(1) + 'px');
    light.style.setProperty('--spot-y', y.toFixed(1) + 'px');
    if (Math.hypot(tx - x, ty - y) > 0.1) frame = requestAnimationFrame(paint);
  }

  function schedule() {
    if (pointer && !frame) frame = requestAnimationFrame(paint);
  }
  document.addEventListener('pointermove', event => {
    if (event.pointerType !== 'mouse' || reducedMotion.matches || !finePointer.matches) {
      if (pointer) clear();
      return;
    }
    pointer = { x: event.clientX, y: event.clientY };
    schedule();
  }, { passive: true });
  window.addEventListener('scroll', schedule, { capture: true, passive: true });
  window.addEventListener('resize', schedule);
  window.addEventListener('blur', clear);
  document.documentElement.addEventListener('pointerleave', clear);
  document.addEventListener('keydown', clear);
  reducedMotion.addEventListener('change', clear);
  finePointer.addEventListener('change', clear);
}

if (document.querySelector('.cards')) enablePosterSpotlight();

// Load the simulation only for devices with a mouse and motion enabled.
let stopCursor;
let cursorGeneration = 0;
async function updateCursor() {
  const generation = ++cursorGeneration;
  stopCursor?.();
  stopCursor = undefined;
  if (reducedMotion.matches || !finePointer.matches) return;

  const { startGlow } = await import('./glow-cursor.js');
  if (generation !== cursorGeneration) return;
  const canvas = document.createElement('canvas');
  canvas.className = 'glow-cursor';
  canvas.setAttribute('aria-hidden', 'true');
  document.body.append(canvas);

  const dispose = startGlow(canvas);
  function fallback() {
    dispose?.();
    canvas.remove();
    stopCursor = simpleTrail();
  }
  if (!dispose) return fallback();
  canvas.addEventListener('webglcontextlost', fallback, { once: true });
  stopCursor = () => {
    canvas.removeEventListener('webglcontextlost', fallback);
    dispose();
    canvas.remove();
  };
}

// A short, fading trail for browsers without floating-point WebGL targets.
function simpleTrail() {
  const dots = Array.from({ length: 14 }, () => {
    const dot = document.createElement('div');
    dot.className = 'glow-dot';
    dot.setAttribute('aria-hidden', 'true');
    document.body.append(dot);
    return dot;
  });
  let index = 0;
  function move(event) {
    if (event.pointerType !== 'mouse' || event.target.closest('input, textarea, select')) return;
    const dot = dots[index++ % dots.length];
    dot.style.left = event.clientX + 'px';
    dot.style.top = event.clientY + 'px';
    dot.getAnimations().forEach(animation => animation.cancel());
    dot.animate([{ opacity: 0.85, scale: 1 }, { opacity: 0, scale: 0.2 }], 470);
  }
  window.addEventListener('pointermove', move, { passive: true });
  return () => {
    window.removeEventListener('pointermove', move);
    dots.forEach(dot => dot.remove());
  };
}

finePointer.addEventListener('change', updateCursor);
reducedMotion.addEventListener('change', updateCursor);
updateCursor();

function ripple(event) {
  if (reducedMotion.matches || event.button !== 0
      || event.target.closest('input, textarea, select, button:disabled')) return;
  const wave = document.createElement('div');
  wave.className = 'click-wave';
  wave.setAttribute('aria-hidden', 'true');
  wave.style.left = event.clientX + 'px';
  wave.style.top = event.clientY + 'px';
  wave.addEventListener('animationend', () => wave.remove());
  document.body.append(wave);
}

// Touch scrolling also starts with pointerdown. Wait for a tap on touchscreens.
document.addEventListener('pointerdown', event => {
  if (event.isPrimary && event.pointerType === 'mouse') ripple(event);
});
document.addEventListener('click', event => {
  if (event.pointerType === 'touch' || event.pointerType === 'pen') ripple(event);
});
