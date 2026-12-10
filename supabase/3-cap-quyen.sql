-- =============================================================
-- 瑶瑶书院 · Cấp quyền cho web đọc/ghi các bảng
-- Sửa lỗi "permission denied for table ...".
-- Chạy trong SQL Editor. Chạy lại nhiều lần cũng không sao.
-- Quyền thật sự vẫn do các quy tắc RLS trong file 1 kiểm soát.
-- =============================================================
grant usage on schema public to authenticated;
grant select, insert, update, delete on
  public.classes, public.profiles, public.progress, public.deadlines, public.submissions
  to authenticated;
grant usage, select on all sequences in schema public to authenticated;
grant execute on function public.is_admin(), public.is_staff(), public.my_class(),
  public.can_see_class(text), public.can_see_user(uuid) to authenticated;
-- Khách chưa đăng nhập không đọc được gì
revoke all on public.classes, public.profiles, public.progress, public.deadlines, public.submissions from anon;
