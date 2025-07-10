import os

units_folder = "Buildings"
output_file = "Buildings.md"

md_files = [f for f in os.listdir(units_folder) if f.endswith(".md") and f != "README.md"]

lines = ["# List of Buildings\n"]


# CHANGE HERE FOR OTHER MODS
carthaginian = ["## Carthaginian Buildings\n"]
celtic = ["## Celtic Buildings\n"]
greek = ["## Greek Buildings\n"]
italic = ["## Italic Buildings\n"]
roman = ["## Roman Buildings\n"]

for md_file in sorted(md_files):
    path = os.path.join(units_folder, md_file)
    with open(path, "r", encoding="utf-8") as f:
        # find first non-empty line
        for line in f:
            stripped = line.strip()
            if stripped:
                title = stripped[2:]
                break
        else:
            title = md_file  # fallback if file is empty
    # add as markdown link
    md_file = md_file.replace('.md', '')
    # CHANGE HERE FOR OTHER MODS
    if md_file.startswith('carthaginian_'):
        carthaginian.append(f"- [{title}]({md_file})")
    if md_file.startswith('celtic_'):
        celtic.append(f"- [{title}]({md_file})")
    if md_file.startswith('greek_'):
        greek.append(f"- [{title}]({md_file})")
    if md_file.startswith('italic_'):
        italic.append(f"- [{title}]({md_file})")
    if md_file.startswith('roman_'):
        roman.append(f"- [{title}]({md_file})")

# CHANGE HERE FOR OTHER MODS
cultures = [carthaginian, celtic, greek, italic, roman]

for culture in cultures:
    for line in culture:
        lines.append(line)

# write output
with open(output_file, "w", encoding="utf-8") as f:
    f.write('\n'.join(lines))

print(f"README.md generated with {len(md_files)} entries.")