from pathlib import Path

IGNORE_DIRS = {
    "node_modules",
    ".git",
    "__pycache__",
    "venv",
    ".idea",
    ".vscode"
}


class RepositoryExplorer:

    def __init__(self, repo_path):
        self.repo_path = Path(repo_path)

    def scan_repository(self):

        files = []

        for file in self.repo_path.rglob("*"):

            if any(part in IGNORE_DIRS for part in file.parts):
                continue

            if file.is_file():
                files.append(file)

        return files

    def build_summary(self):

        files = self.scan_repository()

        summary = {
            "project_type": "Node.js",
            "framework": "Express.js",
            "files": []
        }

        for file in files:

            try:
                content = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

                summary["files"].append(
                    {
                        "path": str(file.relative_to(self.repo_path)),
                        "content": content
                    }
                )

            except Exception:
                pass

        return summary