from src.manager import Manager
from src.models import Parameters


def test_tenants_total_due_equals_apartment_costs():
    manager = Manager(Parameters())
    settlement = manager.get_settlement("apart-polanka", 2025, 1)
    tenants_settlements = manager.create_tenants_settlements(settlement)

    assert sum(t.total_due_pln for t in tenants_settlements) == settlement.total_due_pln


def test_annual_report():
    manager = Manager(Parameters())
    report = manager.get_annual_report(2025)

    assert report["year"] == 2025
    assert report["total_costs_pln"] == 910.0
    assert report["total_revenue_pln"] == 7500.0
    assert report["net_pln"] == 6590.0
