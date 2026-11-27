# Runtime, tools and safe execution

## 1. Skill instructions do not grant tools

The Skill provides methods and reusable templates. It does not itself grant web access, file access, image generation, code execution, spreadsheet editing, Word/PDF conversion or access to the user's connected repositories.

Before acting, inspect which tools are actually available in the current surface. Use them only for supported operations. Do not invent tool names, successful outcomes, citations or file links.

## 2. File and source access

Use uploaded conversation files or project knowledge only when they can actually be opened. If a repository is connected, use its actual contents and revision state. A repository link or a mention in project instructions is not proof that it is connected or current.

Preserve source files. Work on copies for transformations, and identify output paths precisely.

## 3. DOCX/PDF capability

If document-generation tools are available, use the reusable template and render-and-inspect workflow. If not, provide a clean structured manuscript and state that automated DOCX/PDF production was unavailable. Do not promise that a user-facing file has been generated unless the file exists and was checked.

## 4. Image capability

If image generation is available, it may create art from an approved figure brief. The output still requires scientific review, manual label/arrow placement where appropriate, rights/terms review and figure-register updates. If unavailable, provide the prompt and a placeholder description only.

## 5. Network and external references

Do not assume network access in Skill execution. If web access exists, use authoritative sources and record the access date and exact supporting locator. If access is unavailable, mark the source task pending. Do not use scripts that silently transmit project files or source content to external services.

## 6. Included scripts

Scripts in this Skill use Python's standard library only and are designed for local validation of the Skill and CSV register structure. They do not fetch URLs, upload data, call APIs or modify project workbooks. They do not establish curriculum, scientific or licensing truth.
