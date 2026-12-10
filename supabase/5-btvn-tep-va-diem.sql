-- =============================================================
-- 瑶瑶书院 · BTVN: nộp nhiều tệp (ảnh, video, ghi âm, PDF, Word) và điểm theo thang 10
-- Chạy trong SQL Editor. Chạy lại nhiều lần cũng không sao.
-- =============================================================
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
