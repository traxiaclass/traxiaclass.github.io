-- ============ TRAX IA CLASS · ESQUEMA SUPABASE ============
-- Pégalo completo en Supabase > SQL Editor > New query > Run

create extension if not exists pgcrypto;

-- ---------- TABLAS ----------
create table if not exists profiles (
  id uuid primary key references auth.users on delete cascade,
  email text, full_name text default '', whatsapp text default '',
  is_admin boolean not null default false,
  created_at timestamptz not null default now()
);

create table if not exists courses (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null,
  title text not null,
  line text not null check (line in ('gratis','base','video','web','excel')),
  description text default '',
  price numeric(8,2) not null default 0,
  is_active boolean not null default true,
  position int not null default 0
);

create table if not exists packs (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null,
  title text not null,
  description text default '',
  price numeric(8,2) not null,
  is_active boolean not null default true
);

create table if not exists pack_items (
  pack_id uuid references packs on delete cascade,
  course_id uuid references courses on delete cascade,
  primary key (pack_id, course_id)
);

create table if not exists lessons (
  id uuid primary key default gen_random_uuid(),
  course_id uuid not null references courses on delete cascade,
  position int not null default 0,
  title text not null,
  video_url text,
  resource_url text,
  is_preview boolean not null default false
);

create table if not exists orders (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references profiles(id) on delete cascade,
  course_id uuid references courses,
  pack_id uuid references packs,
  amount numeric(8,2) not null,
  discount_applied boolean not null default false,
  method text not null default 'yape',
  status text not null default 'pendiente'
    check (status in ('pendiente','comprobante_enviado','aprobado','rechazado')),
  voucher_path text,
  created_at timestamptz not null default now(),
  reviewed_at timestamptz,
  check ((course_id is null) <> (pack_id is null))
);

create table if not exists enrollments (
  user_id uuid references profiles(id) on delete cascade,
  course_id uuid references courses on delete cascade,
  order_id uuid references orders,
  granted_at timestamptz not null default now(),
  primary key (user_id, course_id)
);

-- ---------- PERFIL AUTOMÁTICO AL REGISTRARSE (Google o correo) ----------
create or replace function handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into profiles (id, email, full_name)
  values (new.id, new.email, coalesce(new.raw_user_meta_data->>'full_name', ''))
  on conflict (id) do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function handle_new_user();

insert into profiles (id, email) select id, email from auth.users on conflict (id) do nothing;

create or replace function is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select is_admin from profiles where id = auth.uid()), false)
$$;

-- ---------- SEGURIDAD (RLS) ----------
alter table profiles    enable row level security;
alter table courses     enable row level security;
alter table packs       enable row level security;
alter table pack_items  enable row level security;
alter table lessons     enable row level security;
alter table orders      enable row level security;
alter table enrollments enable row level security;

drop policy if exists "perfil: ver propio o admin" on profiles;
create policy "perfil: ver propio o admin" on profiles for select using (id = auth.uid() or is_admin());
create policy "perfil: editar propio"      on profiles for update using (id = auth.uid());
revoke update on profiles from authenticated;
grant  update (full_name, whatsapp) on profiles to authenticated;   -- nadie se hace admin solo

create policy "cursos publicos"  on courses    for select using (is_active or is_admin());
create policy "packs publicos"   on packs      for select using (is_active or is_admin());
create policy "items publicos"   on pack_items for select using (true);

drop policy if exists "clases: matriculado, vista previa o admin" on lessons;
create policy "clases: matriculado, vista previa o admin" on lessons for select using (
  is_preview or is_admin() or exists (
    select 1 from enrollments e where e.course_id = lessons.course_id and e.user_id = auth.uid())
);

drop policy if exists "pedidos: propios o admin" on orders;
create policy "pedidos: propios o admin" on orders      for select using (user_id = auth.uid() or is_admin());
drop policy if exists "matriculas: propias o admin" on enrollments;
create policy "matriculas: propias o admin" on enrollments for select using (user_id = auth.uid() or is_admin());
-- Nadie inserta/edita pedidos ni matrículas directo: solo con las funciones de abajo.

