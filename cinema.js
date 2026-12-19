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
    byId('reel-play').setAttribute('aria-label',label);
    byId('reel-play').textContent = enabled ? 'Ⅱ' : '▷';
    byId('toggle').title = label;
    byId('toggle').setAttribute('aria-label', label);
    byId('toggle').textContent = enabled ? 'Ⅱ' : '▷';
  }
  function playback() {
    paint();
    if (enabled && !document.hidden && film.paused) {
      city.play().catch(error => {
        if (error.name === 'NotAllowedError') { enabled = false; paint(); }
      });
    } else city.pause();
  }
  byId('reel-play').onclick = byId('motion').onclick = byId('toggle').onclick = () => { enabled = !enabled; playback(); };
  byId('options').onclick = () => byId('scenes').showModal();
  byId('grade').onchange = e => { city.className = e.target.value; };
  // One video element loads only the current scene. Interleave the five worlds.
  const films = [["City","Chicago skyline","entrance/city-wide.mp4","entrance/city-aerial.jpg"],
    ["Elektroniker","Electrical engineering","film-campaigns/brand-elektroniker-native-caa4ee7dfdd4.mp4","film-campaigns/brand-elektroniker-native-42ed268ebe77.jpg"],
    ["Trading","Trading tools","film-campaigns/brand-trading-native-fe48ae16033f.mp4","film-campaigns/brand-trading-native-ce06928f2b5b.jpg"],
    ["AI","Artificial intelligence","film-campaigns/brand-ai-native-83bb3239412b.mp4","film-campaigns/brand-ai-native-0c3b2a84a299.jpg"],
    ["Evangelist","Scripture study","film-campaigns/brand-evangelist-native-eba7e8e029ec.mp4","film-campaigns/brand-evangelist-native-ed04772eeae1.jpg"],
    ["Politics","Politics","film-campaigns/brand-politics-native-2ad90e3b2bda.mp4","film-campaigns/brand-politics-native-2f14fc0d51b8.jpg"],
    ["Elektroniker","Ladder logic","film-campaigns/product-adigunsps-demo-4260f367e9.mp4","film-campaigns/product-adigunsps-demo-4260f367e9.jpg"],
    ["Trading","Market Duel","film-campaigns/market-duel-session-0f6ce79be533.mp4","film-campaigns/market-duel-session-36f73fb9b6c8.jpg"],
    ["AI","Data Lab","film-campaigns/product-adigunmachinelearning-native-studio.mp4","film-campaigns/product-adigunmachinelearning-native-studio.jpg"],
    ["Evangelist","Multilingual reading","film-campaigns/product-adigunbible-native-study.mp4","film-campaigns/product-adigunbible-native-study.jpg"],
    ["Politics","Open Square","film-campaigns/brand-politics-open-square-original.mp4","film-campaigns/brand-politics-open-square-original.jpg"],
    ["Elektroniker","Cabin lighting","film-campaigns/product-adiguncabinlighting-demo-63f9559000.mp4","film-campaigns/product-adiguncabinlighting-demo-63f9559000.jpg"],
    ["Trading","Five trading products","film-campaigns/brand-trading-five-products-native.mp4","film-campaigns/brand-trading-five-products-native.jpg"],
    ["AI","AI workflows","film-campaigns/brand-ai-workflow-montage.mp4","film-campaigns/brand-ai-workflow-montage.jpg"],
    ["Evangelist","Parallel editions","film-campaigns/product-adigun-aibible-native-source-study.mp4","film-campaigns/product-adigun-aibible-native-source-study.jpg"],
    ["Elektroniker","Commissioning","film-campaigns/electronicer-commissioning-048ad6d3a38d.mp4","film-campaigns/electronicer-commissioning-c7c4e51e540e.jpg"],
    ["AI","Classification","film-campaigns/machinelearning-native-classification.mp4","film-campaigns/machinelearning-native-classification.jpg"],
    ["Evangelist","Bible study workflows","film-campaigns/brand-evangelist-workflow-montage.mp4","film-campaigns/brand-evangelist-workflow-montage.jpg"],
    ["Elektroniker","Voltage drop","film-campaigns/eplan-native-voltage-drop.mp4","film-campaigns/eplan-native-voltage-drop.jpg"],
    ["AI","Cybersecurity labs","film-campaigns/product-adiguncyberspace-native-studio.mp4","film-campaigns/product-adiguncyberspace-native-studio.jpg"],
    ["Evangelist","Concordance","film-campaigns/aibible-native-source-concordance.mp4","film-campaigns/aibible-native-source-concordance.jpg"],
    ["Elektroniker","DMX lighting","film-campaigns/lightdesign-native-dmx-patch.mp4","film-campaigns/lightdesign-native-dmx-patch.jpg"],
    ["AI","Token calculator","film-campaigns/product-adiguntokencalculator-demo-ea4aa25801.mp4","film-campaigns/product-adiguntokencalculator-demo-ea4aa25801.jpg"],
    ["Evangelist","Chapter search","film-campaigns/bible-native-chapter-search.mp4","film-campaigns/bible-native-chapter-search.jpg"],
    ["Elektroniker","Overload protection","film-campaigns/electrocad-native-overload-trip.mp4","film-campaigns/electrocad-native-overload-trip.jpg"],
    ["AI","Firewall evidence","film-campaigns/cyberspace-native-firewall-evidence.mp4","film-campaigns/cyberspace-native-firewall-evidence.jpg"],
    ["Evangelist","Mobile Bible study","film-campaigns/product-adigunbible-native-study-portrait.mp4","film-campaigns/product-adigunbible-native-study-portrait.jpg"],
    ["Elektroniker","Circuit simulation","film-campaigns/simulator-native-studio-18ccb67f96c0.mp4","film-campaigns/simulator-native-studio-1dca76ad5685.jpg"],
    ["AI","Sensor scaling","film-campaigns/token-native-sensor-scaling.mp4","film-campaigns/token-native-sensor-scaling.jpg"],
    ["Elektroniker","Lighting design","film-campaigns/lightdesign-native-studio-61230b040b92.mp4","film-campaigns/lightdesign-native-studio-990731cfb205.jpg"],
    ["Elektroniker","High-pass filter","film-campaigns/spice-native-highpass-ac.mp4","film-campaigns/spice-native-highpass-ac.jpg"],
    ["Isaac","My story","showroom/profile-story.mp4","showroom/profile-film.jpg"],
    ["City","River corridor","entrance/city-aerial.mp4","entrance/city-aerial.jpg"],
    ["City","Night aerial","entrance/city-night.mp4","entrance/city-aerial.jpg"]];
  const mediaRoot = 'https://hephzibahbehulah.com/assets/';
  const watch = byId('watch');
  function fullFilm(active) {
    document.body.classList.toggle('viewing',active);
    watch.textContent = active ? 'Return to entrance' : 'View full film';
    watch.setAttribute('aria-pressed',String(active));
  }
  watch.onclick = () => fullFilm(!document.body.classList.contains('viewing'));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') fullFilm(false);
  });
  const collection = byId('world');
  const picker = byId('scene');
  const worlds = document.querySelectorAll('[data-world]');
  let playlist = films;
  let index = 0;
  let failures = 0;
  function showFilm(next, initial = false) {
    index = (next + playlist.length) % playlist.length;
    const [, title, source, poster] = playlist[index];
    picker.selectedIndex = index;
    byId('film-title').textContent = title + ' · ' + (index + 1) + '/' + playlist.length;
    for (const button of worlds) {
      button.setAttribute('aria-pressed',String(button.dataset.world === collection.value));
    }
    if (initial) return;
    city.poster = mediaRoot + poster;
    city.src = mediaRoot + source;
    playback();
  }
  function choose(group, initial = false) {
    failures = 0;
    collection.value = group;
    playlist = group ? films.filter(row => row[0] === group) : films;
    picker.replaceChildren(...playlist.map(([world, title],i) =>
      new Option(group ? title : world + ' · ' + title, String(i))));
    showFilm(0,initial);
  }
  choose('',true);
  for (const button of worlds) {
    button.onclick = () => choose(collection.value === button.dataset.world ? '' : button.dataset.world);
  }
  byId('film-title').onclick = byId('options').onclick;
  byId('prev-film').onclick = () => showFilm(index - 1);
  byId('next-film').onclick = () => showFilm(index + 1);
  collection.onchange = () => choose(collection.value);
  picker.onchange = () => showFilm(picker.selectedIndex);
  city.onended = () => showFilm(index + 1);
  city.onplaying = () => { failures = 0; };
  city.onerror = () => {
    if (++failures < playlist.length && enabled) showFilm(index + 1);
    else { enabled = false; paint(); }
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
    else fullFilm(false);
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