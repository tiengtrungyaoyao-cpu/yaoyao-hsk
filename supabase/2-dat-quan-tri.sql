-- =============================================================
-- 瑶瑶书院 · Đặt tài khoản của cô làm QUẢN TRỊ
-- Làm SAU KHI cô đã đăng ký tài khoản trên web bằng mã lớp GIAOVIEN.
-- Thay email_cua_co@gmail.com bằng email cô dùng để đăng ký, rồi bấm Run.
-- =============================================================
update public.profiles
set role = 'admin'
where id = (select id from auth.users where email = 'email_cua_co@gmail.com');

-- Kiểm tra: dòng kết quả phải hiện role = admin
select p.name, u.email, p.role
from public.profiles p join auth.users u on u.id = p.id
where p.role = 'admin';
