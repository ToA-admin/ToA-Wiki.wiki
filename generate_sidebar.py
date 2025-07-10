

factions = "Factions.md"
mechanics = "Mechanics.md"
units = "Units.md"
buildings = "Buildings.md"

sidebar = ["# [Home](Home)"]

with open(factions, "r", encoding="utf-8") as f:
    for line in f:
        sidebar.append(line)
with open(mechanics, "r", encoding="utf-8") as f:
    for line in f:
        sidebar.append(line)
with open(units, "r", encoding="utf-8") as f:
    for line in f:
        sidebar.append(line)
with open(buildings, "r", encoding="utf-8") as f:
    for line in f:
        sidebar.append(line)

for i in range(len(sidebar)):
    if sidebar[i].startswith('#'):
        sidebar[i] = '#' + sidebar[i]
    sidebar[i] = sidebar[i].strip()
        
with open("_Sidebar.md", "w", encoding="utf-8") as f:
    f.write('\n'.join(sidebar))
