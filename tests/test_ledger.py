from datetime import date
from decimal import Decimal
import sqlite3

import pytest

from erp_gl import JournalEntry, Ledger, UnbalancedEntryError, PeriodClosedError, money
from erp_gl.sample_data import build_sample_ledger
from erp_gl.store import connect, save_ledger, load_ledger


def test_money_rounds_to_cents():
    assert money(0.1) + money(0.2) == Decimal("0.30")
    assert money("10.005") == Decimal("10.01")


def test_unbalanced_entry_is_rejected():
    gl = Ledger()
    e = JournalEntry(date(2025, 1, 5), "Bad entry").debit("1000", 100).credit("4000", 90)
    with pytest.raises(UnbalancedEntryError):
        gl.post(e)
    assert gl.entries == []


def test_unknown_account_is_rejected():
    gl = Ledger()
    e = JournalEntry(date(2025, 1, 5), "Typo").debit("9999", 10).credit("4000", 10)
    with pytest.raises(ValueError):
        gl.post(e)


def test_balances_follow_normal_side():
    gl = Ledger()
    gl.post(JournalEntry(date(2025, 1, 5), "Sale").debit("1000", 500).credit("4000", 500))
    assert gl.balance("1000") == Decimal("500.00")
    assert gl.balance("4000") == Decimal("500.00")


def test_sample_ledger_trial_balance_balances():
    gl = build_sample_ledger(months=3)
    tb = gl.trial_balance()
    assert round(tb.debit.sum(), 2) == round(tb.credit.sum(), 2)


def test_close_period_zeroes_income_accounts_and_locks():
    gl = build_sample_ledger(months=2)
    gl.close_period("2025-01")
    lines = gl.lines_frame()
    jan = lines[(lines.period == "2025-01") & lines.account_type.isin(["revenue", "expense"])]
    assert round((jan.debit - jan.credit).sum(), 2) == 0
    with pytest.raises(PeriodClosedError):
        gl.post(JournalEntry(date(2025, 1, 20), "Late").debit("6300", 1).credit("1000", 1))


def test_sqlite_round_trip():
    gl = build_sample_ledger(months=1)
    con = connect()
    save_ledger(gl, con)
    back = load_ledger(con)
    assert len(back.entries) == len(gl.entries)
    assert back.balance("1000") == gl.balance("1000")
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO journal_line VALUES (1, 99, 'NOPE', NULL, NULL, 100, 0, '')")


def test_new_entries_after_load_get_fresh_ids():
    gl = build_sample_ledger(months=1)
    con = connect()
    save_ledger(gl, con)
    back = load_ledger(con)
    new = JournalEntry(date(2025, 1, 31), "New").debit("6300", 5).credit("1000", 5)
    assert new.entry_id > max(e.entry_id for e in back.entries)


def test_reverse_cancels_entry():
    gl = Ledger()
    e = gl.post(JournalEntry(date(2025, 3, 1), "Oops").debit("6300", 250).credit("1000", 250))
    gl.reverse(e, date(2025, 3, 2), "wrong account")
    assert gl.balance("6300") == 0 and gl.balance("1000") == 0
