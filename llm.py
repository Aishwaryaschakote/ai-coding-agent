import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def analyze_repository(repository_summary, user_request):

    prompt = f"""
You are an expert AI Software Engineer.

Your task is to analyze an existing Node.js project.

Repository Type:
{repository_summary["project_type"]}

Framework:
{repository_summary["framework"]}

Repository Files:
"""

    for file in repository_summary["files"]:

        if file["path"].lower().endswith(".md"):
            continue

        prompt += f"- {file['path']}\n"

    prompt += f"""

User Requirement:

{user_request}

IMPORTANT:

Implement ONLY these features:

1. Add Tags to Notes.
2. Search Notes by Title.
3. Search Notes by Content.
4. Search Notes by Tags.

DO NOT:

- Add Categories.
- Rename existing APIs.
- Remove existing functionality.
- Modify unrelated files.

Identify ONLY the files that require modification.

Return ONLY valid JSON.

{{
    "project_summary": "",
    "relevant_files": [],
    "execution_plan": []
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip() # type: ignore

    text = text.replace("```json", "")
    text = text.replace("```", "").strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:

        print("⚠ Invalid JSON received. Retrying...")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = response.text.strip() # type: ignore
        text = text.replace("```json", "").replace("```", "").strip()

        return json.loads(text)


def generate_code(repository_summary, relevant_files, user_request):

    prompt = f"""
You are an expert Node.js and Express developer.

Update the existing project.

User Requirement:

{user_request}

IMPORTANT:

Implement ONLY:

✔ Tags
✔ Search by title
✔ Search by content
✔ Search by tags

DO NOT:

✘ Add Categories
✘ Break existing CRUD APIs
✘ Remove existing functionality

For every file below, return the COMPLETE updated source code.

"""

    for file in repository_summary["files"]:

        if file["path"] in relevant_files:

            prompt += f"""

=========================================
FILE:
{file["path"]}
=========================================

{file["content"]}

"""

    prompt += """

Return ONLY valid JSON.

Example:

{
  "files": [
    {
      "path": "app/models/note.model.js",
      "content": "FULL UPDATED SOURCE CODE"
    },
    {
      "path": "app/controllers/note.controller.js",
      "content": "FULL UPDATED SOURCE CODE"
    }
  ],
  "summary": [
    "Added tags field",
    "Implemented search",
    "Updated CRUD operations"
  ]
}

Do NOT wrap the JSON inside markdown.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip() #type:ignore

    text = text.replace("```json", "")
    text = text.replace("```", "").strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:

        print("⚠ Invalid JSON received. Retrying...")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = response.text.strip() # type: ignore
        text = text.replace("```json", "").replace("```", "").strip()

        return json.loads(text)