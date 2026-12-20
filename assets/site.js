// Tema claro/oscuro/sistema y selector de idioma. La preferencia se guarda solo en este navegador.
(function () {
  var raiz = document.documentElement;
  function leer() { try { return localStorage.getItem("tema") || "sistema"; } catch (e) { return "sistema"; } }
  function aplicar(t) {
    if (t === "sistema") raiz.removeAttribute("data-theme"); else raiz.setAttribute("data-theme", t);
    document.querySelectorAll("[data-tema]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.tema === t)); });
  }
  aplicar(leer());
  document.addEventListener("DOMContentLoaded", function () {
    aplicar(leer());
    document.querySelectorAll("[data-tema]").forEach(function (b) {
      b.addEventListener("click", function () {
        try { localStorage.setItem("tema", b.dataset.tema); } catch (e) {}
        aplicar(b.dataset.tema);
      });
    });
  });
})();
