import json
from datetime import datetime
from pathlib import Path


class ExecutionReportGenerator:

    def __init__(self, reports_directory):

        self.reports_directory = Path(reports_directory)

        self.reports_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def generate_report(self, report_data):

        project_name = report_data.get(
            "project_name",
            "generated_project"
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        report_name = f"{project_name}_report_{timestamp}"

        markdown_path = (
            self.reports_directory / f"{report_name}.md"
        )

        json_path = (
            self.reports_directory / f"{report_name}.json"
        )

        self._generate_markdown(
            report_data,
            markdown_path
        )

        self._generate_json(
            report_data,
            json_path
        )

        return {
            "markdown": markdown_path,
            "json": json_path
        }

    def _generate_markdown(self, data, path):

        lines = [
            "# Agentic Software Factory - Execution Report",
            "",
            f"**Project:** {data.get('project_name', 'Unknown')}",
            f"**Description:** {data.get('user_request', 'Not available')}",
            f"**Start Time:** {data.get('start_time', 'Unknown')}",
            f"**End Time:** {data.get('end_time', 'Unknown')}",
            f"**Total Duration:** {data.get('total_duration_seconds', 0):.2f} seconds",
            f"**Final Status:** {data.get('final_status', 'Unknown')}",
            "",
            "## Agent Execution Summary",
            "",
            "| Stage | Status | Duration (seconds) |",
            "|---|---|---:|"
        ]

        for stage in data.get("stages", []):

            lines.append(
                f"| {stage.get('name', 'Unknown')} "
                f"| {stage.get('status', 'Unknown')} "
                f"| {stage.get('duration_seconds', 0):.2f} |"
            )

        lines.extend([
            "",
            "## Development Summary",
            "",
            f"- Files generated: {data.get('files_generated', 0)}",
            f"- Debugging attempts: {data.get('debugging_attempts', 0)}",
            "",
            "## Testing Summary",
            "",
            f"- Tests executed: {data.get('tests_executed', 0)}",
            f"- Tests passed: {data.get('tests_passed', 0)}",
            f"- Tests failed: {data.get('tests_failed', 0)}",
            f"- Test errors: {data.get('test_errors', 0)}",
            f"- Tests skipped: {data.get('tests_skipped', 0)}",
            "",
            "## Generated Files",
            ""
        ])

        for file in data.get("generated_files", []):

            lines.append(f"- `{file}`")

        lines.extend([
            "",
            "## Execution Notes",
            "",
            data.get("notes", "No additional notes."),
            ""
        ])

        path.write_text(
            "\n".join(lines),
            encoding="utf-8"
        )

    def _generate_json(self, data, path):

        path.write_text(
            json.dumps(data, indent=4, default=str),
            encoding="utf-8"
        )
