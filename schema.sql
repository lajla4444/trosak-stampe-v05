
create table if not exists public.obracuni (
    id bigint generated always as identity primary key,
    created_at timestamptz not null default now(),
    varijanta text not null,
    ulazi jsonb not null,
    rezultati jsonb not null
);

alter table public.obracuni enable row level security;
