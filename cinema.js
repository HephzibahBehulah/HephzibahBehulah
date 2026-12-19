(() => {
  const byId = id => document.getElementById(id);
  const city = byId('backdrop');
  const film = byId('showreel');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let enabled = !reduced.matches && !navigator.connection?.saveData;
  const entrance = () => byId('cinema').offsetHeight > 0;
  function paint() {
    const label = enabled ? 'Pause motion' : 'Play motion';
    byId('motion').textContent = label;
    byId('toggle').title = label;
    byId('toggle').setAttribute('aria-label', label);
    byId('toggle').textContent = enabled ? 'Ⅱ' : '▷';
  }
  function playback() {
    paint();
    if (enabled && !document.hidden && film.paused) {
      city.play().catch(error => {
        if (error.name !== 'AbortError') { enabled = false; paint(); }
      });
    } else city.pause();
  }
  byId('motion').onclick = byId('toggle').onclick = () => { enabled = !enabled; playback(); };
  byId('options').onclick = () => byId('scenes').showModal();
  byId('grade').onchange = e => { city.className = e.target.value; };
  byId('scene').onchange = e => {
    city.src = 'https://hephzibahbehulah.com/assets/entrance/city-' + e.target.value + '.mp4';
    playback();
  };
  reduced.onchange = () => { enabled = !reduced.matches; playback(); };
  film.addEventListener('play', playback);
  film.addEventListener('pause', playback);
  // A quiet synthesized chord is opt-in and ends when leaving the entrance.
  let audio;
  function silence() {
    audio?.close();
    audio = null;
    byId('sound').setAttribute('aria-pressed','false');
  }
  if (!window.AudioContext) byId('sound').remove();
  else byId('sound').onclick = () => {
    if (audio) return silence();
    audio = new AudioContext();
    const mix = audio.createGain();
    mix.gain.value = 0;
    mix.gain.linearRampToValueAtTime(.035,audio.currentTime + 1.5);
    mix.connect(audio.destination);
    [146.83,220,277.18,329.63,440].forEach((hz,i) => {
      const note = audio.createOscillator();
      const pulse = audio.createOscillator();
      const depth = audio.createGain();
      const voice = audio.createGain();
      note.frequency.value = hz;
      pulse.frequency.value = .04 + i * .013;
      depth.gain.value = .42;
      voice.gain.value = .5;
      pulse.connect(depth).connect(voice.gain);
      note.connect(voice).connect(mix);
      pulse.start();
      note.start();
    });
    byId('sound').setAttribute('aria-pressed','true');
  };
  function navigate() {
    if (entrance()) film.pause();
    if (audio && (!entrance() || document.hidden)) silence();
    playback();
  }
  window.addEventListener('hashchange', navigate);
  document.addEventListener('visibilitychange', navigate);
  navigate();

  const cards = [...document.querySelectorAll('.product')];
  const query = document.querySelector('#product-search');
  const category = document.querySelector('#discipline');
  function filter() {
    const term = query.value.trim().toLowerCase();
    let count = 0;
    for (const card of cards) {
      card.hidden = (category.value && card.dataset.category !== category.value)
        || !card.textContent.toLowerCase().includes(term);
      if (!card.hidden) count++;
    }
    document.querySelector('#total').textContent = count
      ? count + ' of ' + cards.length + ' products'
      : 'No matches. Try a different skill or reset the filters.';
  }
  query.oninput = category.onchange = filter;
  document.querySelector('#clear-products').onclick = () => {
    query.value = category.value = '';
    filter();
    query.focus();
  };
  filter();
})();