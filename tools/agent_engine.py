


# ==================================================
# AI DATA ANALYST COPILOT - AGENT ENGINE
# ==================================================

import pandas as pd


# --------------------------------------------------
# SMART INTENT DETECTION
# --------------------------------------------------



def classify_user_intent(question):

    question = question.lower().strip()

    # SQL
    if any(word in question for word in [
        "sql", "sql query", "using sql",
        "write a query", "generate query",
        "select statement", "database query"
    ]):
        return "sql"

    # Chart
    if any(word in question for word in [
        "chart", "graph", "plot", "visualize",
        "visualization", "bar chart", "pie chart",
        "line chart", "histogram", "scatter"
    ]):
        return "chart"

    # Data Cleaning
    if any(word in question for word in [
        "clean", "cleaning", "missing values",
        "null values", "duplicate", "duplicates",
        "data quality", "remove duplicates"
    ]):
        return "cleaning"

    # Business Insights - Check before Report
    if any(word in question for word in [
        "business insight",
        "business insights",
        "business insight report",
        "business insights report",
        "business recommendation",
        "business recommendations",
        "business performance",
        "business strategy",
        "actionable insight",
        "actionable insights"
    ]):
        return "business_insights"

    # Report
    if any(word in question for word in [
        "report",
        "generate report",
        "summary report",
        "export report",
        "create report",
        "analysis report"
    ]):
        return "report"

    # Data Analysis
    if any(word in question for word in [
        "analyze", "analysis", "average",
        "mean", "median", "maximum", "minimum",
        "highest", "lowest", "total", "sum",
        "correlation", "compare", "comparison",
        "percentage", "count", "how many",
        "sales", "profit", "revenue",
        "top", "bottom", "trend", "distribution"
    ]):
        return "data_analysis"

    return "general"



# --------------------------------------------------
# MULTI-STEP TASK DETECTION
# --------------------------------------------------

def detect_multi_step_tasks(question):

    question = question.lower()

    tasks = []

    # DATA ANALYSIS
    analysis_keywords = [
        "analyze",
        "analysis",
        "calculate",
        "sales by",
        "profit by",
        "total sales",
        "total profit"
    ]

    if any(word in question for word in analysis_keywords):
        tasks.append("data_analysis")

    # CHART
    chart_keywords = [
        "chart",
        "graph",
        "plot",
        "visualize",
        "visualization"
    ]

    if any(word in question for word in chart_keywords):
        tasks.append("chart")

    # BUSINESS INSIGHTS
    business_keywords = [
        "business insight",
        "business insights",
        "recommendation",
        "recommendations",
        "business performance",
        "business strategy"
    ]

    if any(word in question for word in business_keywords):
        tasks.append("business_insights")

    # REPORT
    report_keywords = [
        "generate report",
        "create report",
        "complete report",
        "summary report"
    ]

    if any(word in question for word in report_keywords):
        tasks.append("report")

    # CLEANING
    cleaning_keywords = [
        "clean dataset",
        "clean the data",
        "handle missing values",
        "remove duplicates"
    ]

    if any(word in question for word in cleaning_keywords):
        tasks.append("cleaning")

    # REMOVE DUPLICATE TASKS
    return list(dict.fromkeys(tasks))



# --------------------------------------------------
# AGENT PLANNER
# --------------------------------------------------

def create_agent_plan(question, df, intent):

    question_lower = question.lower()

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    metric = None
    grouping_column = None

    for column in numeric_columns:

        if str(column).lower() in question_lower:
            metric = column
            break

    for column in categorical_columns:

        column_name = str(column).lower().replace("_", " ")

        if column_name in question_lower:
            grouping_column = column
            break

    if intent == "sql":

        return (
            "Plan: Generate SQL → Validate → "
            "Execute → Return Results"
        )

    elif intent == "chart":

        return (
            "Plan: Identify Columns → Select Chart Type "
            "→ Generate Visualization"
        )

    elif intent == "cleaning":

        return (
            "Plan: Inspect Data Quality → Handle Missing "
            "Values → Handle Duplicates → Validate"
        )

    elif intent == "business_insights":

        return (
            "Plan: Analyze Dataset → Identify Trends "
            "→ Generate Business Recommendations"
        )

    elif intent == "report":

        return (
            "Plan: Analyze Dataset → Summarize Findings "
            "→ Generate Report"
        )

    elif intent == "data_analysis":

        if grouping_column and metric:

            return (
                f"Plan: Group by {grouping_column} → "
                f"Calculate {metric} → Compare Groups → Answer"
            )

        elif metric:

            return (
                f"Plan: Analyze {metric} → "
                "Calculate Statistics → Answer"
            )

        return (
            "Plan: Analyze Dataset → Calculate Statistics "
            "→ Generate Answer"
        )

    return (
        "Plan: Understand Question → Analyze Dataset "
        "→ Generate Response"
    )


