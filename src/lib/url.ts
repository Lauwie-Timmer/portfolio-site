// Prefix internal links with the base path, so the site works both on
// lauwie-timmer.github.io/portfolio-site and on an own domain.
export function url(path = ''): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const clean = path.replace(/^\//, '');
  return clean ? `${base}/${clean}` : `${base}/`;
}

export function isCurrent(currentPath: string, href: string): boolean {
  const target = url(href).replace(/\/$/, '');
  const current = currentPath.replace(/\/$/, '');
  if (href === '') return current === target || current === '';
  return current === target || current.startsWith(`${target}/`);
}
