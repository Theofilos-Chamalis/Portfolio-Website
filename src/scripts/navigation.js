// Links to a section scroll smoothly through CSS. Visitors whose device asks for less motion
// get a short fade to the section instead.
{
  const lessMotion = matchMedia('(prefers-reduced-motion: reduce)');

  document.addEventListener('click', (event) => {
    const link = event.target.closest('a[href^="#"]');
    const target = link && document.getElementById(link.hash.slice(1));
    const newTab = event.metaKey || event.ctrlKey || event.shiftKey;
    if (!target || newTab || !lessMotion.matches || !document.startViewTransition) return;

    event.preventDefault();
    document.startViewTransition(() => {
      location.hash = link.hash;
      target.scrollIntoView();
    });
  });
}
