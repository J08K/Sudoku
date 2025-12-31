// src/routes/+page.server.ts
import { error } from '@sveltejs/kit';
import { env } from '$env/dynamic/private';

export const load = async ({ fetch }) => {
  const base = env.INTERNAL_API_BASE ?? 'http://backend:8000';

  const res = await fetch(`${base}/api/sudoku/generate`);
  const body = await res.text();

  if (!res.ok) throw error(res.status, body);

  return JSON.parse(body);
};