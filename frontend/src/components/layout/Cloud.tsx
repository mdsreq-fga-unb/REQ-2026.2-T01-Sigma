/** Nuvem decorativa (forma orgânica). A cor vem do token --color-cloud, que acompanha o tema. */
export function Cloud({ className }: { className?: string }) {
  return (
    <svg
      className={className}
      viewBox="0 0 190 100"
      fill="var(--color-cloud)"
      aria-hidden="true"
      focusable="false"
    >
      <path d="M30 100A30 30 0 0 1 30 40A40 40 0 0 1 105 25A35 35 0 0 1 165 55A22.5 22.5 0 0 1 165 100Z" />
    </svg>
  );
}
