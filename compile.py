import os 
from playwright.sync_api import sync_playwright
from pathlib import Path

chapters_directories: list[str] = os.listdir("./chapters")
ignore_chapters: list[str] = []
for directory in chapters_directories:
      if directory.startswith("."):
            ignore_chapters.append(directory)

for directory in ignore_chapters:
      chapters_directories.remove(directory)


print(chapters_directories)
content = ""

for chapter_directory in chapters_directories:
	this_chapter= open(f"./chapters/{chapter_directory}", "r", encoding="utf-8")
	this_chapter_content = this_chapter.read()
	this_chapter.close()
	content += this_chapter_content
	content += "\n"

project_name:str = "manual_vivienda.html"

plantilla= open("./plantilla.html", "r", encoding="utf-8")
plantilla_content = plantilla.read()
plantilla.close()

project = open(project_name, "w", encoding="utf-8")
project.write(plantilla_content.replace("{{chapter}}", content))
project.close()


html_path = Path("manual_vivienda.html").resolve().as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    
    page.goto(html_path, wait_until="load")
    page.wait_for_load_state("networkidle")
    page.evaluate("document.fonts.ready")
    
    page.pdf(path="manual.pdf", print_background=True)
    browser.close()
