document.querySelectorAll("[data-sku]").forEach((button) => {
  button.addEventListener("click", () => fetch(`/cart/${button.dataset.sku}`, { method: "POST" }));
});