# --------------------------------------------------
# SMART COLUMN DETECTION

# --------------------------------------------------
# COLUMN DETECTION WITH VALIDATION
# --------------------------------------------------

def detect_columns(df, question):

    question_lower = question.lower()

    columns = df.columns.tolist()

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    x_column = None
    y_column = None

    # --------------------------------------------------
    # INVALID COLUMN DETECTION
    # --------------------------------------------------

    invalid_column_patterns = [
        "column named ",
        "column ",
        "using ",
        "by "
    ]

    for pattern in invalid_column_patterns:

        if pattern in question_lower:

            requested_part = question_lower.split(
                pattern, 1
            )[1]

            requested_name = requested_part.split(
                ","
            )[0].split(
                " and "
            )[0].split(
                "."
            )[0].strip()

            requested_name = requested_name.strip(
                "'\"` "
            )

            if requested_name:

                normalized_columns = [
                    str(col).lower().replace("_", " ")
                    for col in columns
                ]

                normalized_requested = (
                    requested_name.replace("_", " ")
                )

                if (
                    normalized_requested not in normalized_columns
                    and len(normalized_requested.split()) <= 3
                ):

                    raise ValueError(
                        f"Invalid column requested: "
                        f"{requested_name}. "
                        f"Available columns: {columns}"
                    )

    # --------------------------------------------------
    # MATCH VALID COLUMN NAMES
    # --------------------------------------------------

    for column in columns:

        column_lower = (
            str(column).lower().replace("_", " ")
        )

        if column_lower in question_lower:

            if column in numeric_columns:
                y_column = column
            else:
                x_column = column

    # --------------------------------------------------
    # GROUPING DETECTION
    # --------------------------------------------------

    grouping_words = [
        "by", "per", "grouped by",
        "across", "for each"
    ]

    has_grouping = any(
        word in question_lower
        for word in grouping_words
    )

    # --------------------------------------------------
    # COMMON CATEGORICAL COLUMNS
    # --------------------------------------------------

    if x_column is None:

        common_categories = [
            "region", "product", "category",
            "customer", "segment", "city",
            "country", "department"
        ]

        for column in categorical_columns:

            column_name = str(column).lower()

            if (
                column_name in common_categories
                and (
                    column_name in question_lower
                    or has_grouping
                )
            ):

                x_column = column
                break

    # --------------------------------------------------
    # COMMON NUMERIC COLUMNS
    # --------------------------------------------------

    if y_column is None:

        common_numeric_names = [
            "sales", "profit", "revenue",
            "quantity", "amount", "price",
            "cost", "income"
        ]

        for column in numeric_columns:

            column_name = str(column).lower()

            if (
                column_name in common_numeric_names
                and (
                    column_name in question_lower
                    or x_column is not None
                )
            ):

                y_column = column
                break

    # --------------------------------------------------
    # FALLBACK
    # --------------------------------------------------

    if y_column is None and numeric_columns:

        usable_numeric = [
            column
            for column in numeric_columns
            if "id" not in str(column).lower()
        ]

        if usable_numeric:
            y_column = usable_numeric[0]
        else:
            y_column = numeric_columns[0]

    if x_column is None and categorical_columns:

        x_column = categorical_columns[0]

    return x_column, y_column


# --------------------------------------------------

# --------------------------------------------------
# MULTI-STEP EXECUTION ENGINE
# SMART ERROR RECOVERY
# --------------------------------------------------

