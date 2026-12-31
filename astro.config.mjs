import { defineConfig } from 'astro/config';

// SITE_URL and BASE_PATH are set by the deploy workflow.
// GitHub Pages without a custom domain: SITE_URL=https://lauwie-timmer.github.io, BASE_PATH=/portfolio-site
// Own domain (Cloudflare or GitHub Pages): SITE_URL=https://your-domain.nl, BASE_PATH=/
const base = process.env.BASE_PATH || '/';
const prefix = base.replace(/\/$/, '');

// Prefix absolute paths in Markdown (/images/..., /projects/...) with the base path.
function rehypeBasePaths() {
  const fix = (value) => (typeof value === 'string' && value.startsWith('/') && !value.startsWith('//') ? prefix + value : value);
  const walk = (node) => {
    if (node.type === 'element' && node.properties) {
      if (node.tagName === 'img') node.properties.src = fix(node.properties.src);
      if (node.tagName === 'a') node.properties.href = fix(node.properties.href);
    }
    (node.children || []).forEach(walk);
  };
  return (tree) => walk(tree);
}

export default defineConfig({
  site: process.env.SITE_URL || 'https://lauwie-timmer.github.io',
  base,
  markdown: { rehypePlugins: [rehypeBasePaths] },
  trailingSlash: 'ignore',
  // The About page is now the home page; keep old links working.
  redirects: { '/about': `${prefix}/` },
});
