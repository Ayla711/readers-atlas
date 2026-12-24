-- The Reader's Atlas: one row per reader, holding their records as one JSON document
-- (wishlist, visited places, trips, shelf, favourites, notes, diary text, chosen portrait).
-- Run once in the Supabase SQL Editor. Safe to run again.
-- Written by js/cloud.js with the publishable key; row-level security lets a signed-in reader
-- read and write their own row and nobody else's.

create table if not exists public.user_data (
  user_id    uuid primary key default auth.uid() references auth.users (id) on delete cascade,
  data       jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.user_data enable row level security;

-- signed-in readers only; nothing for visitors who are not signed in
revoke all on public.user_data from anon;
grant select, insert, update on public.user_data to authenticated;

drop policy if exists "readers read their own row" on public.user_data;
create policy "readers read their own row" on public.user_data
  for select to authenticated using ((select auth.uid()) = user_id);

drop policy if exists "readers create their own row" on public.user_data;
create policy "readers create their own row" on public.user_data
  for insert to authenticated with check ((select auth.uid()) = user_id);

drop policy if exists "readers change their own row" on public.user_data;
create policy "readers change their own row" on public.user_data
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

-- ---------------------------------------------------------------------------------------------------------------
-- Where a reader stands among readers (11-22). Run this part in the SQL Editor too; safe to run again.
-- reader_rank() takes nothing from the page: it reads the caller's own saved row, counts the places they have
-- visited and the books they have read, and compares each count with every other reader's. It returns numbers
-- only (no ids, emails, places or books of anyone else):
--   places / books      the caller's own count, as saved with their account
--   *_readers           readers with at least one (accounts with none are not counted)
--   *_rank              1 + readers with more than the caller (equal counts share a rank)
--   *_behind            readers with at least one but fewer than the caller
-- It runs with the owner's rights, because row-level security lets a reader see only their own row; the search
-- path is fixed and only signed-in readers may call it.
create or replace function public.reader_rank()
returns json
language sql
stable
security definer
set search_path = ''
as $$
  with counts as (
    select d.user_id,
      (select count(distinct e->>'place_id')
         from jsonb_array_elements(case when jsonb_typeof(d.data->'user_places') = 'array' then d.data->'user_places' else '[]'::jsonb end) e
        where e->>'kind' = 'visited') as p,
      (select count(distinct e->>'book_id')
         from jsonb_array_elements(case when jsonb_typeof(d.data->'user_books') = 'array' then d.data->'user_books' else '[]'::jsonb end) e
        where e->>'shelf' = 'read') as b
    from public.user_data d
  ),
  me as (
    select coalesce(max(p), 0) as p, coalesce(max(b), 0) as b from counts where user_id = (select auth.uid())
  )
  select json_build_object(
    'places', me.p,
    'places_readers', (select count(*) from counts where p > 0),
    'places_rank', (select count(*) from counts where p > me.p) + 1,
    'places_behind', (select count(*) from counts where p > 0 and p < me.p),
    'books', me.b,
    'books_readers', (select count(*) from counts where b > 0),
    'books_rank', (select count(*) from counts where b > me.b) + 1,
    'books_behind', (select count(*) from counts where b > 0 and b < me.b)
  ) from me;
$$;

revoke all on function public.reader_rank() from public, anon;
grant execute on function public.reader_rank() to authenticated;

-- ---------------------------------------------------------------------------------------------------------------
-- The readers' board on My travels (12-06; names added the same day). Run this part in the SQL Editor too; safe to run again.
-- reader_board() takes nothing from the page. It returns the five readers with the most visited places, and the
-- caller's own row if they are further down, as a list of
--   rank      1 + readers with more places (equal counts share a rank)
--   places    how many places that reader has visited
--   portrait  the animal that reader picked for their portrait, or null
--   name      the name that reader chose to show on the board (at most 24 characters), or null
--   me        true on the caller's own row
-- Nothing else about another reader leaves the database: no id, email, place or book. Readers with no
-- visited place are not on the board. Same rights and limits as reader_rank above.
create or replace function public.reader_board()
returns json
language sql
stable
security definer
set search_path = ''
as $$
  with counts as (
    select d.user_id, d.data->>'portrait' as portrait,
      nullif(left(btrim(regexp_replace(coalesce(d.data->>'name', ''), '[[:cntrl:]]', '', 'g')), 24), '') as name,
      (select count(distinct e->>'place_id')
         from jsonb_array_elements(case when jsonb_typeof(d.data->'user_places') = 'array' then d.data->'user_places' else '[]'::jsonb end) e
        where e->>'kind' = 'visited') as p
    from public.user_data d
  ),
  ranked as (
    select c.user_id, c.portrait, c.name, c.p,
      rank() over (order by c.p desc) as r,
      row_number() over (order by c.p desc, c.user_id) as o
    from counts c
    where c.p > 0
  )
  select coalesce(
    json_agg(json_build_object('rank', r, 'places', p, 'portrait', portrait, 'name', name, 'me', user_id = (select auth.uid())) order by o),
    '[]'::json)
  from ranked
  where o <= 5 or user_id = (select auth.uid());
$$;

revoke all on function public.reader_board() from public, anon;
grant execute on function public.reader_board() to authenticated;


-- ---------------------------------------------------------------------------------------------------------------
-- A reader's number (12-24): which reader they were to join, printed on the two tickets of the world page as
-- "No. 0007". Run this part in the SQL Editor too; safe to run again.
-- reader_number() takes nothing from the page and returns one whole number: 1 + the accounts with a confirmed
-- e-mail that were made before the caller's (two made at the same instant are told apart by id). Accounts whose
-- e-mail was never confirmed are not counted. It returns no id, e-mail or date of anyone, the caller included.
-- The number is counted afresh each time, so if an earlier account is deleted, later readers move up by one.
-- It runs with the owner's rights, because a reader cannot read auth.users; the search path is fixed and only
-- signed-in readers may call it.
create or replace function public.reader_number()
returns integer
language sql
stable
security definer
set search_path = ''
as $$
  select count(*)::integer
    from auth.users u, auth.users me
   where me.id = (select auth.uid())
     and u.email_confirmed_at is not null
     and (u.created_at, u.id) <= (me.created_at, me.id);
$$;

revoke all on function public.reader_number() from public, anon;
grant execute on function public.reader_number() to authenticated;
