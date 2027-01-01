-- Anonymous counts for Vibe Coding 101. Run once in Supabase: SQL Editor > New query.
-- Keeps one number per day, event and path. No names, emails, IDs or IP addresses.
-- To see the results, open the course_totals view in the Table Editor.

create table if not exists public.course_counts (
  day   date   not null default current_date,
  event text   not null check (event in ('started', 'path', 'finished')),
  path  text   not null check (path in ('none', 'claude', 'chatgpt', 'gemini')),
  total bigint not null default 0,
  primary key (day, event, path)
);

-- No policies on purpose: website visitors can't read or change the table.
alter table public.course_counts enable row level security;
revoke all on public.course_counts from anon, authenticated;

-- The only thing the website can do: add 1.
create or replace function public.count_course(p_event text, p_path text default 'none')
returns void
language sql
security definer
set search_path = ''
as $$
  insert into public.course_counts as c (event, path, total)
  values (p_event, p_path, 1)
  on conflict (day, event, path) do update set total = c.total + 1;
$$;
revoke all on function public.count_course(text, text) from public;
grant execute on function public.count_course(text, text) to anon, authenticated;

create or replace view public.course_totals with (security_invoker = true) as
  select event, path, sum(total) as people, min(day) as first_day, max(day) as last_day
  from public.course_counts
  group by event, path
  order by event desc, path;
revoke all on public.course_totals from anon, authenticated;
