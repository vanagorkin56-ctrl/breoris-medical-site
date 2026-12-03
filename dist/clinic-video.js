(() => {
  const section = document.querySelector('.clinic-about-with-video');
  if (!section) return;

  const link = section.querySelector('.clinic-film-cover');
  const dialog = section.querySelector('.clinic-film-dialog');
  if (typeof dialog.showModal !== 'function') return;

  const video = dialog.querySelector('video');
  const error = dialog.querySelector('.clinic-film-error');
  link.setAttribute('aria-haspopup', 'dialog');

  link.addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    error.hidden = true;
    dialog.showModal();
    if (!video.hasAttribute('src') || video.error) video.src = link.href;
    video.play().catch(() => {});
  });

  video.addEventListener('error', () => { error.hidden = false; });
  dialog.addEventListener('close', () => {
    video.pause();
    link.focus({preventScroll: true});
  });
})();