-- ---------- FUNCIONES (la lógica segura vive aquí) ----------
-- Crea un pedido con el precio real de la base. 20% de descuento si ya compró algún curso de pago.
create or replace function create_order(p_kind text, p_slug text) returns orders
language plpgsql security definer set search_path = public as $$
declare v_price numeric; v_course uuid; v_pack uuid; v_disc boolean := false; o orders;
begin
  if auth.uid() is null then raise exception 'Inicia sesión primero'; end if;
  if p_kind = 'course' then
    select id, price into v_course, v_price from courses where slug = p_slug and is_active and price > 0;
    if v_course is not null and exists (select 1 from enrollments where user_id = auth.uid() and course_id = v_course) then
      raise exception 'Ya tienes este curso';
    end if;
  elsif p_kind = 'pack' then
    select id, price into v_pack, v_price from packs where slug = p_slug and is_active;
  end if;
  if v_price is null then raise exception 'Ese producto no está disponible'; end if;
  -- si ya hay un pedido abierto del mismo producto, se reutiliza (evita pedidos duplicados)
  select * into o from orders where user_id = auth.uid() and status in ('pendiente','comprobante_enviado')
    and course_id is not distinct from v_course and pack_id is not distinct from v_pack limit 1;
  if found then return o; end if;
  if p_kind = 'course' and exists (
      select 1 from enrollments e join courses c on c.id = e.course_id
      where e.user_id = auth.uid() and c.price > 0) then
    v_price := round(v_price * 0.8, 2); v_disc := true;
  end if;
  insert into orders (user_id, course_id, pack_id, amount, discount_applied)
  values (auth.uid(), v_course, v_pack, v_price, v_disc) returning * into o;
  return o;
end $$;

create or replace function submit_voucher(p_order uuid, p_path text) returns void
language sql security definer set search_path = public as $$
  update orders set voucher_path = p_path, status = 'comprobante_enviado'
  where id = p_order and user_id = auth.uid() and status in ('pendiente','comprobante_enviado','rechazado');
$$;

create or replace function enroll_free(p_slug text) returns void
language sql security definer set search_path = public as $$
  insert into enrollments (user_id, course_id)
  select auth.uid(), id from courses where slug = p_slug and price = 0 and is_active and auth.uid() is not null
  on conflict do nothing;
$$;

create or replace function approve_order(p_order uuid) returns void
language plpgsql security definer set search_path = public as $$
declare o orders;
begin
  if not is_admin() then raise exception 'Solo admin'; end if;
  update orders set status = 'aprobado', reviewed_at = now() where id = p_order returning * into o;
  if not found then raise exception 'Pedido no existe'; end if;
  if o.course_id is not null then
    insert into enrollments (user_id, course_id, order_id) values (o.user_id, o.course_id, o.id) on conflict do nothing;
  else
    insert into enrollments (user_id, course_id, order_id)
    select o.user_id, course_id, o.id from pack_items where pack_id = o.pack_id on conflict do nothing;
  end if;
end $$;

create or replace function reject_order(p_order uuid) returns void
language sql security definer set search_path = public as $$
  update orders set status = 'rechazado', reviewed_at = now() where id = p_order and is_admin();
$$;

