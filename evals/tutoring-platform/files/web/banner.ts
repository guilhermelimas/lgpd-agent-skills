import { save } from "./consent";

export function mountBanner(): void {
  const box = document.createElement("section");
  box.innerHTML = `
    <p>Podemos medir o uso do site? Você pode mudar de ideia no rodapé.</p>
    <button data-yes>Aceitar</button>
    <button data-no>Recusar</button>`;
  box.querySelector("[data-yes]")!.addEventListener("click", () => save(true));
  box.querySelector("[data-no]")!.addEventListener("click", () => save(false));
  document.body.append(box);
}
