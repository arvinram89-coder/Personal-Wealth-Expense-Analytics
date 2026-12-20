
import streamlit as st
import pandas as pd

from database import run_query, test_connection

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Personal Finance Dashboard",
    page_icon="💰",
    layout="wide"
)

# DASHBOARD HEADER
st.title("💰 Personal Wealth & Expense Analytics Platform")
st.caption("PostgreSQL | Python | Streamlit")
st.divider()
# SIDEBAR NAVIGATION

st.sidebar.title("Navigation")

sections = [
    "Net Worth Overview",
    "Income & Expense Analysis",
    "Monthly Savings Analysis",
    "Portfolio Performance",
    "Advanced Expense Insights",
    "Cash Flow & Account Analysis",
    "Transaction Explorer"
]

selected_section = st.sidebar.radio(
    "Go to Section",
    sections
)
# DATABASE CONNECTION
success, result = test_connection()

if not success:
    st.error("Database connection failed.")
    st.code(result)
    st.stop()

st.success("Connected to PersonalFinanceDB")

# SECTION 1: NET WORTH OVERVIEW
# SECTION 1: NET WORTH OVERVIEW

if selected_section == "Net Worth Overview":
    st.header("Net Worth Overview")

    try:
        net_worth = run_query("SELECT * FROM vw_net_worth;")

        if net_worth.empty:
            st.warning("No net worth data available.")
            st.stop()

        data = net_worth.iloc[0]

        cash = float(data["total_cash_sgd"])
        investments = float(data["total_investments_sgd"])
        net_worth_value = float(data["estimated_net_worth_sgd"])

        allocation = run_query(
            "SELECT * FROM vw_portfolio_allocation;"
        )

        portfolio_categories = len(allocation)

        st.subheader("Current Financial Position")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Net Worth", f"S${net_worth_value:,.2f}")
        col2.metric("Cash Balance", f"S${cash:,.2f}")
        col3.metric("Investment Value", f"S${investments:,.2f}")
        col4.metric("Portfolio Categories", portfolio_categories)

    except Exception as error:
        st.error("Unable to retrieve financial data.")
        st.code(str(error))


# SECTION 2: INCOME & EXPENSE ANALYSIS

# =====================================
# SECTION 2: INCOME & EXPENSE ANALYSIS
# =====================================


# SECTION 2: INCOME & EXPENSE ANALYSIS

if selected_section == "Income & Expense Analysis":

    st.divider()
    st.header("Income & Expense Analysis")

    try:
        expenses = run_query(
            "SELECT * FROM vw_expense_by_category;"
        )

        if expenses.empty:
            st.warning("No expense data available.")

        else:
            # Calculate overall expenses
            total_expenses = expenses["total_spent"].sum()
            total_transactions = expenses["transaction_count"].sum()

            # Summary metrics
            st.subheader("Expense Summary")

            col1, col2 = st.columns(2)

            col1.metric(
                "Total Expenses",
                f"S${total_expenses:,.2f}"
            )

            col2.metric(
                "Total Transactions",
                f"{int(total_transactions):,}"
            )

            st.divider()

            # Expense breakdown chart
            st.subheader("Spending by Category")

            chart_data = expenses.set_index("category_name")[
                "total_spent"
            ]

            st.bar_chart(
                chart_data,
                horizontal=True,
                x_label="Amount (SGD)",
                y_label="Category"
            )

            # Detailed expense table
            st.subheader("Category Breakdown")

            st.dataframe(
                expenses,
                width="stretch",
                hide_index=True
            )

    except Exception as error:
        st.error("Unable to retrieve expense data.")
        st.code(str(error))

# PROJECT DISCLAIMER
st.divider()

st.caption(
    "Note: All financial records and portfolio valuations "
    "are simulated for this project."
)



# =====================================
# SECTION 3: MONTHLY SAVINGS ANALYSIS
# =====================================

