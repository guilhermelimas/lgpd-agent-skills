export function Extra({ hasAlcohol }: { hasAlcohol: boolean }) {
  return (
    <>
      {hasAlcohol && (
        <label>
          Data de nascimento (exigida para bebida alcoólica, não fica guardada)
          <input name="birth_date" type="date" required />
        </label>
      )}
      <label>
        CPF na nota (opcional)
        <input name="cpf" inputMode="numeric" />
      </label>
    </>
  );
}
