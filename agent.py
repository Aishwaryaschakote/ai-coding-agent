from explorer import RepositoryExplorer
from llm import analyze_repository, generate_code

from rich.console import Console
from rich.panel import Panel

console = Console()

USER_REQUEST = "Improve the application so users can better organise and search their notes."


def write_files(files):

    for file in files:

        path = "target_repo/" + file["path"]

        with open(path, "w", encoding="utf-8") as f:
            f.write(file["content"])

        console.print(f"[green]✔ Updated:[/green] {file['path']}")


def main():

    console.print(
        Panel.fit(
            "[bold cyan]AI Coding Agent[/bold cyan]\nConversAI Labs Assignment",
            border_style="green"
        )
    )

    console.print("[yellow]🔍 Exploring Repository...[/yellow]")

    explorer = RepositoryExplorer("target_repo")

    console.print("[yellow]📂 Reading project files...[/yellow]")

    repository = explorer.build_summary()

    console.print("[green]✔ Repository scanned successfully[/green]")

    console.print("[yellow]🤖 Gemini is analyzing the repository...[/yellow]")

    analysis = analyze_repository(
        repository,
        USER_REQUEST
    )

    console.print("[green]✔ Repository analysis completed[/green]\n")

    console.print(Panel.fit("[bold]Project Summary[/bold]", border_style="cyan"))
    console.print(analysis["project_summary"])

    console.print("\n[bold cyan]Relevant Files[/bold cyan]")

    for file in analysis["relevant_files"]:
        console.print(f"✔ {file}")

    console.print("\n[bold cyan]Execution Plan[/bold cyan]")

    for step in analysis["execution_plan"]:

        if isinstance(step, dict):
            console.print(f"• {step['description']}")
        else:
            console.print(f"• {step}")

    console.print("\n[yellow]🤖 Gemini is generating updated source code...[/yellow]")

    result = generate_code(
        repository,
        analysis["relevant_files"],
        USER_REQUEST
    )

    console.print("[green]✔ Code generated successfully[/green]\n")

    console.print("[yellow]💾 Writing updated files...[/yellow]")

    write_files(result["files"])

    console.print("\n[bold cyan]Summary[/bold cyan]")

    if isinstance(result["summary"], list):

        for item in result["summary"]:
            console.print(f"• {item}")

    else:
        console.print(result["summary"])

    console.print()

    console.print(
        Panel.fit(
            "[bold green]✅ Assignment Completed Successfully[/bold green]",
            border_style="green"
        )
    )


if __name__ == "__main__":
    main()