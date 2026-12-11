from pathlib import Path

import pytest
from analytics import AnalyticsEngine


@pytest.fixture
def engine():
    path = (
        Path(__file__).resolve().parent
        / "data"
        / "operations.csv"
    )

    return AnalyticsEngine(path)


def test_total_revenue(engine):
    assert engine.total_revenue() == 1110000


def test_total_cost(engine):
    assert engine.total_cost() == 780000


def test_total_profit(engine):
    assert engine.total_profit() == 330000


def test_profit_margin(engine):
    assert engine.profit_margin() == 29.73


def test_most_profitable_department(engine):
    assert engine.most_profitable_department() == ["Sales"]


def test_revenue_growth(engine):
    assert engine.revenue_growth("Jan", "Feb") == 9.43


def test_missing_month(engine):
    with pytest.raises(ValueError):
        engine.revenue_growth("Jan", "Mar")


def test_department_filter(engine):
    result = engine.filter_department("sales")
    assert len(result) == 2

# from analytics import AnalyticsEngine


# def test_total_revenue():

#     data = [
#         {"department": "Sales",
#          "revenue": 100, "cost": 60},

#         {"department": "Operations",
#          "revenue": 200, "cost": 150}
#     ]

#     engine = AnalyticsEngine(data)

#     assert engine.total_revenue() == 300
# def equally_profitable_dept():
#     data = [
#         {"department": "Sales",
#          "revenue": 100, "cost": 60},
    
#         {"department": "Operations",
#          "revenue": 200, "cost": 160}
#     ]
#     engine=AnalyticsEngine(data)
#     assert engine.most_profitable_department()==["Sales","Operations"]

# def all_dept_making_loss():
#     data = [
#         {"department": "Sales",
#          "revenue": 100, "cost": 160},
    
#         {"department": "Operations",
#          "revenue": 200, "cost": 250}
#     ]

#     engine=AnalyticsEngine(data)
#     # print(engine.most_profitable_department())
#     assert engine.most_profitable_department()==["Operations"]

# test_total_revenue()
# equally_profitable_dept()
# all_dept_making_loss()
# print("All tests passed!")