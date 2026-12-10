-- =============================================================
-- Cấp quyền mở cuốn cho từng học viên (dùng chung web Boya và web HSK)
-- Chạy 1 lần trong SQL Editor. Chạy lại cũng không sao. Không xoá dữ liệu nào.
-- =============================================================

-- Danh sách cuốn học viên được mở (boya-1, boya-2, hsk-1, hsk-2…). Cuốn của lớp luôn được mở sẵn.
alter table public.profiles add column if not exists books text[] not null default '{}';

-- Bảo vệ hồ sơ: như cũ, thêm điều kiện chỉ giáo viên/admin mới đổi được cuốn được mở
create or replace function public.guard_profile() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null or public.is_admin() then return new; end if;
  if new.role is distinct from old.role or new.active is distinct from old.active then
    raise exception 'KHONG_CO_QUYEN';
  end if;
  -- Giáo viên chỉ chuyển học viên sang lớp do chính mình phụ trách
  if new.class_code is distinct from old.class_code and not (public.is_staff()
     and exists(select 1 from classes where code = new.class_code and teacher_id = auth.uid())) then
    raise exception 'KHONG_CO_QUYEN';
  end if;
  -- Học viên không tự mở cuốn cho mình
  if new.books is distinct from old.books and not public.is_staff() then
    raise exception 'KHONG_CO_QUYEN';
  end if;
  return new;
end $$;
