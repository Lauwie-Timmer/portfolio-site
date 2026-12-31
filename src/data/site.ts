// Central settings. Fill in the empty values; empty links are hidden on the site.
export const site = {
  name: 'Laurens Timmer',
  shortName: 'LT',
  role: 'Applied mathematician',
  tagline: 'Applied mathematician turning models into working tools',
  description:
    'Portfolio of Laurens Timmer, Applied Mathematics student at the University of Twente: university projects in modeling, optimization, simulation and algorithms.',
  location: 'Enschede, the Netherlands',
  github: 'https://github.com/Lauwie-Timmer',
  linkedin: '', // TO FILL: https://www.linkedin.com/in/...
  // Form service endpoint (for example Formspree). Empty = form is shown but disabled.
  formEndpoint: '', // TO FILL
  // Put the PDF in public/files/ and set the path, e.g. 'files/Laurens_Timmer_Resume.pdf'
  resumePdf: '', // TO FILL
};

export const nav = [
  { label: 'Home', href: '' },
  { label: 'Projects', href: 'projects' },
  { label: 'Resume', href: 'resume' },
  { label: 'About', href: 'about' },
  { label: 'Contact', href: 'contact' },
];

// Show TO FILL notes while developing (npm run dev) or with PUBLIC_SHOW_TODOS=true.
export const showTodos = import.meta.env.DEV || import.meta.env.PUBLIC_SHOW_TODOS === 'true';
