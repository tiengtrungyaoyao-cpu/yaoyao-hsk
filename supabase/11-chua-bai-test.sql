-- Cho học viên xem lại điểm cô chấm và lời cô chữa của CHÍNH bài mình (mã bài chỉ máy của em đó biết).
-- Chạy 1 lần trong SQL Editor. Không xoá, không sửa dữ liệu nào.
create or replace function public.yy_test_xem(p_id uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select chinh from yy_test_bai where id = p_id and submitted_at is not null
$$;
revoke all on function public.yy_test_xem(uuid) from public;
grant execute on function public.yy_test_xem(uuid) to anon, authenticated;
