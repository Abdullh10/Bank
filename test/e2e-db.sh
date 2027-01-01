#!/usr/bin/env bash
# يجهّز قاعدة PostgreSQL محلية نظيفة لاختبار test/supabase-e2e.mjs (يحذف القاعدة المسماة إن وُجدت ثم ينشئها).
# التشغيل: bash test/e2e-db.sh postgres://postgres@localhost:54329 sbtest
set -euo pipefail
server=${1:?رابط الخادم دون اسم القاعدة}; db=${2:-sbtest}
case "$server" in *@localhost:*|*@127.0.0.1:*) ;; *) echo 'للخادم المحلي فقط (localhost)' >&2; exit 1;; esac
cd "$(dirname "$0")/../supabase"
run() { PGOPTIONS='-c client_min_messages=warning' psql -q -v ON_ERROR_STOP=1 "$@"; }
run "$server/postgres" -c "drop database if exists \"$db\"" -c "create database \"$db\""
run "$server/$db" <<'SQL'
do $$ declare r text; begin
  foreach r in array array['anon', 'authenticated', 'service_role'] loop
    if not exists (select 1 from pg_roles where rolname = r) then execute format('create role %I', r); end if;
  end loop; end $$;
create schema auth;
create extension if not exists pgcrypto;
create table auth.users (id uuid primary key default gen_random_uuid(), email text unique, raw_user_meta_data jsonb default '{}',
  created_at timestamptz default now(), last_sign_in_at timestamptz);
create function auth.uid() returns uuid language sql stable as $$
  select nullif(coalesce(nullif(current_setting('request.jwt.claim.sub', true), ''), nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'sub'), '')::uuid $$;
grant usage on schema auth, public to anon, authenticated;
grant execute on function auth.uid() to anon, authenticated;
SQL
for f in schema.sql seed/0*.sql seed-tahsili/0*.sql; do run "$server/$db" -f "$f" > /dev/null; done
echo "جاهزة: $server/$db"
