
import pandas as pd


def generate_data_report(df):

    if df is None or df.empty:
        return "No dataset available."

    rows, columns = df.shape

    missing_values = df.isnull().sum()

    duplicate_rows = int(df.duplicated().sum())

    numeric_df = df.select_dtypes(include="number")

    report = []

    report.append("# AI Data Analyst Copilot Report")
    report.append("")
    report.append("## 1. Dataset Overview")
    report.append("")
    report.append(f"- Total Rows: {rows}")
    report.append(f"- Total Columns: {columns}")
    report.append(f"- Duplicate Rows: {duplicate_rows}")
    report.append(
        f"- Total Missing Cells: {int(missing_values.sum())}"
    )
    report.append("")

    report.append("## 2. Column Information")
    report.append("")

    for column in df.columns:

        report.append(
            f"- **{column}** — {df[column].dtype}"
        )

    report.append("")

    report.append("## 3. Missing Value Analysis")
    report.append("")

    for column, count in missing_values.items():

        report.append(
            f"- {column}: {int(count)} missing values"
        )

    report.append("")

    report.append("## 4. Numeric Statistics")
    report.append("")

    if not numeric_df.empty:

        report.append(
            numeric_df.describe().round(2).to_markdown()
        )

    else:

        report.append("No numeric columns available.")

    report.append("")

    report.append("## 5. Categorical Analysis")
    report.append("")

    categorical_df = df.select_dtypes(
        include=["object", "category", "string"]
    )

    for column in categorical_df.columns:

        report.append(f"### {column}")
        report.append("")

        counts = (
            categorical_df[column]
            .value_counts()
            .head(10)
        )

        report.append(counts.to_markdown())
        report.append("")

    report.append("## 6. Dataset Preview")
    report.append("")

    report.append(
        df.head(10).to_markdown(index=False)
    )

    report.append("")

    report.append("## 7. Data Quality Observations")
    report.append("")

    if missing_values.sum() == 0:
        report.append("- No missing values detected.")

    else:
        report.append(
            f"- {int(missing_values.sum())} missing cells detected."
        )

    if duplicate_rows == 0:
        report.append("- No duplicate rows detected.")

    else:
        report.append(
            f"- {duplicate_rows} duplicate rows detected."
        )

    report.append("")

    report.append(
        "Generated using AI Data Analyst Copilot."
    )
    return "\n".join(report)
