/** Estilo e erro de campo dos dois formulários de valor fechado (feature 401). */
export const LABEL = "mb-1 block text-sm text-muted";
export const CAMPO =
  "h-11 w-full rounded-md border border-line-strong bg-panel px-3 text-sm text-ink " +
  "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring disabled:opacity-60 " +
  "aria-[invalid=true]:border-red";

export function ErroDoCampo({ texto }: { texto?: string }) {
  if (!texto) return null;
  return (
    <p className="mt-1 text-xs text-red" role="alert">
      {texto}
    </p>
  );
}
