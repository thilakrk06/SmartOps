from pathlib import Path
from analytics import AnalyticsEngine


def main():

    base_dir = Path(__file__).resolve().parent
    file_path = base_dir / "data" / "operations.csv"

    engine = AnalyticsEngine(file_path)

    print("Revenue:", engine.total_revenue())
    print("Cost:", engine.total_cost())
    print("Profit:", engine.total_profit())
    print("Margin:", engine.profit_margin())
    print(engine.department_summary())
    print(engine.monthly_summary())

    print(
        "Best departments:",
        engine.most_profitable_department()
    )

    print(
        "Revenue growth:",
        engine.revenue_growth("Jan", "Feb")
    )


if __name__ == "__main__":
    main()