if selected_section == "Monthly Savings Analysis":

    st.divider()
    st.header("Monthly Savings Analysis")

    try:
        savings = run_query(
            "SELECT * FROM vw_monthly_savings_analysis ORDER BY month;"
        )

        if savings.empty:
            st.warning("No monthly savings data available.")

        else:
            savings["month"] = pd.to_datetime(savings["month"])
            savings = savings.sort_values("month")

            # Financial summary
            total_income = savings["total_income_sgd"].sum()
            total_expenses = savings["total_expenses_sgd"].sum()
            total_savings = savings["savings_sgd"].sum()

            st.subheader("Financial Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Income", f"S${total_income:,.2f}")
            col2.metric("Total Expenses", f"S${total_expenses:,.2f}")
            col3.metric("Total Savings", f"S${total_savings:,.2f}")

            st.divider()

            # Monthly income vs expenses
            st.subheader("Monthly Income vs Expenses")

            income_expense_chart = savings.set_index("month")[
                ["total_income_sgd", "total_expenses_sgd"]
            ]

            st.line_chart(
                income_expense_chart,
                x_label="Month",
                y_label="Amount (SGD)"
            )

            # Monthly savings trend
            st.subheader("Monthly Savings Trend")

            savings_chart = savings.set_index("month")[
                ["savings_sgd"]
            ]

            st.bar_chart(
                savings_chart,
                x_label="Month",
                y_label="Savings (SGD)"
            )

            # Monthly savings rate
            st.subheader("Monthly Savings Rate")

            savings_rate_chart = savings.set_index("month")[
                ["savings_rate_percentage"]
            ]

            st.line_chart(
                savings_rate_chart,
                x_label="Month",
                y_label="Savings Rate (%)"
            )

            # Detailed breakdown
            st.subheader("Monthly Financial Breakdown")

            st.dataframe(
                savings,
                width="stretch",
                hide_index=True
            )

            st.caption(
                "December 2026 contains partial-month data through 14 December."
            )

    except Exception as error:
        st.error("Unable to retrieve monthly savings data.")
        st.code(str(error))


# =====================================
# SECTION 4: PORTFOLIO PERFORMANCE & INVESTMENT ANALYSIS
# =====================================

if selected_section == "Portfolio Performance":

    st.divider()
    st.header("Portfolio Performance & Investment Analysis")

    try:
        # Retrieve portfolio data
        portfolio = run_query(
            "SELECT * FROM vw_current_portfolio ORDER BY market_value_sgd DESC;"
        )

        allocation = run_query(
            "SELECT * FROM vw_portfolio_allocation;"
        )

        trend = run_query(
            "SELECT * FROM vw_portfolio_value_trend ORDER BY snapshot_date;"
        )

        performance = run_query(
            "SELECT * FROM vw_investment_performance ORDER BY total_purchase_cost_sgd DESC;"
        )

        if portfolio.empty:
            st.warning("No portfolio data available.")

        else:
            # Portfolio summary
            total_value = portfolio["market_value_sgd"].sum()
            total_holdings = len(portfolio)
            total_dividends = performance["total_dividends_sgd"].sum()
            total_invested = performance["total_purchase_cost_sgd"].sum()

            st.subheader("Portfolio Overview")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Current Portfolio Value",
                f"S${total_value:,.2f}"
            )

            col2.metric(
                "Total Purchase Cost",
                f"S${total_invested:,.2f}"
            )

            col3.metric(
                "Total Dividends",
                f"S${total_dividends:,.2f}"
            )

            col4.metric(
                "Number of Holdings",
                total_holdings
            )

            st.divider()

            # Current holdings
            st.subheader("Current Investment Holdings")

            st.dataframe(
                portfolio,
                width="stretch",
                hide_index=True
            )

            st.divider()

            # Portfolio allocation
            st.subheader("Portfolio Allocation by Asset Class")

            if not allocation.empty:
                allocation_chart = allocation.set_index("asset_class")[
                    ["market_value_sgd"]
                ]

                st.bar_chart(
                    allocation_chart,
                    x_label="Asset Class",
                    y_label="Market Value (SGD)"
                )

                st.dataframe(
                    allocation,
                    width="stretch",
                    hide_index=True
                )

            st.divider()

            # Portfolio value trend
            st.subheader("Portfolio Value Trend")

            if not trend.empty:
                trend["snapshot_date"] = pd.to_datetime(
                    trend["snapshot_date"]
                )

                trend_chart = trend.set_index("snapshot_date")[
                    ["portfolio_value_sgd"]
                ]

                st.line_chart(
                    trend_chart,
                    x_label="Snapshot Date",
                    y_label="Portfolio Value (SGD)"
                )

            st.divider()

            # Investment performance
            st.subheader("Investment Performance by Security")

            st.dataframe(
                performance,
                width="stretch",
                hide_index=True
            )

            st.caption(
                "Portfolio valuations and market prices are simulated. "
                "USD values are converted using an illustrative rate of 1 USD = 1.34 SGD."
            )

    except Exception as error:
        st.error("Unable to retrieve portfolio analysis data.")
        st.code(str(error))



