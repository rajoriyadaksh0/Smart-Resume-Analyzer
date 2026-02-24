import os
from datetime import datetime


def generate_markdown_report(report_content: str, output_filename: str = "resume_analysis_report") -> str:
    """
    Saves a complete resume analysis report as a formatted Markdown (.md) file to disk.
    Creates an 'output' directory if it does not already exist.

    Args:
        report_content: The full markdown-formatted content of the analysis report.
        output_filename: Base name for the output file without extension. 
                         A timestamp will be appended automatically. Defaults to 'resume_analysis_report'.

    Returns:
        A confirmation string with the absolute path where the report was saved,
        or an error message if the save failed.
    """
    try:
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{output_filename}_{timestamp}.md"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(report_content)

        return f"✅ Report successfully saved to: {os.path.abspath(filepath)}"
    except Exception as e:
        return f"❌ Error saving report: {str(e)}"
