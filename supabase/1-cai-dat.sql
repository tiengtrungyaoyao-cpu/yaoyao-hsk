-- =============================================================
-- 瑶瑶书院 · Cài đặt cơ sở dữ liệu (chạy 1 lần trong SQL Editor)
-- Chạy lại nhiều lần cũng không sao: không xoá dữ liệu cũ.
-- =============================================================

-- ---------- Bảng ----------
create table if not exists public.classes(
  code text primary key check (code ~ '^[A-Z0-9-]{3,20}$'),
  name text not null default '',
  book text not null default 'boya-1',
  teacher_id uuid references auth.users(id) on delete set null,
  created_at timestamptz not null default now()
);

create table if not exists public.profiles(
  id uuid primary key references auth.users(id) on delete cascade,
  name text not null default '',
  class_code text references public.classes(code) on update cascade,
  role text not null default 'student' check (role in ('student','teacher','admin')),
  active boolean not null default true,
  contact text not null default '',
  created_at timestamptz not null default now()
);

create table if not exists public.progress(
  user_id uuid primary key references public.profiles(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

create table if not exists public.deadlines(
  class_code text not null references public.classes(code) on delete cascade on update cascade,
  lesson text not null,
  hall text not null default 'thanh-dang',
  due_at timestamptz not null,
  primary key(class_code, lesson, hall)
);

create table if not exists public.submissions(
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references public.profiles(id) on delete cascade,
  lesson text not null,
  hall text not null default 'thanh-dang',
  answers jsonb not null default '{}'::jsonb,
  auto_score int,
  auto_total int,
  photo_path text,
  submitted_at timestamptz not null default now(),
  status text not null default 'submitted' check (status in ('submitted','returned','redo')),
  teacher_score text,
  teacher_note text,
  graded_by uuid references auth.users(id),
  returned_at timestamptz
);
create index if not exists submissions_user_idx on public.submissions(user_id, lesson);

-- ---------- Hàm kiểm tra quyền ----------
create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select role = 'admin' from profiles where id = auth.uid()), false)
$$;

create or replace function public.is_staff() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select role in ('teacher','admin') from profiles where id = auth.uid()), false)
$$;

create or replace function public.my_class() returns text
language sql stable security definer set search_path = public as $$
  select class_code from profiles where id = auth.uid()
$$;

-- Giáo viên phụ trách lớp, hoặc quản trị
create or replace function public.can_see_class(c text) returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin()
      or exists(select 1 from classes where code = c and teacher_id = auth.uid())
$$;

