// Content for the home page, which is also the About page.
// The story paragraphs live in story.md next to this file, so you can edit them as plain text.
// Empty values are hidden on the live site and show a TO FILL note in `npm run dev`.

export const about = {
  // One line on what you're doing right now. Shown under the hero text.
  now: 'Creative Technology minor at the University of Twente, and freelancing on Upwork.',
  // What you're open to. Shown next to "Now". Example: "Open to freelance projects and a master's place from September 2027."
  openTo: '', // TO FILL
  // One personal sentence for the end of the page: what you do when you're not studying or working.
  personal: '', // TO FILL
};

// Facts with proof. Each one links to the page that backs it up. Leave `value` empty to hide an item.
export type Proof = { value: string; label: string; href: string; todo?: string };
export const proof: Proof[] = [
  {
    value: '2 scanners',
    label: 'are enough for the hospital CT department in our capacity model',
    href: 'projects/ct-scanner-capacity-planning',
  },
  {
    value: '2020 – 2022',
    label: 'backend Python programmer at P.C. Cap. in Utrecht',
    href: 'resume',
  },
  {
    value: '', // filled in automatically with the number of project pages
    label: 'university projects written up as case studies',
    href: 'projects',
  },
  {
    value: '', // TO FILL, e.g. your Upwork Job Success score or number of completed jobs
    label: 'TO FILL: what the number means, e.g. "Job Success on Upwork"',
    href: 'contact',
    todo: 'Add one Upwork number you are happy to show (Job Success, jobs completed or Top Rated). Leave empty to hide.',
  },
];

// What clients can hire you for.
export const offerings: { title: string; text: string }[] = [
  {
    title: 'Automations',
    text: 'Make.com and n8n workflows that connect your tools and take repetitive steps off your hands.',
  },
  {
    title: 'Backends and apps',
    text: 'Python and FastAPI services on Supabase, and mobile apps in React Native and Expo.',
  },
  {
    title: 'Models and analysis',
    text: 'Simulation, optimization and statistics to answer a planning question with numbers.',
  },
];

// What admissions committees look for, with the pages that back it up.
export const academic: { title: string; text: string }[] = [
  {
    title: 'Bachelor thesis',
    text: 'Well-posedness of the Recursive Logit model, supervised by Dr. Ir. J. Goseling and Dr. Ir. O.A.L. Eikenbroek.',
  },
  {
    title: 'Courses and minors',
    text: 'Stochastic models, optimization, simulation and algorithms, plus minors in IT & Law and finance, and Creative Technology.',
  },
  {
    title: 'Experience',
    text: 'Backend Python programmer from 2020 to 2022, freelance developer since.',
  },
];

// The short timeline on the home page, oldest first. The full version is on the Resume page.
export const path: { period: string; title: string; org: string }[] = [
  { period: '2016 – 2022', title: 'Bilingual VWO', org: 'Cals College, Nieuwegein' },
  { period: '2020 – 2022', title: 'Backend Python programmer', org: 'P.C. Cap., Utrecht' },
  { period: '2022 – now', title: 'BSc Applied Mathematics', org: 'University of Twente' },
  { period: '2025', title: 'Minor: IT & Law, Option pricing, Accounting & finance', org: 'University of Twente' },
  { period: '2026 – 2027', title: 'Minor Creative Technology: Smart Environments', org: 'University of Twente' },
  { period: 'Now', title: 'Freelance AI automation developer', org: 'Upwork' },
];
