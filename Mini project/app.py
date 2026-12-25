
import streamlit as st
import pandas as pd

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Timesheet Status Reporter",
    page_icon="📊",
    layout="wide"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

.main {
    background-color: #f4f7fb;
}

[data-testid="stSidebar"] {
    background-color: #14213d;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.header-box {
    background: linear-gradient(100deg, #14213d, #2457a6);
    padding: 28px;
    border-radius: 14px;
    color: white;
    margin-bottom: 25px;
}

.header-box h1 {
    color: white;
    margin-bottom: 8px;
}

.header-box p {
    color: #e0eaff;
    font-size: 16px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e1e7f0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

.metric-label {
    color: #64748b;
    font-size: 14px;
}

.metric-value {
    color: #14213d;
    font-size: 27px;
    font-weight: bold;
    margin-top: 8px;
}

.section-title {
    color: #14213d;
    font-size: 21px;
    font-weight: bold;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("📊 TIMESHEET AI")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Project Analysis",
        "Timesheet Records"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Project Timesheet Status Reporter"
)

st.sidebar.caption("AI-59 | Generative AI Project")


# ----------------------------------
# HEADER
# ----------------------------------

st.markdown("""
<div class="header-box">
    <h1>📊 Project Timesheet Status Reporter</h1>
    <p>
        Analyze team effort, monitor project budgets
        and generate weekly project status reports.
    </p>
</div>
""", unsafe_allow_html=True)


# ----------------------------------
# FILE UPLOAD
# ----------------------------------

st.sidebar.subheader("📁 Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload Timesheets CSV",
    type=["csv"]
)

REQUIRED_COLUMNS = [
    "entry_id",
    "employee",
    "project",
    "task",
    "date",
    "hours",
    "budget_hours"
]


# ----------------------------------
# DATA PROCESSING
# ----------------------------------

if uploaded_file is None:

    st.info("Please upload your timesheets.csv file using the sidebar.")

    st.stop()

try:

    df = pd.read_csv(uploaded_file)

    if df.empty:
        st.error("Uploaded CSV file is empty.")
        st.stop()

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Missing columns: {missing_columns}")
        st.stop()

    # Convert numerical columns
    df["hours"] = pd.to_numeric(
        df["hours"], errors="coerce"
    )

    df["budget_hours"] = pd.to_numeric(
        df["budget_hours"], errors="coerce"
    )

    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    if (
        df["hours"].isna().any()
        or df["budget_hours"].isna().any()
        or df["date"].isna().any()
    ):
        st.error("Dataset contains invalid hours, budget or date values.")
        st.stop()

    if (df["hours"] < 0).any() or (df["budget_hours"] < 0).any():
        st.error("Hours and budget values cannot be negative.")
        st.stop()

    if df["project"].isna().any() or df["employee"].isna().any():
        st.error("Project and employee fields cannot be empty.")
        st.stop()

    # Check budget consistency
    budget_counts = df.groupby("project")["budget_hours"].nunique()

    if (budget_counts > 1).any():
        st.error("A project has inconsistent budget_hours values.")
        st.stop()

except Exception as e:

    st.error(f"Unable to process CSV file: {e}")
    st.stop()


# ----------------------------------
# PROJECT CALCULATIONS
# ----------------------------------

project_summary = df.groupby("project").agg(
    total_hours=("hours", "sum"),
    budget_hours=("budget_hours", "first")
).reset_index()

project_summary["budget_used"] = (
    project_summary["total_hours"]
    / project_summary["budget_hours"].replace(0, float("nan"))
) * 100


# ----------------------------------
# RULE-BASED RAG STATUS
# ----------------------------------

def get_status(percentage):

    if pd.isna(percentage):
        return "Review - Zero Budget"

    if percentage < 80:
        return "Green"

    elif percentage <= 100:
        return "Amber"

    else:
        return "Red"


project_summary["status"] = (
    project_summary["budget_used"].apply(get_status)
)


# ----------------------------------
# DAILY WORKING HOURS
# ----------------------------------

daily_hours = df.groupby(
    ["employee", "date"]
)["hours"].sum().reset_index()

daily_hours.rename(
    columns={"hours": "daily_hours"},
    inplace=True
)

suspicious_entries = daily_hours[
    daily_hours["daily_hours"] > 12
]


# ----------------------------------
# DASHBOARD PAGE
# ----------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">Executive Overview</div>',
        unsafe_allow_html=True
    )

    total_projects = df["project"].nunique()

    total_employees = df["employee"].nunique()

    total_hours = df["hours"].sum()

    total_budget = project_summary["budget_hours"].sum()

    green_count = (project_summary["status"] == "Green").sum()

    amber_count = (project_summary["status"] == "Amber").sum()

    red_count = (project_summary["status"] == "Red").sum()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Projects", total_projects)

    with col2:
        st.metric("Total Employees", total_employees)

    with col3:
        st.metric("Total Hours", f"{total_hours:,.1f}")

    with col4:
        st.metric("Total Budget", f"{total_budget:,.1f}")

    st.markdown("---")

    st.subheader("🚦 Project Health Status")

    c1, c2, c3 = st.columns(3)

    c1.metric("🟢 Green Projects", green_count)
    c2.metric("🟠 Amber Projects", amber_count)
    c3.metric("🔴 Red Projects", red_count)

    st.markdown("---")

    st.subheader("📊 Project Effort Overview")

    st.bar_chart(
        project_summary.set_index("project")["total_hours"],
        x_label="Project",
        y_label="Total Hours"
    )

    st.subheader("💰 Budget Utilization")

    display_summary = project_summary.copy()

    display_summary["budget_used"] = (
        display_summary["budget_used"].apply(
            lambda x: f"{x:.2f}%" if pd.notna(x) else "N/A"
        )
    )

    st.dataframe(
        display_summary,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("⚠️ Daily Working Hours Alerts")

    if suspicious_entries.empty:

        st.success("No daily working-hour entries above 12 hours.")

    else:

        st.warning(
            f"{len(suspicious_entries)} employee-day records exceed 12 hours."
        )

        st.dataframe(
            suspicious_entries,
            use_container_width=True,
            hide_index=True
        )


# ----------------------------------
# PROJECT ANALYSIS PAGE
# ----------------------------------

elif page == "Project Analysis":

    st.subheader("📈 Detailed Project Analysis")

    selected_project = st.selectbox(
        "Select Project",
        project_summary["project"].unique()
    )

    selected_data = project_summary[
        project_summary["project"] == selected_project
    ]

    project_row = selected_data.iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Hours",
        f"{project_row['total_hours']:.1f}"
    )

    col2.metric(
        "Budget Hours",
        f"{project_row['budget_hours']:.1f}"
    )

    col3.metric(
        "Budget Used",
        (
            f"{project_row['budget_used']:.2f}%"
            if pd.notna(project_row["budget_used"])
            else "N/A"
        )
    )

    status = project_row["status"]

    if status == "Green":

        st.success("🟢 GREEN: Project is within the safe budget limit.")

    elif status == "Amber":

        st.warning("🟠 AMBER: Project is approaching its budget limit.")

    elif status == "Red":

        st.error("🔴 RED: Project has exceeded its budget.")

    else:

        st.warning("Budget is zero. Manual review is required.")

    st.markdown("---")

    st.subheader("Project Task Details")

    project_tasks = df[
        df["project"] == selected_project
    ]

    st.dataframe(
        project_tasks,
        use_container_width=True,
        hide_index=True
    )


# ----------------------------------
# TIMESHEET RECORDS PAGE
# ----------------------------------

elif page == "Timesheet Records":

    st.subheader("📋 Complete Timesheet Records")

    st.write(
        "View and filter the uploaded project timesheet records."
    )

    selected_project = st.selectbox(
        "Filter by Project",
        ["All Projects"] + sorted(df["project"].unique().tolist())
    )

    if selected_project != "All Projects":

        filtered_df = df[
            df["project"] == selected_project
        ]

    else:

        filtered_df = df

    st.write("Total Records:", len(filtered_df))

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Filtered Records",
        data=csv_data,
        file_name="filtered_timesheets.csv",
        mime="text/csv"
    )


# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("---")

st.caption(
    "Project Timesheet Status Reporter | "
    "AI-59 | Built with Python, Pandas and Streamlit"
)