# =====================================
# SECTION 5: ADVANCED EXPENSE INSIGHTS
# =====================================

if selected_section == "Advanced Expense Insights":

    st.divider()
    st.header("Advanced Expense Insights")

    try:
        expense_spikes = run_query(
            """
            SELECT *
            FROM vw_expense_spike_analysis
            ORDER BY expense_amount_sgd DESC;
            """
        )

        if expense_spikes.empty:
            st.info("No expense records available for analysis.")

        else:
            # Identify potential spending spikes
            flagged_expenses = expense_spikes[
                expense_spikes["spending_status"] == "Potential Spending Spike"
            ].copy()

            total_flagged = len(flagged_expenses)

            flagged_amount = flagged_expenses[
                "expense_amount_sgd"
            ].sum()

            total_expense_records = len(expense_spikes)

            spike_percentage = (
                total_flagged / total_expense_records * 100
                if total_expense_records > 0
                else 0
            )

            # Summary metrics
            st.subheader("Spending Spike Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Potential Spending Spikes",
                total_flagged
            )

            col2.metric(
                "Value of Flagged Expenses",
                f"S${flagged_amount:,.2f}"
            )

            col3.metric(
                "Percentage of Expenses Flagged",
                f"{spike_percentage:.1f}%"
            )

            st.divider()

            # Category analysis
            st.subheader("Potential Spending Spikes by Category")

            if not flagged_expenses.empty:

                category_spikes = (
                    flagged_expenses
                    .groupby("category_name")["expense_amount_sgd"]
                    .sum()
                    .sort_values(ascending=False)
                )

                st.bar_chart(
                    category_spikes,
                    x_label="Category",
                    y_label="Flagged Expense Amount (SGD)"
                )

            else:
                st.success("No potential spending spikes detected.")

            st.divider()

            # Detailed flagged transactions
            st.subheader("Flagged Expense Transactions")

            if not flagged_expenses.empty:

                flagged_display = flagged_expenses[
                    [
                        "transaction_date",
                        "description",
                        "category_name",
                        "expense_amount_sgd",
                        "category_average_sgd",
                        "spending_status"
                    ]
                ]

                st.dataframe(
                    flagged_display,
                    width="stretch",
                    hide_index=True
                )

            else:
                st.info("There are no flagged transactions to display.")

            st.divider()

            # Complete expense analysis
            st.subheader("Complete Expense Analysis")

            st.dataframe(
                expense_spikes,
                width="stretch",
                hide_index=True
            )

            st.caption(
                "A potential spending spike is identified when an expense "
                "exceeds 1.5 times the average expense for its category. "
                "This is an analytical flag, not necessarily an indication "
                "of unnecessary spending."
            )

    except Exception as error:
        st.error("Unable to retrieve expense insights.")
        st.code(str(error))


# =====================================
# SECTION 6: CASH FLOW & ACCOUNT ANALYSIS
# =====================================

if selected_section == "Cash Flow & Account Analysis":

    st.divider()
    st.header("Cash Flow & Account Analysis")

    try:
        cash_flow = run_query(
            """
            SELECT *
            FROM vw_account_cash_flow
            ORDER BY estimated_balance_sgd DESC;
            """
        )

        if cash_flow.empty:
            st.warning("No account cash flow data available.")

        else:
            # Overall account metrics
            total_opening = cash_flow["opening_balance_sgd"].sum()
            total_inflows = cash_flow["total_inflows_sgd"].sum()
            total_outflows = cash_flow["total_outflows_sgd"].sum()
            total_balance = cash_flow["estimated_balance_sgd"].sum()

            st.subheader("Overall Cash Flow Summary")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Opening Balances",
                f"S${total_opening:,.2f}"
            )

            col2.metric(
                "Total Inflows",
                f"S${total_inflows:,.2f}"
            )

            col3.metric(
                "Total Outflows",
                f"S${total_outflows:,.2f}"
            )

            col4.metric(
                "Estimated Account Balances",
                f"S${total_balance:,.2f}"
            )

            st.divider()

            # Account balance analysis
            st.subheader("Estimated Balance by Account")

            balance_chart = cash_flow.set_index("account_name")[
                ["estimated_balance_sgd"]
            ]

            st.bar_chart(
                balance_chart,
                x_label="Account",
                y_label="Estimated Balance (SGD)"
            )

            st.divider()

            # Inflows and outflows
            st.subheader("Account Inflows vs Outflows")

            cash_flow_chart = cash_flow.set_index("account_name")[
                ["total_inflows_sgd", "total_outflows_sgd"]
            ]

            st.bar_chart(
                cash_flow_chart,
                x_label="Account",
                y_label="Amount (SGD)"
            )

            st.divider()

            # Detailed account breakdown
            st.subheader("Account-Level Financial Breakdown")

            st.dataframe(
                cash_flow,
                width="stretch",
                hide_index=True
            )

            st.caption(
                "Account balances are estimates derived from simulated transactions. "
                "Amounts are presented in SGD equivalents. USD-denominated accounts "
                "use an illustrative exchange rate of 1 USD = 1.34 SGD. "
                "Transfers between accounts are included in account-level inflows "
                "and outflows and should not be treated as new income or expenses."
            )

    except Exception as error:
        st.error("Unable to retrieve cash flow analysis.")
        st.code(str(error))


