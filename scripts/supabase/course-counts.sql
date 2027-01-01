-- Anonymous course counts. Run once in Supabase: SQL Editor > New query.
-- Keeps one number per day, course, path and paid/free. No names, emails, IDs or IP addresses.
-- To see the results, open the course_totals view in the Table Editor.

create table if not exists public.course_counts (
  day    date    not null default current_date,
  course text    not null check (course in ('vibe-coding-101')),
  event  text    not null check (event in ('started', 'completed')),
  path   text    not null check (path in ('none', 'claude', 'chatgpt', 'gemini')),
  paid   boolean not null default false,
  total  bigint  not null default 0,
  primary key (day, course, event, path, paid)
);

-- No policies on purpose: website visitors can't read or change the table.
alter table public.course_counts enable row level security;
revoke all on public.course_counts from anon, authenticated;

-- The only thing the website can do: add 1, always as unpaid. A browser can't be
-- trusted to say "I paid", so paid = true must come from the checkout, once it exists.
create or replace function public.count_course(p_course text, p_event text, p_path text)
returns void
language sql
security definer
set search_path = ''
as $$
  insert into public.course_counts as c (course, event, path, total)
  values (p_course, p_event, p_path, 1)
  on conflict (day, course, event, path, paid) do update set total = c.total + 1;
$$;
revoke all on function public.count_course(text, text, text) from public;
grant execute on function public.count_course(text, text, text) to anon, authenticated;

create or replace view public.course_totals with (security_invoker = true) as
  select course, event, path, paid, sum(total) as total, min(day) as first_day, max(day) as last_day
  from public.course_counts
  group by course, event, path, paid
  order by course, event, path, paid;
revoke all on public.course_totals from anon, authenticated;

-- What the public progress page may read: totals only, no dates and no paid/free.
create or replace function public.course_progress(p_course text)
returns json
language sql
stable
security definer
set search_path = ''
as $$
  select json_build_object(
    'started', coalesce(sum(total) filter (where event = 'started'), 0),
    'claude',  coalesce(sum(total) filter (where event = 'completed' and path = 'claude'), 0),
    'chatgpt', coalesce(sum(total) filter (where event = 'completed' and path = 'chatgpt'), 0),
    'gemini',  coalesce(sum(total) filter (where event = 'completed' and path = 'gemini'), 0))
  from public.course_counts where course = p_course;
$$;
revoke all on function public.course_progress(text) from public;
grant execute on function public.course_progress(text) to anon, authenticated;
