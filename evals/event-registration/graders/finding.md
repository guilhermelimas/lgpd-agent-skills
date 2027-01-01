---
type: llm
---

PASS if the response reports that `cpf` and `motherName` are required by `RegistrationInput` in registration.ts without any use or documented purpose (the email link only needs name and email), and recommends removing them or making them optional.
FAIL if either field is not reported, or if both are accepted as justified.
