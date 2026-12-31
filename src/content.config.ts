import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

export const stages = [
  'Bachelor thesis',
  'Year 3',
  'Year 2',
  'Year 1',
  'Minor',
  'Creative Technology',
] as const;

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    stage: z.enum(stages),
    course: z.string(),
    period: z.string(),
    year: z.number(),
    featured: z.boolean().default(false),
    order: z.number().default(99),
    status: z.enum(['ready', 'draft', 'in progress']).default('draft'),
    role: z.string(),
    team: z.object({
      size: z.number(),
      members: z.array(z.string()).default([]),
    }),
    supervisors: z.array(z.string()).default([]),
    methods: z.array(z.string()).default([]),
    tools: z.array(z.string()).default([]),
    cover: z.string().optional(),
    coverAlt: z.string().optional(),
    links: z.array(z.object({ label: z.string(), href: z.string() })).default([]),
    todo: z.array(z.string()).default([]),
  }),
});

export const collections = { projects };
