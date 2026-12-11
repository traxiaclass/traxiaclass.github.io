-- Pega y ejecuta esto en Supabase > SQL Editor (se puede repetir sin problema)

-- ---------- PERMISOS DE LA API (obligatorio en proyectos nuevos de Supabase) ----------
-- Sin esto aparece "permission denied for table ...". La seguridad real sigue siendo RLS (policies de arriba).
grant usage on schema public to anon, authenticated;
grant select on courses, packs, pack_items to anon, authenticated;
grant select on lessons to anon, authenticated;
grant select, update on profiles to authenticated;
grant select on orders, enrollments to authenticated;
grant execute on function is_admin() to anon, authenticated;
grant execute on function create_order(text, text) to authenticated;
grant execute on function submit_voucher(uuid, text) to authenticated;
grant execute on function enroll_free(text) to authenticated;
grant execute on function approve_order(uuid) to authenticated;
grant execute on function reject_order(uuid) to authenticated;
