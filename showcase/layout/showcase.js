/*!
 * The gallery's finder: search, category, tag and colour.
 *
 * Every card is in the HTML, so the list is complete without JavaScript
 * (the finder is hidden under `html.no-js`). The choices live in the
 * address, so a filtered list can be linked to, shared and reloaded.
 */
(function () {
  'use strict';

  var FIELDS = ['q', 'category', 'tag', 'colour'];

  function toArray(list) {
    return Array.prototype.slice.call(list);
  }

  /* Accents and case never keep a word from being found. */
  function plain(value) {
    return value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  }

  /* The words a card is found by: its text, its description, and the names
     of its tags and colours as the two menus spell them. */
  function wordsOf(card, form) {
    var names = ['tag', 'colour'].map(function (field) {
      return card.dataset[field].split(' ').map(function (key) {
        var option = form.elements[field].querySelector('option[value="' + key + '"]');
        return option ? option.textContent : '';
      }).join(' ');
    });
    return plain([card.textContent, card.dataset.words].concat(names).join(' '));
  }

  function matches(entry, want) {
    var found = plain(want.q).split(/\s+/).every(function (word) {
      return entry.words.indexOf(word) !== -1;
    });
    return found && ['category', 'tag', 'colour'].every(function (field) {
      return !want[field] || entry.card.dataset[field].split(' ').indexOf(want[field]) !== -1;
    });
  }

  function start(form) {
    var chips = toArray(form.querySelectorAll('.sc-filter-chip'));
    var count = document.getElementById('finder-count');
    var reset = document.getElementById('finder-reset');
    var entries = toArray(document.querySelectorAll('#cards .card')).map(function (card) {
      return { card: card, words: wordsOf(card, form) };
    });
    var category = '';

    function read() {
      return { q: form.elements.q.value.trim(), category: category, tag: form.elements.tag.value, colour: form.elements.colour.value };
    }

    function show() {
      var want = read();
      var shown = 0;
      entries.forEach(function (entry) {
        entry.card.hidden = !matches(entry, want);
        if (!entry.card.hidden) shown += 1;
      });
      chips.forEach(function (chip) {
        chip.setAttribute('aria-pressed', String(chip.dataset.value === category));
      });
      reset.hidden = !FIELDS.some(function (field) { return want[field]; });
      count.textContent = shown
        ? count.dataset.found.replace('{n}', shown).replace('{total}', entries.length)
        : count.dataset.none;
    }

    function remember() {
      var want = read();
      var url = new URL(location.href);
      FIELDS.forEach(function (field) {
        if (want[field]) url.searchParams.set(field, want[field]);
        else url.searchParams.delete(field);
      });
      history.replaceState(null, '', url);
      show();
    }

    function restore() {
      var asked = new URL(location.href).searchParams;
      var known = chips.map(function (chip) { return chip.dataset.value; });
      form.elements.q.value = asked.get('q') || '';
      form.elements.tag.value = asked.get('tag') || '';
      form.elements.colour.value = asked.get('colour') || '';
      /* A value no menu offers leaves a select empty: show "any" instead. */
      ['tag', 'colour'].forEach(function (field) {
        if (form.elements[field].selectedIndex < 0) form.elements[field].value = '';
      });
      category = known.indexOf(asked.get('category')) > 0 ? asked.get('category') : '';
      show();
    }

    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        category = chip.dataset.value;
        remember();
      });
    });
    form.addEventListener('input', remember);
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      remember();
      document.getElementById('cards').scrollIntoView({ block: 'start' });
    });
    form.addEventListener('reset', function (event) {
      event.preventDefault();
      ['q', 'tag', 'colour'].forEach(function (field) { form.elements[field].value = ''; });
      category = '';
      remember();
      form.elements.q.focus();
    });
    window.addEventListener('popstate', restore);
    restore();
  }

  var form = document.getElementById('finder');
  if (form) start(form);
})();
