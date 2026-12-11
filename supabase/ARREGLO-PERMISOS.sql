-- Pega y ejecuta esto en Supabase > SQL Editor (se puede repetir sin problema)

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

-- Verificación: debe mostrar SOLO full_name y whatsapp como columnas editables en profiles
select column_name, privilege_type from information_schema.column_privileges
where table_schema='public' and table_name='profiles' and grantee='authenticated' and privilege_type='UPDATE';
