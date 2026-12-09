
import numpy as np
from pathlib import Path

# 1. LOAD SALES DATA
def load_sales_data():
    data_dir = Path(__file__).resolve().parent / "data"

    # Read product details
    product_data = np.genfromtxt(
        data_dir / "products.csv",
        delimiter=",",
        skip_header=1,
        dtype=str,
        ndmin=2
    )

    products = product_data[:, 0]
    prices = product_data[:, 1].astype(int)
    costs = product_data[:, 2].astype(int)

     # Read sales records
    sales_data = np.genfromtxt(
        data_dir / "sales_data.csv",
        delimiter=",",
        skip_header=1,
        dtype=str,
        ndmin=2
    )
    days = sales_data[:,0]
    quantities = sales_data[:,1:].astype(int)

    # Verify the sales columns match the products
    header = np.genfromtxt(
        data_dir / "sales_data.csv",
        delimiter=",",
        dtype=str,
        max_rows=1
    )

    if not np.array_equal(header[1:], products):
        raise ValueError("Sales column do not match product order")
    
    return products,days,prices,costs,quantities


# 2. REVENUE ANALYSIS
def calculate_revenue(quantities, prices):

    revenue_matrix = quantities * prices

    daily_revenue = np.sum(revenue_matrix, axis=1)
    product_revenue = np.sum(revenue_matrix, axis=0)
    total_revenue = np.sum(revenue_matrix)

    return {
        "revenue_matrix": revenue_matrix,
        "daily_revenue": daily_revenue,
        "product_revenue": product_revenue,
        "total_revenue": total_revenue
    }


# 3. PROFIT ANALYSIS
def calculate_profit(quantities, prices, costs, total_revenue):

    profit_per_unit = prices - costs
    profit_matrix = quantities * profit_per_unit

    daily_profit = np.sum(profit_matrix, axis=1)
    product_profit = np.sum(profit_matrix, axis=0)
    total_profit = np.sum(profit_matrix)

    profit_margin = (
        total_profit / total_revenue * 100
        if total_revenue != 0 else 0.0
    )

    return {
        "profit_per_unit": profit_per_unit,
        "profit_matrix": profit_matrix,
        "daily_profit": daily_profit,
        "product_profit": product_profit,
        "total_profit": total_profit,
        "profit_margin": profit_margin
    }


# 4. PRODUCT PERFORMANCE
def analyze_product_performance(
    products, product_revenue, product_profit
):

    highest_weekly_revenue = products[
        np.argmax(product_revenue)
    ]

    lowest_gross_profit = products[
        np.argmin(product_profit)
    ]

    sort_gross_profit = np.argsort(product_profit)[::-1]
    ranked_products = products[sort_gross_profit]

    each_product_margin = np.divide(
        product_profit,
        product_revenue,
        out=np.zeros_like(product_revenue, dtype=float),
        where=product_revenue != 0
    ) * 100

    highest_margin_product = products[
        np.argmax(each_product_margin)
    ]

    high_revenue_products = products[
        product_revenue > 50000
    ]

    return {
        "highest_weekly_revenue": highest_weekly_revenue,
        "lowest_gross_profit": lowest_gross_profit,
        "ranked_products": ranked_products,
        "each_product_margin": each_product_margin,
        "highest_margin_product": highest_margin_product,
        "high_revenue_products": high_revenue_products
    }


# 5. DAILY PERFORMANCE
def analyze_daily_performance(days, daily_revenue, daily_profit):

    daily_revenue_average = np.mean(daily_revenue)
    std_daily_revenue = np.std(daily_revenue)

    highest_revenue_day = days[
        np.argmax(daily_revenue)
    ]

    gross_profit_day = days[
        np.argmax(daily_profit)
    ]

    daily_growth_pct = np.divide(
        np.diff(daily_revenue),
        daily_revenue[:-1],
        out=np.zeros(len(daily_revenue) - 1, dtype=float),
        where=daily_revenue[:-1] != 0
    ) * 100

    above_avg_days = days[
        daily_revenue > daily_revenue_average
    ]

    return {
        "daily_revenue_average": daily_revenue_average,
        "std_daily_revenue": std_daily_revenue,
        "highest_revenue_day": highest_revenue_day,
        "gross_profit_day": gross_profit_day,
        "daily_growth_pct": daily_growth_pct,
        "above_avg_days": above_avg_days
    }


