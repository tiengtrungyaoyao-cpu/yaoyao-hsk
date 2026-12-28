-- =============================================================
-- Khu YCT Thiếu nhi: các bé vào học chỉ bằng MÃ LỚP, không cần tài khoản.
-- Chạy 1 lần trong SQL Editor. Chạy lại cũng không sao. Không xoá dữ liệu nào.
-- Hàm chỉ trả lời "mã này có phải lớp YCT không" và tên lớp; không cho xem danh sách lớp hay học viên.
-- =============================================================
create or replace function public.yct_vao_lop(p_code text) returns text
language sql stable security definer set search_path = public as $$
  select coalesce(nullif(name, ''), code) from classes
  where code = upper(trim(p_code)) and book like 'yct-%'
$$;
revoke all on function public.yct_vao_lop(text) from public;
grant execute on function public.yct_vao_lop(text) to anon, authenticated;

-- (28/12/2026) Cho biết thêm lớp học cuốn nào (yct-1, yct-2) để web mở đúng cuốn cho bé.
create or replace function public.yct_lop(p_code text) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('ten', coalesce(nullif(name, ''), code), 'book', book) from classes
  where code = upper(trim(p_code)) and book like 'yct-%'
$$;
revoke all on function public.yct_lop(text) from public;
grant execute on function public.yct_lop(text) to anon, authenticated;
