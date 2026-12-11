
import pandas as pd
from pathlib import Path


class AnalyticsEngine:

    def __init__(self, file_path: str | Path):

        self.df = pd.read_csv(file_path)

        required_columns = {
            "department",
            "month",
            "revenue",
            "cost"
        }

        if not required_columns.issubset(
            self.df.columns
        ):
            raise ValueError(
                "Required columns are missing"
            )

        if self.df[list(required_columns)].isna().any().any():
            raise ValueError(
                "Dataset contains missing values"
            )

        for column in ["revenue", "cost"]:
            self.df[column] = pd.to_numeric(
                self.df[column],
                errors="raise"
            )

        self.df["profit"] = (
            self.df["revenue"] - self.df["cost"]
        )

    def total_revenue(self):
        return int(self.df["revenue"].sum())

    def total_cost(self):
        return int(self.df["cost"].sum())

    def total_profit(self):
        return self.total_revenue()-self.total_cost()

    def profit_margin(self):
        revenue=self.total_revenue()
        if revenue==0:
            return None
        return round((self.total_profit()/revenue)*100,2)

    def department_summary(self):
        summary=self.df.groupby("department",as_index=False).agg({
            "revenue":"sum",
            "cost":"sum",
            "profit":"sum"
        })
        return summary

    def monthly_summary(self):
        summary=self.df.groupby("month",as_index=False).agg({
            "revenue":"sum",
            "cost":"sum",
            "profit":"sum"
        })
        # Arrange months chronologically
        month_number = pd.to_datetime(
            summary["month"],
            format="%b"
        ).dt.month

        summary = summary.assign(
            month_number=month_number
        )
        return (summary.sort_values("month_number")
        .drop(columns="month_number")
        .reset_index(drop=True))

    def filter_department(self, department: str):
        # return self.df[self.df["department"]==department]

        #case insensitive filtering
        department = department.strip().casefold()

        mask = (
            self.df["department"]
            .str.strip()
            .str.casefold()
            == department
        )

        return self.df.loc[mask].copy()

    def most_profitable_department(self):
        dept_profits=self.df.groupby("department",as_index=False)["profit"].sum()
        return dept_profits.loc[dept_profits["profit"]==dept_profits["profit"].max(),"department"].tolist()
        
    def revenue_growth(
        self,
        previous_month: str,
        current_month: str
    ):
        # cur_rev=self.df[self.df["month"]==current_month]["revenue"].sum()
        # prev_rev=self.df[self.df["month"]==previous_month]["revenue"].sum()

        # improvement in edge case 
        previous = self.df[self.df["month"] == previous_month]
        current = self.df[self.df["month"] == current_month]

        if previous.empty or current.empty:
            raise ValueError("Requested month is unavailable")

        prev_rev = previous["revenue"].sum()
        cur_rev = current["revenue"].sum()

        if prev_rev == 0:
            return None

        return float(round((cur_rev - prev_rev) / prev_rev * 100,2))

# BASE_DIR=Path(__file__).resolve().parent
# file_path=BASE_DIR/"data"/"operations.csv"
# engine=AnalyticsEngine(file_path)
# print("Revenue:", type(engine.total_revenue()))
# print("Cost:", type(engine.total_cost()))
# print("Profit:", type(engine.total_profit()))
# print("Margin:", type(engine.profit_margin()))
# print("Department Summary:\n", type(engine.department_summary()))
# print("Monthly Summary:\n", type(engine.monthly_summary()))
# print("Data of sales department:\n", type(engine.filter_department("sales")))
# print("Most profitable departments are:", type(engine.most_profitable_department()))
# print("Revenue Growth:", type(engine.revenue_growth("Jan","Feb")))

# class AnalyticsEngine:

#     def __init__(self, data):
#         self.data = data

#     def total_revenue(self):
#         return sum(record["revenue"] for record in self.data)

#     def total_cost(self):
#         return sum(record["cost"] for record in self.data)

#     def total_profit(self):
#         return self.total_revenue() - self.total_cost()

#     def profit_margin(self):
#         revenue = self.total_revenue()

#         if revenue == 0:
#             return None

#         return round(self.total_profit() / revenue * 100, 2)

#     def most_profitable_department(self):
        # max_profit = float("-inf")
        # departments = []

        # for record in self.data:

        #     profit = record["revenue"] - record["cost"]
        #     print(profit)
        #     if profit > max_profit:
        #         max_profit = profit
        #         departments = [record["department"]]

        #     elif profit == max_profit:
        #         departments.append(record["department"])

        # return departments