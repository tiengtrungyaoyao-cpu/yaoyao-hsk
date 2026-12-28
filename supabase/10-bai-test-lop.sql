-- =============================================================
-- Bài test trên lớp (sau mỗi 5 bài) · dùng chung web Boya và web HSK
-- Chạy 1 lần trong SQL Editor. Chạy lại cũng không sao. Không xoá dữ liệu nào.
-- Học viên làm test chỉ cần điền TÊN và MÃ LỚP, không cần đăng nhập.
-- Học viên không đọc được bài của người khác; chỉ cô (và giáo viên phụ trách lớp) xem được.
-- =============================================================
create table if not exists public.yy_test_mo(
  class_code text not null references public.classes(code) on delete cascade on update cascade,
  book text not null,
  test int not null,
  mo boolean not null default false,
  updated_at timestamptz not null default now(),
  primary key(class_code, book, test)
);
create table if not exists public.yy_test_bai(
  id uuid primary key,
  class_code text not null references public.classes(code) on delete cascade on update cascade,
  book text not null,
  test int not null,
  name text not null,
  user_id uuid,
  ans jsonb not null default '{}'::jsonb,
  score numeric(5,2),
  chinh jsonb not null default '{}'::jsonb,
  started_at timestamptz not null default now(),
  saved_at timestamptz not null default now(),
  submitted_at timestamptz
);
create index if not exists yy_test_bai_idx on public.yy_test_bai(class_code, book, test);

revoke all on public.yy_test_mo, public.yy_test_bai from anon, authenticated;
grant select, insert, update on public.yy_test_mo to authenticated;
grant select, delete on public.yy_test_bai to authenticated;
grant update (chinh, name) on public.yy_test_bai to authenticated;
alter table public.yy_test_mo enable row level security;
alter table public.yy_test_bai enable row level security;
drop policy if exists yy_test_mo_gv on public.yy_test_mo;
create policy yy_test_mo_gv on public.yy_test_mo for all to authenticated
  using (public.is_staff() and public.can_see_class(class_code)) with check (public.is_staff() and public.can_see_class(class_code));
drop policy if exists yy_test_bai_xem on public.yy_test_bai;
create policy yy_test_bai_xem on public.yy_test_bai for select to authenticated using (public.is_staff() and public.can_see_class(class_code));
drop policy if exists yy_test_bai_sua on public.yy_test_bai;
create policy yy_test_bai_sua on public.yy_test_bai for update to authenticated
  using (public.is_staff() and public.can_see_class(class_code)) with check (public.is_staff() and public.can_see_class(class_code));
drop policy if exists yy_test_bai_xoa on public.yy_test_bai;
create policy yy_test_bai_xoa on public.yy_test_bai for delete to authenticated using (public.is_staff() and public.can_see_class(class_code));

-- Vào làm bài: mã lớp phải đúng và cô đang mở bài test đó cho lớp
create or replace function public.yy_test_vao(p_id uuid, p_book text, p_test int, p_name text, p_class text) returns timestamptz
language plpgsql security definer set search_path = public as $$
declare c text := upper(trim(p_class)); n text := left(trim(regexp_replace(p_name, '\s+', ' ', 'g')), 40); t timestamptz;
begin
  if length(n) < 2 then raise exception 'THIEU_TEN'; end if;
  if not exists(select 1 from classes where code = c and code <> 'GIAOVIEN') then raise exception 'MA_LOP_SAI'; end if;
  if not exists(select 1 from yy_test_mo where class_code = c and book = p_book and test = p_test and mo) then raise exception 'CHUA_MO'; end if;
  if (select count(*) from yy_test_bai where class_code = c and started_at > now() - interval '1 day') > 400 then raise exception 'QUA_NHIEU'; end if;
  insert into yy_test_bai(id, class_code, book, test, name, user_id) values (p_id, c, p_book, p_test, n, auth.uid())
    on conflict (id) do nothing returning started_at into t;
  if t is null then raise exception 'DA_CO'; end if;
  return t;
end $$;

-- Lưu bài đang làm / nộp bài. Mã bài (uuid) chỉ máy của học viên đó biết. Nộp rồi thì không sửa được nữa.
create or replace function public.yy_test_luu(p_id uuid, p_ans jsonb, p_score numeric, p_nop boolean) returns boolean
language plpgsql security definer set search_path = public as $$
begin
  if octet_length(p_ans::text) > 20000 then raise exception 'QUA_DAI'; end if;
  update yy_test_bai set ans = p_ans, score = least(100, greatest(0, p_score)), saved_at = now(),
    submitted_at = case when p_nop then now() else null end
  where id = p_id and submitted_at is null and started_at > now() - interval '1 day';
  return found;
end $$;
revoke all on function public.yy_test_vao(uuid, text, int, text, text), public.yy_test_luu(uuid, jsonb, numeric, boolean) from public;
grant execute on function public.yy_test_vao(uuid, text, int, text, text), public.yy_test_luu(uuid, jsonb, numeric, boolean) to anon, authenticated;
