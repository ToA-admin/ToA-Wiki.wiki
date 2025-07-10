import shutil
import os

# CHANGE HERE FOR OTHER MODS
modfolder = 'D:/ToA_versions/Greeks'

path_to_edu = modfolder + '/data/export_descr_unit.txt'
path_to_text = modfolder + '/data/text/export_units.txt'

# CHANGE HERE FOR OTHER MODS
# Create a folder structure the same as the units/ folder (unit_info isn't actually used so don't worry about it) in the mod, but with all cards converted to png
# If you don't want certain units to appear, keep in mind this will filter out any units it cannot find a unit card of
path_to_card = modfolder + '/data/ui/png/units/FACTION/#UNIT_NAME.PNG'
path_to_info = modfolder + '/data/ui/png/unit_info/FACTION/UNIT_NAME_info.PNG'

dst_card = "C:/Users/emts2/Desktop/toa-wiki/ToA-Wiki.wiki/Units/Images/#UNIT_NAME.PNG"
dst_info = "C:/Users/emts2/Desktop/toa-wiki/ToA-Wiki.wiki/Units/Images/UNIT_NAME_info.PNG"

with open(path_to_edu, "r", encoding="utf-8") as f:
    edu_lines = f.readlines()

with open(path_to_text, "r", encoding="utf-16le") as f:
    text_lines = f.readlines()

def find_line(start, lines):
    for line in lines:
        if line[0] == start:
            return line
        
def find_next_line(start, lines):
    for i in range(len(lines)):
        if lines[i].startswith(start):
            return lines[i+1]
        
def find_line_text(start, lines):
    for i in range(len(lines)):
        if lines[i].startswith(start):
            return lines[i]

for i in range(len(edu_lines)):
    if edu_lines[i].strip().startswith(';'):
        edu_lines[i] = '\n'

units = []
current_unit = []
for line in edu_lines:
    line = line.strip()
    if line.startswith("type"):
        if len(current_unit) > 0:
            units.append(current_unit)
        current_unit = []
    if len(line) > 0:
        current_unit.append(line.split())

unit_start = "# UNIT_NAME\n\n![](INFO_IMAGE)\n\n### Stats\n\n| Stat                | Value |\n|:------------------- | ----: |\n| Category            | CAT   |\n| Class               | CLA   |\n| Morale              | MOR   |\n| Hit Points          | HP1   |\n"

