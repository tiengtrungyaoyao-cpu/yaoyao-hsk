-- =============================================================
-- 瑶瑶书院 · Cho phép đăng ký bằng số điện thoại
-- Thêm cột "contact" (số điện thoại hoặc email) để giáo viên nhận ra học viên.
-- Chạy trong SQL Editor. Chạy lại nhiều lần cũng không sao.
-- =============================================================
alter table public.profiles add column if not exists contact text not null default '';

create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
declare c text := upper(trim(coalesce(new.raw_user_meta_data->>'class_code', '')));
begin
  if not exists(select 1 from classes where code = c) then
    raise exception 'MA_LOP_SAI';
  end if;
  insert into profiles(id, name, class_code, contact)
  values (new.id, left(trim(coalesce(new.raw_user_meta_data->>'name', '')), 40), c,
          left(coalesce(nullif(new.raw_user_meta_data->>'phone', ''), new.email, ''), 80));
  insert into progress(user_id) values (new.id);
  return new;
end $$;

-- Điền liên hệ cho các tài khoản đã đăng ký trước đó
update public.profiles p set contact = coalesce(nullif(u.raw_user_meta_data->>'phone',''), u.email, '')
from auth.users u where u.id = p.id and p.contact = '';