# =====================================
# SECTION 7: INTERACTIVE TRANSACTION EXPLORER
# =====================================

if selected_section == "Transaction Explorer":

    st.divider()
    st.header("Interactive Transaction Explorer")

    try:
        transactions = run_query(
            """
            SELECT
                t.transaction_id,
                t.transaction_date,
                t.description,
                t.merchant,
                t.transaction_type,
                t.amount,
                t.currency,
                t.exchange_rate_to_sgd,
                t.amount_sgd,
                c.category_name,
                fa.account_name AS from_account,
                ta.account_name AS to_account
            FROM transactions t
            LEFT JOIN categories c
                ON t.category_id = c.category_id
            LEFT JOIN accounts fa
                ON t.from_account_id = fa.account_id
            LEFT JOIN accounts ta
                ON t.to_account_id = ta.account_id
            ORDER BY t.transaction_date DESC, t.transaction_id DESC;
            """
        )

        if transactions.empty:
            st.warning("No transaction records available.")

        else:
            # Prepare date values
            transactions["transaction_date"] = pd.to_datetime(
                transactions["transaction_date"]
            )

            min_date = transactions["transaction_date"].min().date()
            max_date = transactions["transaction_date"].max().date()

            st.subheader("Transaction Filters")

            col1, col2 = st.columns(2)

            with col1:
                selected_dates = st.date_input(
                    "Select transaction date range",
                    value=(min_date, max_date),
                    min_value=min_date,
                    max_value=max_date
                )

            with col2:
                transaction_types = ["All"] + sorted(
                    transactions["transaction_type"].dropna().unique().tolist()
                )

                selected_type = st.selectbox(
                    "Transaction Type",
                    transaction_types
                )

            search_term = st.text_input(
                "Search transactions",
                placeholder="Search description, merchant or category..."
            )

            # Apply date filter
            filtered = transactions.copy()

            if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
                start_date, end_date = selected_dates

                filtered = filtered[
                    (filtered["transaction_date"].dt.date >= start_date)
                    & (filtered["transaction_date"].dt.date <= end_date)
                ]

            # Apply transaction type filter
            if selected_type != "All":
                filtered = filtered[
                    filtered["transaction_type"] == selected_type
                ]

            # Apply search filter
            if search_term.strip():
                searchable_columns = [
                    "description",
                    "merchant",
                    "category_name"
                ]

                search_mask = filtered[searchable_columns].fillna("").astype(str).apply(
                    lambda column: column.str.contains(
                        search_term.strip(),
                        case=False,
                        regex=False
                    )
                ).any(axis=1)

                filtered = filtered[search_mask]

            st.divider()

            # Filtered transaction summary
            st.subheader("Filtered Transaction Summary")

            col1, col2 = st.columns(2)

            col1.metric(
                "Number of Transactions",
                len(filtered)
            )

            col2.metric(
                "Total Transaction Value (SGD)",
                f"S${filtered['amount_sgd'].sum():,.2f}"
            )

            st.divider()

            # Display filtered transactions
            st.subheader("Transaction Records")

            display_columns = [
                "transaction_date",
                "description",
                "merchant",
                "transaction_type",
                "category_name",
                "amount",
                "currency",
                "amount_sgd",
                "from_account",
                "to_account"
            ]

            st.dataframe(
                filtered[display_columns],
                width="stretch",
                hide_index=True
            )

            st.caption(
                "All transaction records are simulated. Transaction values "
                "are shown in their original currency and SGD equivalent. "
                "The total transaction value includes transfers and should "
                "not be interpreted as income or expenses alone."
            )

    except Exception as error:
        st.error("Unable to retrieve transaction records.")
        st.code(str(error))