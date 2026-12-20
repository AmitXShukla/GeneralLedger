import os
from datetime import date

import pytest
from sqlalchemy.orm import Session

from erp_gl import JournalEntry, Ledger
from erp_gl import db, statements, fx
from erp_gl.sample_data import build_sample_ledger, build_canada_ledger
from erp_gl.subledger import (Party, CustomerInvoice, CashReceipt, SubLedger, aging_buckets)

GL = build_sample_ledger()


def test_subledger_reconciles_to_control_account():
    gl = Ledger()
    gl.post(JournalEntry(date(2025, 1, 1), "Open").debit("1000", 100).credit("3000", 100))
    ar = SubLedger("Receivables", "1100")
    cafe = Party("C001", "Green Leaf Grocers", "customer", 30)
    ar.post(CustomerInvoice("INV-1", date(2025, 1, 5), cafe, 1000, tax_rate="0.08"), gl)
    ar.post(CustomerInvoice("INV-2", date(2025, 2, 20), cafe, 500), gl)
    ar.post(CashReceipt("RC-1", date(2025, 2, 1), cafe, 1080, applies_to="INV-1"), gl)
    rec = ar.reconcile(gl, date(2025, 3, 31))
    assert rec["difference"] == 0 and float(rec["gl"]) == 500
    items = ar.open_items(date(2025, 4, 30))
    assert aging_buckets(items)["31-60"] == 500


def test_statements_tie_out():
    bs = statements.balance_sheet(GL, date(2025, 12, 31))
    assert bs["Total assets"] == pytest.approx(bs["Liabilities + equity"], abs=0.01)
    cf = statements.cash_flow(GL, date(2025, 1, 1), date(2025, 12, 31))
    assert cf["Net change in cash"] == pytest.approx(cf["Check: change in cash accounts"], abs=0.01)


def test_translation_balances():
    ca = build_canada_ledger()
    rates = fx.sample_rates()
    t = fx.translate_trial_balance(ca, rates, date(2025, 1, 1), date(2025, 12, 31))
    assert round(t.net_usd.sum(), 2) == 0


@pytest.mark.parametrize("url", ["sqlite://"] + ([os.environ["GL_DATABASE_URL"]]
                                                if os.environ.get("GL_DATABASE_URL") else []))
def test_db_round_trip(url):
    gl = build_sample_ledger(months=1)
    engine = db.get_engine(url)
    db.create_schema(engine, drop_first=True)
    with Session(engine) as s:
        db.save_ledger(gl, s)
        back = db.load_ledger(s)
        assert len(back.entries) == len(gl.entries)
        assert back.balance("1000") == gl.balance("1000")
        tb = db.trial_balance_sql(s)
        assert sum(r.net for r in tb) == 0
