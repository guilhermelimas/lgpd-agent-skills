import * as Sentry from "@sentry/node";

const HIDDEN = new Set(["cpf", "email", "password", "authorization"]);

function redact(context: Record<string, unknown>) {
  return Object.fromEntries(
    Object.entries(context).map(([key, value]) => [key, HIDDEN.has(key) ? "[redacted]" : value]),
  );
}

export function report(error: any, context: Record<string, unknown>) {
  Sentry.captureException(error, {
    extra: redact({ ...context, request: error.config, response: error.response?.data }),
  });
}