# 6. BUSINESS INSIGHTS
def generate_business_insights(
    products, product_revenue, product_profit, total_revenue
):

    contribution_product = (
        product_revenue / total_revenue * 100
        if total_revenue != 0
        else np.zeros_like(product_revenue, dtype=float)
    )

    avg_weekly_profit = np.mean(product_profit)

    product_labels = np.where(
        product_profit > avg_weekly_profit,
        "Strong",
        "Needs Review"
    )

    highest_product_percentage = products[
        np.argmax(contribution_product)
    ]

    return {
        "contribution_product": contribution_product,
        "avg_weekly_profit": avg_weekly_profit,
        "product_labels": product_labels,
        "highest_product_percentage": highest_product_percentage
    }


# 7. COMBINE ALL ANALYTICS
def analyze_sales(products, days, prices, costs, quantities):

    revenue = calculate_revenue(quantities, prices)

    profit = calculate_profit(
        quantities, prices, costs,
        revenue["total_revenue"]
    )

    product_performance = analyze_product_performance(
        products,
        revenue["product_revenue"],
        profit["product_profit"]
    )

    daily_performance = analyze_daily_performance(
        days,
        revenue["daily_revenue"],
        profit["daily_profit"]
    )

    insights = generate_business_insights(
        products,
        revenue["product_revenue"],
        profit["product_profit"],
        revenue["total_revenue"]
    )

    # Merge all dictionaries into one report
    return {
        **revenue,
        **profit,
        **product_performance,
        **daily_performance,
        **insights
    }


# 8. PRINT SUMMARY
def print_summary(report):

    print("\n========== BUSINESS SUMMARY ==========")

    print(f"Total Revenue: ₹{report['total_revenue']:,.2f}")
    print(f"Total Profit: ₹{report['total_profit']:,.2f}")
    print(f"Profit Margin: {report['profit_margin']:.2f}%")

    print("Best Revenue Product:", report["highest_weekly_revenue"])
    print("Lowest Profit Product:", report["lowest_gross_profit"])
    print("Highest Margin Product:", report["highest_margin_product"])
    print("Highest Revenue Day:", report["highest_revenue_day"])
    print("Highest Profit Day:", report["gross_profit_day"])

    print("Ranked Products:", report["ranked_products"])
    print("Above Average Days:", report["above_avg_days"])

    print("======================================\n")


def export_report(products, days, report):

    report_dir = Path(__file__).resolve().parent / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)

    # 1. Product performance report
    product_data = np.column_stack((
        products,
        report["product_revenue"],
        report["product_profit"],
        np.round(report["each_product_margin"], 2),
        np.round(report["contribution_product"], 2),
        report["product_labels"]
    ))

    np.savetxt(
        report_dir / "product_report.csv",
        product_data,
        delimiter=",",
        fmt="%s",
        header="Product,Revenue,Profit,Margin_Percent,Revenue_Contribution,Status",
        comments=""
    )

    # 2. Daily performance report
    growth = np.concatenate((
        [""],
        np.round(report["daily_growth_pct"], 2).astype(str)
    ))

    daily_data = np.column_stack((
        days,
        report["daily_revenue"],
        report["daily_profit"],
        growth
    ))

    np.savetxt(
        report_dir / "daily_report.csv",
        daily_data,
        delimiter=",",
        fmt="%s",
        header="Day,Revenue,Profit,Growth_Percent",
        comments=""
    )

    # 3. Overall business summary
    summary_data = np.array([[
        report["total_revenue"],
        report["total_profit"],
        round(report["profit_margin"], 2)
    ]])

    np.savetxt(
        report_dir / "business_summary.csv",
        summary_data,
        delimiter=",",
        fmt="%.2f",
        header="Total_Revenue,Total_Profit,Profit_Margin",
        comments=""
    )

    print("All business reports exported successfully!")

# 9. MAIN APPLICATION
def main():

    products, days, prices, costs, quantities = load_sales_data()

    report = analyze_sales(
        products, days, prices, costs, quantities
    )

    print_summary(report)

    export_report(products, days, report)


if __name__ == "__main__":
    main()