-- ---------- ALMACÉN PRIVADO DE COMPROBANTES ----------
insert into storage.buckets (id, name, public) values ('vouchers', 'vouchers', false) on conflict do nothing;
drop policy if exists "comprobantes: subir en tu carpeta" on storage.objects;
create policy "comprobantes: subir en tu carpeta" on storage.objects for insert to authenticated
  with check (bucket_id = 'vouchers' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists "comprobantes: ver propios o admin" on storage.objects;
create policy "comprobantes: ver propios o admin" on storage.objects for select to authenticated
  using (bucket_id = 'vouchers' and ((storage.foldername(name))[1] = auth.uid()::text or is_admin()));

-- ---------- CATÁLOGO INICIAL (precios propuestos: edítalos cuando quieras) ----------
insert into courses (slug, title, line, description, price, position) values
 ('video-ia',            'Programa: Genera videos con IA',           'video',  'Programa estrella: 8 módulos + 2 extras para producir videos con IA.', 99, 15),
 ('web-ia',              'Curso: Crea páginas web con IA',           'web',    '8 módulos para publicar una página real.', 69, 25),
 ('masterclass-ia',     'Masterclass: IA desde cero',               'gratis', 'Entiende qué puedes hacer hoy con IA y aprende a pedir bien.', 0, 1),
 ('minicurso-ia',       'Minicurso: herramientas y prompts de IA',  'gratis', '5 clases cortas con ejercicio y descargable.', 0, 2),
 ('base-prompts-personajes', 'Prompts y consistencia de personajes','base',   'Tronco común de todo el video: fichas, prompts y control de personajes y ambientes.', 39, 10),
 ('video-pelicula',     'Video con IA: película hiperrealista',     'video',  'Historia larga con personajes y escenarios consistentes.', 79, 20),
 ('video-anime',        'Video con IA: anime e historieta',         'video',  'Estilo anime con Google Flow Labs y personajes propios.', 69, 21),
 ('video-empresa',      'Video con IA: para una empresa',           'video',  'Videos institucionales y de producto.', 69, 22),
 ('video-marketing',    'Video con IA: campaña de marketing',       'video',  'Anuncios cortos y piezas para redes.', 69, 23),
 ('video-voz-audio',    'Voz y audio: EdgeTTS y ElevenLabs',        'video',  'Narración, voces y mejora de calidad local.', 39, 24),
 ('web-landing',        'Web con IA: landing para vender',          'web',    'Una página que convierte, publicada y lista.', 49, 30),
 ('web-negocio-local',  'Web con IA: negocio local con WhatsApp',   'web',    'Web para tu negocio con botón de contacto directo.', 49, 31),
 ('web-excel',          'Web con IA: formularios y hojas de cálculo','web',   'Envía los datos de tu web a Excel o Google Sheets.', 39, 32),
 ('web-agente',         'Web con IA: agente de atención',           'web',    'Agrega un agente que responde preguntas en tu web.', 69, 33),
 ('excel-drive-ia',     'Excel y Google Drive con IA',              'excel',  'Automatiza reportes, formularios y archivos de tu negocio.', 49, 40)
on conflict (slug) do nothing;

insert into packs (slug, title, description, price) values
 ('pack-video-web', 'Pack: video + páginas web', 'El programa de video y el curso de web.', 135),
 ('pack-video', 'Pack Creador de Video', 'Tronco común y todos los cursos de video.', 249),
 ('pack-web',   'Pack Creador Web',      'Todos los cursos de páginas web con IA.', 149),
 ('pack-todo',  'Pack Todo Trax',        'Todos los cursos de pago, hoy y los que vengan.', 349)
on conflict (slug) do nothing;

insert into pack_items (pack_id, course_id)
select p.id, c.id from packs p join courses c on
  (p.slug = 'pack-video-web' and c.slug in ('video-ia','web-ia')) or
  (p.slug = 'pack-video' and c.line in ('base','video')) or
  (p.slug = 'pack-web'   and c.line = 'web') or
  (p.slug = 'pack-todo'  and c.price > 0)
on conflict do nothing;
-- Nota: si luego agregas cursos nuevos, vuelve a ejecutar solo este último INSERT para sumarlos al pack.

-- ---------- PERMISOS DE LA API (obligatorio en proyectos nuevos de Supabase) ----------
-- Sin esto aparece "permission denied for table ...". La seguridad real sigue siendo RLS (policies de arriba).
grant usage on schema public to anon, authenticated;
grant select on courses, packs, pack_items, lessons to anon, authenticated;
grant select on profiles, orders, enrollments to authenticated;
-- IMPORTANTE: el alumno solo puede editar su nombre y whatsapp; NUNCA is_admin (así nadie se hace admin solo).
revoke update on profiles from authenticated;
grant update (full_name, whatsapp) on profiles to authenticated;
grant execute on function is_admin() to anon, authenticated;
grant execute on function create_order(text, text) to authenticated;
grant execute on function submit_voucher(uuid, text) to authenticated;
grant execute on function enroll_free(text) to authenticated;
grant execute on function approve_order(uuid) to authenticated;
grant execute on function reject_order(uuid) to authenticated;