def run_multi_step_agent(
    question,
    df,
    conversation_history=None,
    numeric_method="mean",
    categorical_method="mode",
    remove_duplicate_rows=True
):

    tasks = detect_multi_step_tasks(question)

    results = []
    cleaned_df = None

    executed_tasks = []
    failed_tasks = []

    for task in tasks:

        try:

            # DATA ANALYSIS
            if task == "data_analysis":

                from utils.ai_analyst import ask_data_analyst

                analysis_result = ask_data_analyst(
                    question,
                    df,
                    conversation_history
                )

                results.append(
                    "## Data Analysis\n\n"
                    + str(analysis_result)
                )

                executed_tasks.append(task)

            # CHART
            elif task == "chart":

                x_column, y_column = detect_columns(
                    df,
                    question
                )

                if x_column is None or y_column is None:

                    raise ValueError(
                        "Suitable chart columns could not be identified."
                    )

                from tools.chart_tools import recommend_chart

                chart_type = recommend_chart(
                    df,
                    x_column=x_column,
                    y_column=y_column
                )

                results.append(
                    "## Chart\n\n"
                    f"Recommended Chart: {chart_type.title()}\n\n"
                    f"X Column: {x_column}\n\n"
                    f"Y Column: {y_column}"
                )

                executed_tasks.append(task)

            # BUSINESS INSIGHTS
            elif task == "business_insights":

                from utils.business_insights import (
                    generate_business_insights
                )

                insight_result = generate_business_insights(df)

                results.append(
                    "## Business Insights\n\n"
                    + str(insight_result)
                )

                executed_tasks.append(task)

            # REPORT
            elif task == "report":

                from utils.report_generator import (
                    generate_data_report
                )

                report_result = generate_data_report(df)

                results.append(
                    "## Report\n\n"
                    + str(report_result)
                )

                executed_tasks.append(task)

            # DATA CLEANING
            elif task == "cleaning":

                from utils.data_cleaner import clean_dataset

                cleaned_df = clean_dataset(
                    df,
                    remove_duplicate_rows=remove_duplicate_rows,
                    numeric_method=numeric_method,
                    categorical_method=categorical_method
                )

                results.append(
                    "## Data Cleaning\n\n"
                    f"Original Rows: {len(df)}\n\n"
                    f"Cleaned Rows: {len(cleaned_df)}\n\n"
                    f"Original Columns: {len(df.columns)}\n\n"
                    f"Cleaned Columns: {len(cleaned_df.columns)}\n\n"
                    f"Duplicate Removal: {remove_duplicate_rows}\n\n"
                    f"Numeric Method: {numeric_method}\n\n"
                    f"Categorical Method: {categorical_method}"
                )

                executed_tasks.append(task)

        except Exception as e:

            failed_tasks.append({
                "task": task,
                "error": str(e)
            })

            results.append(
                f"## {task.replace('_', ' ').title()}\n\n"
                f"**Task Failed:** {str(e)}\n\n"
                "Other tasks will continue executing."
            )

            continue

    # EXECUTION SUMMARY
    summary = (
        "## Execution Summary\n\n"
        f"Total Tasks: {len(tasks)}\n\n"
        f"Successful Tasks: {len(executed_tasks)}\n\n"
        f"Failed Tasks: {len(failed_tasks)}\n\n"
        f"Successful: {', '.join(executed_tasks) if executed_tasks else 'None'}\n\n"
        f"Failed: {', '.join(item['task'] for item in failed_tasks) if failed_tasks else 'None'}"
    )

    combined_result = "\n\n---\n\n".join(
        [summary] + results
    )

    return {
        "tool": "Multi-Step Agent",
        "plan": "Detect Tasks → Execute Independently → Recover Errors → Combine Results",
        "result": combined_result,
        "success": (
            len(executed_tasks) > 0
            and len(failed_tasks) == 0
        ),
        "executed_tasks": executed_tasks,
        "failed_tasks": failed_tasks,
        "cleaned_df": cleaned_df
    }


# --------------------------------------------------


# AGENT EXECUTION
# --------------------------------------------------

