"""Tests for the local Excel-backed database (``src.excel_db``).

The Excel database is a drop-in replacement for the old Supabase
client: it exposes the same chainable query-builder interface
(``db.table('x').select().eq().execute()``), with each table stored
as an .xlsx file under ``data/database/``. These tests run every
operation against a temporary directory so the real database files
are never touched.
"""

from __future__ import annotations

import os

import pytest

from src.excel_db import ExcelDatabase


@pytest.fixture()
def db(tmp_path):
    return ExcelDatabase(str(tmp_path))


class TestTableCreation:
    def test_missing_table_file_is_created_on_first_read(self, db, tmp_path):
        rows = db.table("clients").select("*").execute()
        assert rows.data == []
        assert os.path.exists(tmp_path / "clients.xlsx")


class TestInsertAndSelect:
    def test_insert_then_select_roundtrip(self, db):
        db.table("clients").insert({"name": "acme", "menu_category": "menu_cat_1"}).execute()
        rows = db.table("clients").select("name, menu_category").execute()
        assert rows.data == [{"name": "acme", "menu_category": "menu_cat_1"}]

    def test_insert_applies_schema_defaults(self, db):
        db.table("clients").insert({"name": "acme", "menu_category": "m"}).execute()
        row = db.table("clients").select("version").eq("name", "acme").maybe_single().execute()
        assert row.data["version"] == 1

    def test_auto_id_increments(self, db):
        db.table("menu_history").insert([
            {"client_name": "a", "service_date": "2026-01-05", "slot": "s", "item_base": "x"},
            {"client_name": "a", "service_date": "2026-01-06", "slot": "s", "item_base": "y"},
        ]).execute()
        rows = db.table("menu_history").select("id").execute()
        assert sorted(r["id"] for r in rows.data) == [1, 2]

    def test_json_columns_roundtrip_as_lists(self, db):
        db.table("menu_categories").insert({"name": "cat", "slots": ["a", "b"]}).execute()
        row = db.table("menu_categories").select("slots").eq("name", "cat").maybe_single().execute()
        assert row.data["slots"] == ["a", "b"]

    def test_maybe_single_returns_none_when_no_match(self, db):
        row = db.table("clients").select("name").eq("name", "ghost").maybe_single().execute()
        assert row.data is None


class TestFiltersAndModifiers:
    def _seed(self, db):
        db.table("clients").insert([
            {"name": "beta", "menu_category": "m1"},
            {"name": "alpha", "menu_category": "m2"},
            {"name": "gamma", "menu_category": "m1"},
        ]).execute()

    def test_eq_filter(self, db):
        self._seed(db)
        rows = db.table("clients").select("name").eq("menu_category", "m1").execute()
        assert {r["name"] for r in rows.data} == {"beta", "gamma"}

    def test_in_filter(self, db):
        self._seed(db)
        rows = db.table("clients").select("name").in_("name", ["alpha", "gamma"]).execute()
        assert {r["name"] for r in rows.data} == {"alpha", "gamma"}

    def test_order_and_limit(self, db):
        self._seed(db)
        rows = db.table("clients").select("name").order("name").limit(2).execute()
        assert [r["name"] for r in rows.data] == ["alpha", "beta"]

    def test_gte_filter_on_iso_dates(self, db):
        db.table("menu_history").insert([
            {"client_name": "a", "service_date": "2026-01-01", "slot": "s", "item_base": "old"},
            {"client_name": "a", "service_date": "2026-02-01", "slot": "s", "item_base": "new"},
        ]).execute()
        rows = (
            db.table("menu_history")
            .select("item_base")
            .gte("service_date", "2026-01-15")
            .execute()
        )
        assert [r["item_base"] for r in rows.data] == ["new"]


class TestUpdateDeleteUpsert:
    def test_update_only_touches_filtered_rows(self, db):
        db.table("clients").insert([
            {"name": "a", "menu_category": "m1"},
            {"name": "b", "menu_category": "m1"},
        ]).execute()
        db.table("clients").update({"menu_category": "m2"}).eq("name", "a").execute()
        rows = db.table("clients").select("name, menu_category").order("name").execute()
        assert rows.data[0]["menu_category"] == "m2"
        assert rows.data[1]["menu_category"] == "m1"

    def test_conditional_update_returns_empty_when_stale(self, db):
        """Optimistic concurrency: .eq('version', N) matches nothing when stale."""
        db.table("clients").insert({"name": "a", "menu_category": "m"}).execute()
        result = (
            db.table("clients")
            .update({"version": 99})
            .eq("name", "a")
            .eq("version", 42)  # actual version is 1
            .execute()
        )
        assert result.data == []

    def test_delete_removes_matching_rows(self, db):
        db.table("clients").insert([
            {"name": "a", "menu_category": "m"},
            {"name": "b", "menu_category": "m"},
        ]).execute()
        db.table("clients").delete().eq("name", "a").execute()
        rows = db.table("clients").select("name").execute()
        assert [r["name"] for r in rows.data] == ["b"]

    def test_upsert_updates_existing_pk_row(self, db):
        db.table("app_settings").insert({"key": "k", "value": "v1"}).execute()
        db.table("app_settings").upsert({"key": "k", "value": "v2"}).execute()
        rows = db.table("app_settings").select("*").execute()
        assert rows.data == [{"key": "k", "value": "v2"}]


class TestGetSupabaseCompat:
    def test_get_supabase_returns_shared_excel_database(self, monkeypatch):
        """The old entry point name still works and is a process-wide singleton."""
        import src.db as db_mod
        monkeypatch.setattr(db_mod, "_db_client", None)
        first = db_mod.get_supabase()
        second = db_mod.get_supabase()
        assert isinstance(first, ExcelDatabase)
        assert first is second
