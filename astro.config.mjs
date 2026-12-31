import { defineConfig } from 'astro/config';

// SITE_URL and BASE_PATH are set by the deploy workflow.
// GitHub Pages without a custom domain: SITE_URL=https://lauwie-timmer.github.io, BASE_PATH=/portfolio-site
// Own domain (Cloudflare or GitHub Pages): SITE_URL=https://your-domain.nl, BASE_PATH=/
const base = process.env.BASE_PATH || '/';

// Prefix absolute image paths in Markdown (/images/...) with the base path.
function rehypeBaseImages() {
  const prefix = base.replace(/\/$/, '');
  const walk = (node) => {
    if (node.type === 'element' && node.tagName === 'img' && typeof node.properties?.src === 'string' && node.properties.src.startsWith('/')) {
      node.properties.src = prefix + node.properties.src;
    }
    (node.children || []).forEach(walk);
  };
  return (tree) => walk(tree);
}

export default defineConfig({
  site: process.env.SITE_URL || 'https://lauwie-timmer.github.io',
  base,
  markdown: { rehypePlugins: [rehypeBaseImages] },
  trailingSlash: 'ignore',
});