for unit in units:

    dic_name = find_line("dictionary", unit)[1]
    category = find_line("category", unit)[1]
    class_type = find_line("class", unit)[1]
    attributes = find_line("attributes", unit)
    hp = find_line("stat_health", unit)
    w1 = find_line("stat_pri", unit)
    w1a = find_line("stat_pri_attr", unit)
    w2 = find_line("stat_sec", unit)
    w2a = find_line("stat_sec_attr", unit)
    a1 = find_line("stat_pri_armour", unit)
    a2 = find_line("stat_sec_armour", unit)
    ground = find_line("stat_ground", unit)
    morale = find_line("stat_mental", unit)[1].split(',')[0]
    cost_r = find_line("stat_cost", unit)[2].split(',')[0]
    cost_u = find_line("stat_cost", unit)[3].split(',')[0]
    factions = find_line("ownership", unit)[1:]
    factions = ' '.join(factions)
    factions = factions.split(',')
    for i in range(len(factions)):
        factions[i] = factions[i].strip()

    for i in range(len(factions)):
        if factions[i] == "roman":
            factions[i] = "romans_scipii"
            factions.append("romans_julii")
            factions.append("romans_brutii")
            factions.append("romans_senate")
            factions.append("roman_empire")
            factions.append("slave")
        elif factions[i] == "greek":
            factions[i] = "thebes"
            factions.append("corinth")
            factions.append("greek_cities")
            factions.append("syracuse")
            factions.append("athens")
            factions.append("eretria")
            factions.append("argos")
            factions.append("pergamon")
            factions.append("massilia")
        elif factions[i] == "barbarian":
            factions[i] = "gauls"
        elif factions[i] == "celtic":
            factions[i] = "celtiberi"
            factions.append("turdetani")
            factions.append("spain")
        elif factions[i] == "italic":
            factions[i] = "samnites"
            factions.append("etruscans")
        elif factions[i] == "egyptian":
            factions[i] = "egypt"
        elif factions[i] == "eastern":
            factions[i] = "parthia"
        elif factions[i] == "carthaginian":
            factions[i] = "carthage_barcid"
            factions.append("carthage")
            factions.append("carthage_hannonian")
            factions.append("carthage_magonid")
            factions.append("numidia")

    if "mercenary_unit" in ' '.join(attributes):
        factions = 'merc'

    #name = ' '.join(find_line_text("{" + dic_name + "}", text_lines).split()[1:])
    #descr_line = find_next_line("{" + dic_name + "_descr}", text_lines).split("\n\n")
    #abilities = ' - ' + descr_line[0].replace('\n', '\n - ')
    #description = "\n\n".join(descr_line[1:])

    name = ' '.join(find_line_text("{" + dic_name + "}", text_lines).split()[1:])

    raw_descr = find_next_line("{" + dic_name + "_descr}", text_lines)
    decoded_descr = raw_descr.encode('utf-8').decode('unicode_escape')
    descr_line = decoded_descr.split("\n\n")

    abilities = ' - ' + descr_line[0].replace('\n', '\n - ')
    description = "\n\n".join(descr_line[1:])

    l_unit_start = unit_start.replace("INFO_IMAGE", "Images/"+dic_name+"_info.PNG")
    l_unit_start = l_unit_start.replace("CAT", category).replace("CLA", class_type).replace("MOR", morale).replace("HP1", hp[1].split(',')[0])
    l_unit_start = l_unit_start.replace("UNIT_NAME", name)

    content = l_unit_start

    if category == "cavalry" and hp[2] != '0':
        content += "| Mount Hit Points    | " + hp[2] + "   |\n"

    pat = w1[1].split(',')[0]
    pch = w1[2].split(',')[0]
    content += "| Primary Attack      | " + pat + "   |\n| Primary Charge      | " + pch + "   |\n"

    sat = w2[1].split(',')[0]
    sch = w2[2].split(',')[0]
    if sat != '0':
        content += "| Secondary Attack      | " + sat + "   |\n| Secondary Charge      | " + sch + "   |\n"

    arm = a1[1].split(',')[0]
    dfs = a1[2].split(',')[0]
    shd = a1[3].split(',')[0]
    content += "| Armour              | " + arm + "   |\n| Defense Skill       | " + dfs + "   |\n| Shield              | " + shd + "   |\n"

    mar = a2[1].split(',')[0]
    mds = a2[2].split(',')[0]
    if category == "cavalry" and mar != '0':
        content += "| Mount Armour        | " + mar + "   |\n| Mount Defense Skill | " + mds + "   |\n"

    content += "| Recruitment Cost    | " + cost_r + "   |\n| Upkeep Cost         | " + cost_u + "   |\n\n"

    if abilities != '':
        content += "### Abilities\n\n" + abilities + "\n\n"

    content += "### Description\n\n" + description + '\n'

    if factions == 'merc':
        l_src_info = path_to_info.replace("UNIT_NAME", dic_name).replace("FACTION", 'merc')
        l_dst_info = dst_info.replace("UNIT_NAME", dic_name).replace("FACTION", 'merc')
        
        #l_src_card = path_to_card.replace("UNIT_NAME", dic_name).replace("FACTION", 'mercs')
        #l_dst_card = dst_card.replace("UNIT_NAME", dic_name).replace("FACTION", 'mercs')

        if os.path.exists(l_src_info):
            shutil.copy(l_src_info, l_dst_info)
            #shutil.copy(l_src_card, l_dst_card)

            output = "Units/" + dic_name + ".md"
            with open(output, "w", encoding="utf-8") as f:
                f.write(content)
                
    else:
        found = False
        l_src_info = ''
        l_src_card = ''
        l_dst_info = ''
        l_dst_card = ''
        for faction in factions:
            l_src_info = path_to_info.replace("UNIT_NAME", dic_name).replace("FACTION", faction)
            l_dst_info = dst_info.replace("UNIT_NAME", dic_name).replace("FACTION", faction)
            
            #l_src_card = path_to_card.replace("UNIT_NAME", dic_name).replace("FACTION", faction)
            #l_dst_card = dst_card.replace("UNIT_NAME", dic_name).replace("FACTION", faction)

            if os.path.exists(l_src_info):
                found = True
                break

        if found:
            print(dic_name)
            shutil.copy(l_src_info, l_dst_info)
            #shutil.copy(l_src_card, l_dst_card)

            output = "Units/" + dic_name + ".md"
            with open(output, "w", encoding="utf-8") as f:
                f.write(content)

        

    