// Les liens partagés avant la refonte utilisaient les ancres de la page unique.
(() => {
  const anchors = new Map([
    ['#work', '#projets'], ['#about', '#profil'], ['#contact', '#profil'],
    ['#music', '#profil'], ['#demo', '/luma.html#console']
  ]);
  const redirect = () => {
    const target = anchors.get(location.hash);
    if (target) location.replace(target);
  };
  addEventListener('hashchange', redirect);
  redirect();
})();
