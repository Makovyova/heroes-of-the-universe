/* ---- Кольцо локаций: авто-масштаб + переход на страницу локации ---- */
function fitOrbit() {
  var orbit = document.querySelector('.orbit');
  if (!orbit) return;
  var scale = Math.min(1, window.innerWidth / 1520);
  orbit.style.transform = 'scale(' + scale + ')';
}
window.addEventListener('resize', fitOrbit);
fitOrbit();

document.querySelectorAll('.orbit-tile').forEach(function (tile) {
  tile.addEventListener('click', function () {
    pageFlip.flip(Number(tile.dataset.page));
  });
});
