// Central settings. Fill in the empty values; empty links are hidden on the site.
export const site = {
  name: 'Laurens Timmer',
  shortName: 'LT',
  role: 'Applied mathematician',
  tagline: 'Applied mathematician turning models into working tools',
  description:
    'Laurens Timmer, Applied Mathematics student at the University of Twente and freelance developer: about me, university projects in modeling, optimization, simulation and algorithms, resume and contact.',
  location: 'Enschede, the Netherlands',
  github: 'https://github.com/Lauwie-Timmer',
  linkedin: '', // TO FILL: https://www.linkedin.com/in/...
  upwork: '', // TO FILL: link to your public Upwork profile
  // Profile photo in public/images/, e.g. 'images/profile.jpg'. Empty = no photo on the live site.
  photo: '', // TO FILL
  // Form service endpoint (for example Formspree). Empty = form is shown but disabled.
  formEndpoint: '', // TO FILL
  // Put the PDF in public/files/ and set the path, e.g. 'files/Laurens_Timmer_Resume.pdf'
  resumePdf: '', // TO FILL
};

// The home page is the About page. `cta` items are styled as a button.
export const nav: { label: string; href: string; cta?: boolean }[] = [
  { label: 'About', href: '' },
  { label: 'Projects', href: 'projects' },
  { label: 'Resume', href: 'resume' },
  { label: 'Contact', href: 'contact', cta: true },
];

// Show TO FILL notes while developing (npm run dev) or with PUBLIC_SHOW_TODOS=true.
export const showTodos = import.meta.env.DEV || import.meta.env.PUBLIC_SHOW_TODOS === 'true';