# --------------------------------------------------
# PDF REPORT GENERATOR
# --------------------------------------------------
def generate_pdf_report(df):
    import io
    from xml.sax.saxutils import escape
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle,
        PageBreak
    )

    if df is None or df.empty:
        raise ValueError("No dataset available.")

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="ReportTitle",
            parent=styles["Title"],
            fontSize=22,
            alignment=TA_CENTER,
            spaceAfter=15
        )
    )

    styles.add(
        ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading2"],
            fontSize=14,
            spaceBefore=12,
            spaceAfter=8
        )
    )

    styles.add(
        ParagraphStyle(
            name="SmallCell",
            parent=styles["Normal"],
            fontSize=7,
            leading=9,
            wordWrap="CJK"
        )
    )

    elements = []

    # TITLE
    elements.append(
        Paragraph(
            "AI Data Analyst Copilot Report",
            styles["ReportTitle"]
        )
    )

    elements.append(
        Paragraph(
            "Automated Dataset Analysis Report",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    # DATASET OVERVIEW
    rows, columns = df.shape

    missing_values = df.isnull().sum()

    duplicate_rows = int(df.duplicated().sum())

    overview_data = [
        ["Metric", "Value"],
        ["Total Rows", str(rows)],
        ["Total Columns", str(columns)],
        ["Duplicate Rows", str(duplicate_rows)],
        ["Missing Cells", str(int(missing_values.sum()))]
    ]

    elements.append(
        Paragraph("1. Dataset Overview", styles["SectionHeading"])
    )

    overview_table = Table(
        overview_data,
        colWidths=[65 * mm, 65 * mm]
    )

    overview_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")
        ])
    )

    elements.append(overview_table)

    # COLUMN INFORMATION
    elements.append(
        Paragraph("2. Column Information", styles["SectionHeading"])
    )

    column_data = [["Column Name", "Data Type"]]

    for column in df.columns:
        column_data.append([
            str(column),
            str(df[column].dtype)
        ])

    column_table = Table(
        column_data,
        repeatRows=1
    )

    column_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 6)
        ])
    )

    elements.append(column_table)

    # MISSING VALUES
    elements.append(
        Paragraph("3. Missing Value Analysis", styles["SectionHeading"])
    )

    missing_data = [["Column", "Missing Values"]]

    for column, count in missing_values.items():
        missing_data.append([
            str(column),
            str(int(count))
        ])

    missing_table = Table(
        missing_data,
        repeatRows=1
    )

    missing_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 6)
        ])
    )

    elements.append(missing_table)

    # NUMERIC STATISTICS
    elements.append(
        Paragraph("4. Numeric Statistics", styles["SectionHeading"])
    )

    numeric_df = df.select_dtypes(include="number")

    if not numeric_df.empty:

        statistics = numeric_df.describe().round(2)

        stats_data = [
            ["Statistic"] + [str(col) for col in statistics.columns]
        ]

        for index, row in statistics.iterrows():
            stats_data.append(
                [str(index)] + [
                    str(value) for value in row.values
                ]
            )

        stats_table = Table(
            stats_data,
            repeatRows=1
        )

        stats_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("FONTSIZE", (0, 0), (-1, -1), 7),
                ("PADDING", (0, 0), (-1, -1), 5)
            ])
        )

        elements.append(stats_table)

    else:

        elements.append(
            Paragraph("No numeric columns available.", styles["Normal"])
        )

    # CATEGORICAL ANALYSIS
    elements.append(
        Paragraph("5. Categorical Analysis", styles["SectionHeading"])
    )

    categorical_df = df.select_dtypes(
        include=["object", "category", "string"]
    )

    for column in categorical_df.columns:

        elements.append(
            Paragraph(
                escape(str(column)),
                styles["Heading3"]
            )
        )

        counts = categorical_df[column].value_counts().head(10)

        category_data = [["Value", "Count"]]

        for value, count in counts.items():
            category_data.append([
                Paragraph(escape(str(value)), styles["SmallCell"]),
                str(int(count))
            ])

        category_table = Table(
            category_data,
            repeatRows=1
        )

        category_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 5)
            ])
        )

        elements.append(category_table)
        elements.append(Spacer(1, 8))

    # DATASET PREVIEW
    elements.append(
        Paragraph("6. Dataset Preview (First 10 Rows)", styles["SectionHeading"])
    )

    preview_df = df.head(10).copy()

    preview_data = [
        [
            Paragraph(escape(str(column)), styles["SmallCell"])
            for column in preview_df.columns
        ]
    ]

    for _, row in preview_df.iterrows():

        preview_data.append([
            Paragraph(
                escape(str(value)),
                styles["SmallCell"]
            )
            for value in row.values
        ])

    preview_table = Table(
        preview_data,
        repeatRows=1
    )

    preview_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("PADDING", (0, 0), (-1, -1), 5)
        ])
    )

    elements.append(preview_table)

    # DATA QUALITY
    elements.append(
        Paragraph("7. Data Quality Observations", styles["SectionHeading"])
    )

    elements.append(
        Paragraph(
            f"Total missing cells: {int(missing_values.sum())}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Duplicate rows: {duplicate_rows}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Generated using AI Data Analyst Copilot.",
            styles["Normal"]
        )
    )

    # PAGE NUMBER
    def add_page_number(canvas, doc):

        canvas.saveState()

        canvas.setFont("Helvetica", 8)

        canvas.drawRightString(
            landscape(A4)[0] - 15 * mm,
            8 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        elements,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    buffer.seek(0)

    return buffer.getvalue()


# --------------------------------------------------

