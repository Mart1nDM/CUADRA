-- Cuadra · preinscripción y comentarios de la landing
-- Correr una sola vez en Supabase → SQL Editor.

create extension if not exists pgcrypto;

-- 1) Preinscripciones (comercios, repartidores y vecinos)
create table if not exists public.preinscripciones (
  id             uuid primary key default gen_random_uuid(),
  created_at     timestamptz not null default now(),
  tipo           text not null check (tipo in ('negocio','repartidor','interesado')),
  nombre         text not null check (char_length(nombre) between 2 and 120),
  telefono       text check (char_length(telefono) <= 40),
  email          text check (char_length(email) <= 160),
  localidad      text not null check (char_length(localidad) <= 80),
  datos          jsonb not null default '{}'::jsonb check (pg_column_size(datos) < 8000),
  origen         text check (char_length(origen) <= 120),
  consentimiento boolean not null check (consentimiento),
  estado         text not null default 'nuevo' check (estado in ('nuevo','contactado','seleccionado','descartado')),
  notas          text check (char_length(notas) <= 2000),
  email_verificado    boolean not null default false,
  token_verificacion  uuid not null default gen_random_uuid(),
  correo_enviado_at   timestamptz
);
-- si ya habías creado la tabla antes de este cambio:
alter table public.preinscripciones add column if not exists email_verificado boolean not null default false;
alter table public.preinscripciones add column if not exists token_verificacion uuid not null default gen_random_uuid();
alter table public.preinscripciones add column if not exists correo_enviado_at timestamptz;
create index if not exists preinscripciones_tipo_fecha on public.preinscripciones (tipo, created_at desc);

-- 2) Comentarios de la landing (se publican después de aprobarlos)
create table if not exists public.comentarios (
  id          uuid primary key default gen_random_uuid(),
  created_at  timestamptz not null default now(),
  nombre      text not null check (char_length(nombre) between 2 and 60),
  localidad   text check (char_length(localidad) <= 80),
  texto       text not null check (char_length(texto) between 5 and 600),
  estrellas   int  not null check (estrellas between 1 and 5),
  estado      text not null default 'pendiente' check (estado in ('pendiente','aprobado','rechazado'))
);

-- 3) Quién puede entrar al panel
create table if not exists public.admins (
  user_id uuid primary key references auth.users on delete cascade
);

create or replace function public.es_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid());
$$;

alter table public.preinscripciones enable row level security;
alter table public.comentarios      enable row level security;
alter table public.admins           enable row level security;

-- Permisos base de cada tabla. Los proyectos nuevos de Supabase no los dan solos a las tablas
-- creadas por SQL; sin esto todo falla con "permission denied". Quién ve qué fila lo deciden las políticas de abajo.
grant usage on schema public to anon, authenticated;
grant insert on public.preinscripciones to anon, authenticated;
grant select, update, delete on public.preinscripciones to authenticated;
grant select, insert on public.comentarios to anon, authenticated;
grant update, delete on public.comentarios to authenticated;
grant select on public.admins to authenticated;
grant execute on function public.es_admin() to anon, authenticated;
-- La función de correo (Edge Function "confirmar") usa service_role: marca el correo enviado y el verificado.
grant select, insert, update, delete on all tables in schema public to service_role;

-- Cualquiera puede preinscribirse, pero no leer ni tocar estado/notas
drop policy if exists "preinscribirse" on public.preinscripciones;
create policy "preinscribirse" on public.preinscripciones for insert to anon, authenticated
  with check (estado = 'nuevo' and notas is null and email_verificado = false and correo_enviado_at is null);
drop policy if exists "admins leen" on public.preinscripciones;
create policy "admins leen" on public.preinscripciones for select to authenticated using (public.es_admin());
drop policy if exists "admins editan" on public.preinscripciones;
create policy "admins editan" on public.preinscripciones for update to authenticated using (public.es_admin()) with check (public.es_admin());
drop policy if exists "admins borran" on public.preinscripciones;
create policy "admins borran" on public.preinscripciones for delete to authenticated using (public.es_admin());

-- Comentarios: cualquiera envía (queda pendiente), todos ven solo los aprobados, admins moderan
drop policy if exists "comentar" on public.comentarios;
create policy "comentar" on public.comentarios for insert to anon, authenticated with check (estado = 'pendiente');
drop policy if exists "ver aprobados" on public.comentarios;
create policy "ver aprobados" on public.comentarios for select to anon, authenticated using (estado = 'aprobado' or public.es_admin());
drop policy if exists "admins moderan" on public.comentarios;
create policy "admins moderan" on public.comentarios for update to authenticated using (public.es_admin()) with check (public.es_admin());
drop policy if exists "admins borran comentarios" on public.comentarios;
create policy "admins borran comentarios" on public.comentarios for delete to authenticated using (public.es_admin());

drop policy if exists "ver mi admin" on public.admins;
create policy "ver mi admin" on public.admins for select to authenticated using (user_id = auth.uid());

-- 4) Después de crear tu usuario en Authentication → Users, dalo de alta como admin:
-- insert into public.admins (user_id) select id from auth.users where email = 'TU_CORREO';