-- Giáo viên của lớp mà học viên đó đang học, hoặc quản trị
create or replace function public.can_see_user(u uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin()
      or exists(select 1 from profiles p join classes c on c.code = p.class_code
                where p.id = u and c.teacher_id = auth.uid())
$$;

-- ---------- Tạo hồ sơ khi đăng ký (bắt buộc mã lớp đúng) ----------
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

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- Học viên không tự đổi vai trò, trạng thái khoá hay lớp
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
  return new;
end $$;
drop trigger if exists guard_profile on public.profiles;
create trigger guard_profile before update on public.profiles
  for each row execute function public.guard_profile();

-- Bài nộp mới: luôn ở trạng thái "đã nộp", không tự điền điểm; không nộp trùng
create or replace function public.guard_submission() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then return new; end if;
  new.user_id := auth.uid();
  new.status := 'submitted';
  new.submitted_at := now();
  new.teacher_score := null; new.teacher_note := null;
  new.graded_by := null; new.returned_at := null;
  if exists(select 1 from submissions s where s.user_id = new.user_id and s.lesson = new.lesson
            and s.hall = new.hall and s.status in ('submitted','returned')) then
    raise exception 'DA_NOP';
  end if;
  return new;
end $$;
drop trigger if exists guard_submission on public.submissions;
create trigger guard_submission before insert on public.submissions
  for each row execute function public.guard_submission();

alter table public.profiles add column if not exists contact text not null default '';

-- ---------- Cấp quyền bảng cho người đã đăng nhập ----------
grant usage on schema public to authenticated;
grant select, insert, update, delete on
  public.classes, public.profiles, public.progress, public.deadlines, public.submissions
  to authenticated;
grant usage, select on all sequences in schema public to authenticated;
grant execute on function public.is_admin(), public.is_staff(), public.my_class(),
  public.can_see_class(text), public.can_see_user(uuid) to authenticated;
-- Khách chưa đăng nhập không đọc được gì
revoke all on public.classes, public.profiles, public.progress, public.deadlines, public.submissions from anon;

-- ---------- Bật bảo mật từng dòng (RLS) ----------
alter table public.classes     enable row level security;
alter table public.profiles    enable row level security;
alter table public.progress    enable row level security;
alter table public.deadlines   enable row level security;
alter table public.submissions enable row level security;

-- classes
drop policy if exists classes_select on public.classes;
create policy classes_select on public.classes for select to authenticated
  using (code = public.my_class() or public.is_staff());
drop policy if exists classes_insert on public.classes;
create policy classes_insert on public.classes for insert to authenticated
  with check (public.is_staff() and (teacher_id = auth.uid() or public.is_admin()));
drop policy if exists classes_update on public.classes;
create policy classes_update on public.classes for update to authenticated
  using (public.can_see_class(code)) with check (public.can_see_class(code));
drop policy if exists classes_delete on public.classes;
create policy classes_delete on public.classes for delete to authenticated
  using (public.can_see_class(code));

-- profiles
drop policy if exists profiles_select on public.profiles;
create policy profiles_select on public.profiles for select to authenticated
  using (id = auth.uid() or public.can_see_user(id));
drop policy if exists profiles_update on public.profiles;
create policy profiles_update on public.profiles for update to authenticated
  using (id = auth.uid() or public.can_see_user(id))
  with check (id = auth.uid() or public.can_see_user(id) or public.is_admin());

-- progress
drop policy if exists progress_select on public.progress;
create policy progress_select on public.progress for select to authenticated
  using (user_id = auth.uid() or public.can_see_user(user_id));
drop policy if exists progress_insert on public.progress;
create policy progress_insert on public.progress for insert to authenticated
  with check (user_id = auth.uid());
drop policy if exists progress_update on public.progress;
create policy progress_update on public.progress for update to authenticated
  using (user_id = auth.uid()) with check (user_id = auth.uid());

-- deadlines
drop policy if exists deadlines_select on public.deadlines;
create policy deadlines_select on public.deadlines for select to authenticated
  using (class_code = public.my_class() or public.can_see_class(class_code));
drop policy if exists deadlines_write on public.deadlines;
create policy deadlines_write on public.deadlines for all to authenticated
  using (public.can_see_class(class_code)) with check (public.can_see_class(class_code));

-- submissions
drop policy if exists submissions_select on public.submissions;
create policy submissions_select on public.submissions for select to authenticated
  using (user_id = auth.uid() or public.can_see_user(user_id));
drop policy if exists submissions_insert on public.submissions;
create policy submissions_insert on public.submissions for insert to authenticated
  with check (user_id = auth.uid());
drop policy if exists submissions_update on public.submissions;
create policy submissions_update on public.submissions for update to authenticated
  using (public.is_staff() and public.can_see_user(user_id))
  with check (public.is_staff() and public.can_see_user(user_id));

-- ---------- Kho ảnh bài nộp (riêng tư) ----------
insert into storage.buckets(id, name, public, file_size_limit, allowed_mime_types)
values ('homework', 'homework', false, 5242880, array['image/jpeg','image/png','image/webp','audio/webm','audio/mp4','audio/mpeg'])
on conflict (id) do nothing;

drop policy if exists hw_upload_own on storage.objects;
create policy hw_upload_own on storage.objects for insert to authenticated
  with check (bucket_id = 'homework' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists hw_read on storage.objects;
create policy hw_read on storage.objects for select to authenticated
  using (bucket_id = 'homework' and (
    (storage.foldername(name))[1] = auth.uid()::text
    or exists(select 1 from public.profiles p
              where p.id::text = (storage.foldername(objects.name))[1] and public.can_see_user(p.id))));

-- ---------- Lớp dành cho giáo viên đăng ký tài khoản ----------
insert into public.classes(code, name) values ('GIAOVIEN', 'Tài khoản giáo viên')
on conflict (code) do nothing;

-- ---------- BTVN: nhiều tệp và điểm thang 10 ----------
alter table public.submissions add column if not exists files jsonb not null default '[]'::jsonb;
alter table public.submissions add column if not exists final_score numeric(4,2) check (final_score between 0 and 10);

-- Bài nộp mới: học viên không tự điền điểm
create or replace function public.guard_submission() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then return new; end if;
  new.user_id := auth.uid();
  new.status := 'submitted';
  new.submitted_at := now();
  new.teacher_score := null; new.teacher_note := null; new.final_score := null;
  new.graded_by := null; new.returned_at := null;
  if exists(select 1 from submissions s where s.user_id = new.user_id and s.lesson = new.lesson
            and s.hall = new.hall and s.status in ('submitted','returned')) then
    raise exception 'DA_NOP';
  end if;
  return new;
end $$;

-- Kho tệp bài nộp: tối đa 50 MB mỗi tệp (giới hạn của gói miễn phí)
update storage.buckets
set file_size_limit = 52428800,
    allowed_mime_types = array['image/jpeg','image/png','image/webp','image/heic','image/heif',
      'video/mp4','video/quicktime','video/webm','video/3gpp','video/x-m4v',
      'audio/webm','audio/mp4','audio/mpeg','audio/m4a','audio/x-m4a','audio/wav','audio/aac',
      'application/pdf','application/msword',
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document']
where id = 'homework';
