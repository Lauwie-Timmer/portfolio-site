// Resume content. Items with `todo` show a TO FILL note in development.
export type ResumeItem = {
  title: string;
  org: string;
  place?: string;
  period: string;
  text?: string;
  todo?: string;
};

export const education: ResumeItem[] = [
  {
    title: 'Minor Creative Technology: Smart Environments',
    org: 'University of Twente',
    place: 'Enschede',
    period: '2026 – 2027',
    text: 'Sensing, physical computing, sound and circuits, interactive 3D visualization in Blender, and a group project on student well-being.',
  },
  {
    title: 'Minor: IT & Law, Option pricing, Accounting & finance',
    org: 'University of Twente',
    place: 'Enschede',
    period: '2025',
    todo: 'Check the minor name and period',
  },
  {
    title: 'BSc Applied Mathematics',
    org: 'University of Twente',
    place: 'Enschede',
    period: '2022 – present',
    text: 'Thesis: Well-posedness of the Recursive Logit model, supervised by Dr. Ir. J. Goseling and Dr. Ir. O.A.L. Eikenbroek.',
    todo: 'Check the start year and add the graduation date',
  },
  {
    title: 'Bilingual VWO (Nature & Technology, Nature & Health, Mathematics D)',
    org: 'Cals College',
    place: 'Nieuwegein',
    period: '2016 – 2022',
  },
];

export const experience: ResumeItem[] = [
  {
    title: 'Freelance AI automation developer',
    org: 'Upwork',
    place: 'Remote',
    period: 'TO FILL – present',
    text: 'Automation workflows and backends for clients with Python, FastAPI, Make.com, n8n and Supabase, plus mobile apps in React Native and Expo.',
    todo: 'Start date, one concrete example project or result',
  },
  {
    title: 'Security officer',
    org: 'TO FILL',
    place: 'Enschede',
    period: 'TO FILL – present',
    todo: 'Employer, start date; decide whether to list this',
  },
  {
    title: 'Backend Python programmer',
    org: 'P.C. Cap.',
    place: 'Utrecht',
    period: 'Feb 2020 – Sep 2022',
    text: 'Backend development in Python for an IT group (projects under confidentiality).',
  },
];

export const skills: { group: string; items: string[] }[] = [
  { group: 'Mathematics', items: ['Stochastic modeling', 'Markov decision processes', 'Optimization', 'Simulation', 'Statistics'] },
  { group: 'Programming', items: ['Python', 'NumPy', 'C', 'FastAPI', 'TypeScript', 'React Native / Expo'] },
  { group: 'Tools', items: ['Git', 'Supabase', 'Make.com', 'n8n', 'Blender', 'Arduino'] },
  { group: 'Languages', items: ['Dutch (native)', 'English (fluent)'] },
];
