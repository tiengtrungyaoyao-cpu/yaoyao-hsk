-- =============================================================
-- 瑶瑶仙门 (HSK) dùng chung tài khoản học viên với 瑶瑶书院 (Boya)
-- Chạy 1 lần trong SQL Editor của dự án Supabase hiện có. Chạy lại cũng không sao.
-- Không đổi gì của web Boya: chỉ thêm bảng tiến độ theo sách.
-- =============================================================

-- Lớp đã có cột book (mặc định 'boya-1'). Web HSK tạo lớp với book = 'hsk-2'.
alter table public.classes add column if not exists book text not null default 'boya-1';

-- Tiến độ học theo từng sách: một học viên học cả Boya lẫn HSK không bị đè tiến độ
create table if not exists public.progress_book(
  user_id uuid not null references public.profiles(id) on delete cascade,
  book text not null,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  primary key(user_id, book)
);

grant select, insert, update on public.progress_book to authenticated;
revoke all on public.progress_book from anon;
alter table public.progress_book enable row level security;

drop policy if exists progress_book_select on public.progress_book;
create policy progress_book_select on public.progress_book for select to authenticated
  using (user_id = auth.uid() or public.can_see_user(user_id));
drop policy if exists progress_book_insert on public.progress_book;
create policy progress_book_insert on public.progress_book for insert to authenticated
  with check (user_id = auth.uid());
drop policy if exists progress_book_update on public.progress_book;
create policy progress_book_update on public.progress_book for update to authenticated
  using (user_id = auth.uid()) with check (user_id = auth.uid());

-- Bài nộp và hạn nộp của web HSK ghi mã buổi kèm sách, ví dụ 'hsk-2:1',
-- nên không trùng với Bài 1 của Boya (không cần đổi bảng).
