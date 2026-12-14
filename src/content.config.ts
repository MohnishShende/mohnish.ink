import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

export const FORMAT_ENUM = [
  'Book / Monograph',
  'Published Article',
  'Preprint / Working Paper',
  'Essay',
  'Investigation / Forensic',
  'Intelligence & OSINT',
  'Manifesto',
  // Extensibility slot reserved for future Miniflux-sourced APT / threat intelligence editorials
  'Threat Intelligence Editorial',
] as const;

export const SUBJECT_ENUM = [
  'Psychology & Coercion',
  'Intelligence & OSINT',
  'Cybersecurity & AI',
  'Philosophy & Ethics',
  'History & Culture',
  'Public Policy',
] as const;

const works = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/works' }),
  schema: z.object({
    slug: z.string().min(1),
    title: z.string().min(1),
    subtitle: z.string().default(''),
    route: z.string().regex(/^\/.+\/$/, 'Route must begin and end with /'),
    format: z.enum(FORMAT_ENUM),
    subjects: z.array(z.enum(SUBJECT_ENUM)).min(1),
    date: z.string().min(4),
    date_display: z.string().min(1),
    status_label: z.string().min(1),
    release_status: z.enum(['live-approved-baseline', 'private-preview-addition']),
    authors: z.array(z.string().min(1)).min(1),
    orcid: z.string().default('0009-0000-9466-3056'),
    doi: z.string().default(''),
    ssrn: z.string().default(''),
    license: z.string().min(1),
    pdf_url: z.string().default(''),
    pdf_sha256: z.string().default(''),
    source_type: z.string().min(1),
    source_path: z.string().min(1),
    source_sha256: z.string().min(12),
    word_count: z.number().int().positive(),
    summary: z.string().min(1),
    related: z.array(z.string()).default([]),
    personal_contact_substituted: z.boolean().default(false),
    editorial_notes: z.string().default(''),
    is_flagship: z.boolean().default(false),
  }),
});

export const collections = { works };
