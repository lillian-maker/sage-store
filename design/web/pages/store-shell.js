(() => {
 'use strict';
 // Product switcher wiring, same behaviour as the official switcher in site-shell.js (Sage-2.0-account-unification 5697443).
 document.querySelectorAll('.sage-product').forEach(root => {
  const button = root.querySelector('.sage-product-toggle'), menu = root.querySelector('.sage-product-menu'), items = [...menu.querySelectorAll('.sage-product-item')];
  const floating = () => getComputedStyle(menu).position === 'absolute';
  const open = () => { menu.hidden = false; button.setAttribute('aria-expanded', 'true'); };
  const close = (restore = false) => { menu.hidden = true; button.setAttribute('aria-expanded', 'false'); if (restore) button.focus(); };
  root.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse' && floating()) open(); });
  root.addEventListener('pointerleave', event => { if (event.pointerType === 'mouse' && floating() && !menu.contains(document.activeElement)) close(); });
  button.addEventListener('click', event => { if (event.pointerType === 'mouse' && floating()) { open(); return; } if (menu.hidden) open(); else close(); });
  button.addEventListener('keydown', event => { if (event.key === 'ArrowDown') { event.preventDefault(); event.stopPropagation(); open(); items[0].focus(); } });
  root.addEventListener('keydown', event => {
   if (event.key === 'Escape' && !menu.hidden) { event.preventDefault(); event.stopPropagation(); close(true); return; }
   const index = items.indexOf(document.activeElement);
   if (index >= 0 && (event.key === 'ArrowDown' || event.key === 'ArrowUp')) { event.preventDefault(); items[(index + (event.key === 'ArrowDown' ? 1 : items.length - 1)) % items.length].focus(); }
  });
  document.addEventListener('click', event => { if (!root.contains(event.target) && floating()) close(); });
  root.addEventListener('focusout', event => { if (event.relatedTarget && !root.contains(event.relatedTarget) && floating()) close(); });
 });
 // The appeal page is the delivered page with its appeal dialog already open.
 const dialog = document.querySelector('#store-appeal');
 if (dialog) {
  const trigger = document.querySelector('.store-settle a[href^="store-run-appeal"]');
  dialog.querySelector('.store-dialog__close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => trigger?.focus());
  dialog.showModal();
  // Same as the App appeal dialog: focus starts on the title, not on the close button.
  dialog.querySelector('#appeal-title').focus();
 }
 // Design states that show a dialog already open (API key pages).
 document.querySelectorAll('dialog[data-autoopen]').forEach(node => {
  node.querySelector('.store-dialog__close')?.addEventListener('click', () => node.close());
  node.showModal();
  node.querySelector('h2[tabindex]')?.focus();
 });
})();