def run_agent(
    question,
    df,
    conversation_history=None,
    numeric_method="mean",
    categorical_method="mode",
    remove_duplicate_rows=True
):

    intent = classify_user_intent(question)

    plan = create_agent_plan(
        question,
        df,
        intent
    )

    try:

        # ==========================================
        # MULTI-STEP AGENT ROUTING
        # ==========================================

        detected_tasks = detect_multi_step_tasks(question)
        print("DEBUG DETECTED TASKS:", detected_tasks)
        if len(detected_tasks) > 1:

            return run_multi_step_agent(
                question,
                df,
                conversation_history,
                numeric_method=numeric_method,
                categorical_method=categorical_method,
                remove_duplicate_rows=remove_duplicate_rows
            )

        # ==========================================
        # DATA ANALYSIS
        # ==========================================

        if intent == "data_analysis":

            from utils.ai_analyst import ask_data_analyst

            result = ask_data_analyst(
                question,
                df,
                conversation_history
            )

            return {
                "tool": "Data Analysis",
                "plan": plan,
                "result": result,
                "success": True
            }

        # ==========================================
        # SQL AGENT
        # ==========================================

        elif intent == "sql":

            from utils.nl_sql import (
                generate_sql_from_question
            )

            from utils.sql_engine import execute_sql_query

            generated_sql = generate_sql_from_question(
                question,
                df
            )

            if not isinstance(generated_sql, str):

                return {
                    "tool": "SQL Assistant",
                    "plan": plan,
                    "result": "SQL generation returned an invalid response.",
                    "success": False
                }

            generated_sql = generated_sql.strip()

            # Remove markdown formatting
            if generated_sql.startswith("```"):

                generated_sql = (
                    generated_sql
                    .replace("```sql", "")
                    .replace("```", "")
                    .strip()
                )

            if not generated_sql:

                return {
                    "tool": "SQL Assistant",
                    "plan": plan,
                    "result": "Generated SQL query is empty.",
                    "success": False
                }

            sql_result = execute_sql_query(
                df,
                generated_sql
            )

            sql_success = isinstance(
                sql_result,
                pd.DataFrame
            )

            return {
                "tool": "SQL Assistant",
                "plan": plan,
                "sql": generated_sql,
                "result": sql_result,
                "success": sql_success
            }

        # ==========================================
        # CHART BUILDER
        # ==========================================

        elif intent == "chart":

            from tools.chart_tools import recommend_chart

            x_column, y_column = detect_columns(
                df,
                question
            )

            if x_column is None or y_column is None:

                return {
                    "tool": "Chart Builder",
                    "plan": plan,
                    "result": (
                        "Unable to identify suitable X and Y "
                        "columns for this chart."
                    ),
                    "success": False
                }

            chart_type = recommend_chart(
                df,
                x_column=x_column,
                y_column=y_column
            )

            result = (
                "Chart request detected.\n\n"
                f"Recommended chart type: {chart_type.title()}\n\n"
                f"X Column: {x_column}\n\n"
                f"Y Column: {y_column}\n\n"
                "Generating visualization..."
            )

            return {
                "tool": "Chart Builder",
                "plan": plan,
                "result": result,
                "success": True
            }

        # ==========================================
        # DATA CLEANING
        # ==========================================

        elif intent == "cleaning":

            from utils.data_cleaner import (
                get_cleaning_report,
                clean_dataset,
                validate_cleaning
            )

            before_report = get_cleaning_report(df)

            cleaned_df = clean_dataset(
                df,
                remove_duplicate_rows=remove_duplicate_rows,
                numeric_method=numeric_method,
                categorical_method=categorical_method
            )

            validation = validate_cleaning(
                df,
                cleaned_df
            )

            after_report = get_cleaning_report(
                cleaned_df
            )

            result = f"""
                ## Dataset Cleaning Completed

                ### Original Dataset

                - Total Rows: {before_report['total_rows']}
                - Duplicate Rows: {before_report['duplicate_rows']}
                - Missing Cells: {before_report['total_missing_cells']}

                ### Cleaned Dataset

                - Total Rows: {after_report['total_rows']}
                - Duplicate Rows: {after_report['duplicate_rows']}
                - Missing Cells: {after_report['total_missing_cells']}

                ### Cleaning Settings

                - Numeric Method: {numeric_method.title()}
                - Categorical Method: {categorical_method.title()}
                - Remove Duplicates: {"Yes" if remove_duplicate_rows else "No"}

                ### Validation

                - Missing Values Handled: {"Yes" if validation['missing_values_handled'] else "No"}
                - Duplicates Handled: {"Yes" if validation['duplicates_handled'] else "No"}
                - Validation Passed: {"Yes" if validation['validation_passed'] else "No"}
                """

            return {
                "tool": "Data Cleaning",
                "plan": plan,
                "result": result,
                "cleaned_df": cleaned_df,
                "validation": validation,
                "success": validation["validation_passed"]
            }

        # ==========================================
        # BUSINESS INSIGHTS
        # ==========================================

        elif intent == "business_insights":

            from utils.business_insights import (
                generate_business_insights
            )

            result = generate_business_insights(df)

            return {
                "tool": "Business Insights",
                "plan": plan,
                "result": result,
                "success": True
            }

        # ==========================================
        # REPORT GENERATOR
        # ==========================================

        elif intent == "report":

            from utils.report_generator import (
                generate_data_report
            )

            result = generate_data_report(df)

            return {
                "tool": "Report Generator",
                "plan": plan,
                "result": result,
                "success": True
            }

        # ==========================================
        # GENERAL AI ANALYST
        # ==========================================

        else:

            from utils.ai_analyst import ask_data_analyst

            result = ask_data_analyst(
                question,
                df,
                conversation_history
            )

            return {
                "tool": "General AI Analyst",
                "plan": plan,
                "result": result,
                "success": True
            }

    # ==========================================
    # GLOBAL ERROR HANDLING
    # ==========================================

    except Exception as e:

        return {
            "tool": "Agent Error",
            "plan": plan,
            "result": f"Agent execution failed: {str(e)}",
            "success": False
        }