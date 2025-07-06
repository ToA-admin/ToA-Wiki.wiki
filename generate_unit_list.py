import os

units_folder = "Units"
output_file = "Units.md"

md_files = [f for f in os.listdir(units_folder) if f.endswith(".md") and f != "README.md"]

lines = ["# List of Units\n"]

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
    lines.append(f"- [{title}]({md_file})")

# write output
with open(output_file, "w", encoding="utf-8") as f:
    f.write('\n'.join(lines))

print(f"README.md generated with {len(md_files)} entries.")