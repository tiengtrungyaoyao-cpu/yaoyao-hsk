-- =============================================================
-- Khu YCT Thiếu nhi: biệt danh từng bé (không mật khẩu) + rồng chung của lớp.
-- Chạy 1 lần trong SQL Editor (sau tệp 9). Chạy lại cũng không sao. Không xoá dữ liệu nào.
-- Bé chỉ đọc/ghi được qua các hàm dưới đây và phải biết mã lớp; cô xem và sửa danh sách lớp của mình.
-- Chỉ lưu biệt danh, số sao và linh thú; không lưu họ tên, tuổi hay giọng nói.
-- =============================================================
create table if not exists public.yct_be(
  id uuid primary key default gen_random_uuid(),
  class_code text not null references public.classes(code) on delete cascade on update cascade,
  ten text not null check (char_length(ten) between 1 and 24),
  data jsonb not null default '{}'::jsonb,
  sao int not null default 0,
  cap_nhat timestamptz,
  created_at timestamptz not null default now(),
  unique (class_code, ten)
);
create table if not exists public.yct_rong(
  class_code text primary key references public.classes(code) on delete cascade on update cascade,
  sao int not null default 0
);
alter table public.yct_be enable row level security;
alter table public.yct_rong enable row level security;
revoke all on public.yct_be, public.yct_rong from anon;
grant select, insert, update, delete on public.yct_be to authenticated;
grant select on public.yct_rong to authenticated;

create or replace function public.yct_co_lop(p_code text) returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin() or (public.is_staff() and exists(select 1 from classes where code = p_code and teacher_id = auth.uid()))
$$;
revoke all on function public.yct_co_lop(text) from public;
grant execute on function public.yct_co_lop(text) to authenticated;
drop policy if exists yct_be_co on public.yct_be;
create policy yct_be_co on public.yct_be for all to authenticated
  using (public.yct_co_lop(class_code)) with check (public.yct_co_lop(class_code));
drop policy if exists yct_rong_co on public.yct_rong;
create policy yct_rong_co on public.yct_rong for select to authenticated using (public.yct_co_lop(class_code));

create or replace function public.yct_tong_rong(p_code text) returns int
language sql stable security definer set search_path = public as $$
  select (coalesce((select sum(sao) from yct_be where class_code = p_code), 0)
        + coalesce((select sao from yct_rong where class_code = p_code), 0))::int
$$;
revoke all on function public.yct_tong_rong(text) from public, anon, authenticated;

-- danh sách biệt danh của lớp + tổng sao nuôi rồng
create or replace function public.yct_be_ds(p_code text) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'be', coalesce((select jsonb_agg(jsonb_build_object('id', b.id, 'ten', b.ten) order by b.ten) from yct_be b where b.class_code = c.code), '[]'::jsonb),
    'rong', public.yct_tong_rong(c.code))
  from classes c where c.code = upper(trim(p_code)) and c.book like 'yct-%'
$$;
create or replace function public.yct_be_lay(p_code text, p_id uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select b.data from yct_be b join classes c on c.code = b.class_code
  where b.id = p_id and c.code = upper(trim(p_code)) and c.book like 'yct-%'
$$;
-- lưu tiến độ một cuốn của bé
create or replace function public.yct_be_luu(p_code text, p_id uuid, p_book text, p_data jsonb, p_sao int) returns void
language plpgsql security definer set search_path = public as $$
begin
  if p_book !~ '^yct-[1-6]$' or jsonb_typeof(p_data) <> 'object' or pg_column_size(p_data) > 40000 then
    raise exception 'Dữ liệu không hợp lệ';
  end if;
  update yct_be b set data = b.data || jsonb_build_object(p_book, p_data),
    sao = least(greatest(p_sao, 0), 3000), cap_nhat = now()
  from classes c where b.id = p_id and c.code = b.class_code and c.code = upper(trim(p_code)) and c.book like 'yct-%';
end $$;
-- cô góp sao Lôi Đài cho rồng của lớp
create or replace function public.yct_rong_gop(p_code text, p_sao int) returns int
language plpgsql security definer set search_path = public as $$
begin
  if not public.yct_co_lop(p_code) then raise exception 'Không phải lớp của cô'; end if;
  insert into yct_rong(class_code, sao) values (p_code, least(greatest(p_sao, 0), 200))
  on conflict (class_code) do update set sao = yct_rong.sao + excluded.sao;
  return public.yct_tong_rong(p_code);
end $$;
revoke all on function public.yct_be_ds(text), public.yct_be_lay(text, uuid), public.yct_be_luu(text, uuid, text, jsonb, int), public.yct_rong_gop(text, int) from public;
grant execute on function public.yct_be_ds(text), public.yct_be_lay(text, uuid), public.yct_be_luu(text, uuid, text, jsonb, int) to anon, authenticated;
grant execute on function public.yct_rong_gop(text, int) to authenticated;
