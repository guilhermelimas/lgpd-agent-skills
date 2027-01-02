import { useState } from "react";
import { readChoice, saveChoice } from "./consent";

export function Banner() {
  const [open, setOpen] = useState(readChoice() === null);
  if (!open) return null;
  const decide = (ads: boolean, analytics: boolean) => {
    saveChoice(ads, analytics);
    setOpen(false);
  };
  return (
    <section aria-label="Cookies">
      <p>Usamos cookies de anúncios e de medição somente com a sua permissão.</p>
      <button onClick={() => decide(false, false)}>Recusar tudo</button>
      <button onClick={() => decide(true, true)}>Aceitar tudo</button>
      <a href="/preferencias">Escolher</a>
    </section>
  );
}
