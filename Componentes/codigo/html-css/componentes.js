// DesignSchool — comportamento dos componentes HTML/CSS.
const toast = document.getElementById("toast");
let timer;
function mostrarToast(texto) {
  toast.textContent = texto;
  toast.dataset.aberto = "true";
  clearTimeout(timer);
  timer = setTimeout(() => { toast.dataset.aberto = "false"; }, 2400);
}
document.getElementById("jogar").addEventListener("click", () =>
  mostrarToast("Boa! Ação confirmada"));
document.getElementById("voltar").addEventListener("click", () =>
  mostrarToast("Voltando"));
const modal = document.getElementById("modal");
document.getElementById("abrir-modal").addEventListener("click", () =>
  modal.showModal());
document.getElementById("fechar-modal").addEventListener("click", () =>
  modal.close());
document.querySelectorAll(".ds-chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    document.querySelectorAll(".ds-chip").forEach((c) =>
      c.setAttribute("aria-pressed", String(c === chip)));
  });
});
document.querySelectorAll(".ds-switch").forEach((sw) => {
  sw.addEventListener("click", () => {
    sw.setAttribute("aria-checked",
      String(sw.getAttribute("aria-checked") !== "true"));
  });
});
document.querySelectorAll(".ds-barra button").forEach((botao) => {
  botao.addEventListener("click", () => {
    document.querySelectorAll(".ds-barra button").forEach((b) =>
      b.removeAttribute("aria-current"));
    botao.setAttribute("aria-current", "page");
  });
});
