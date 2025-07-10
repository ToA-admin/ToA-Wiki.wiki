import shutil
import os
import re

# CHANGE HERE FOR OTHER MODS
modfolder = 'D:/ToA_versions/Greeks'

path_to_edu = modfolder + '/data/export_descr_unit.txt'
path_to_text = modfolder + '/data/text/campaign_descriptions.txt'

# CHANGE HERE FOR OTHER MODS
# Create a folder somewhere where all the faction symbols are in png format
path_to_card = modfolder + '/data/ui/png/factions/symbol128_FACTION_roll.PNG'
dst_card = "C:/Users/emts2/Desktop/toa-wiki/ToA-Wiki.wiki/Factions/Images/FACTION.PNG"

with open(path_to_edu, "r", encoding="utf-8") as f:
    edu_lines = f.readlines()
with open(path_to_text, "r", encoding="utf-16le") as f:
    text_lines = f.readlines()

# CHANGE HERE FOR OTHER MODS - Same as the ones in generate_buildings.py except without the fallback culture
roman = ["roman", ["romans_julii", "romans_brutii", "romans_scipii", "romans_senate", "roman_empire"]]
carthaginian = ["carthaginian", ["carthage", "carthage_hannonian", "carthage_barcid", "carthage_magonid", "numidia"]]
greek = ["greek", ["greek_cities", "thebes", "corinth", "syracuse", "athens", "eretria", "argos", "pergamon", "massilia"]]
italic = ["italic", ["samnites", "etruscans"]]
celtic = ["celtic", ["spain", "turdetani", "celtiberi"]]
cultures = [roman, carthaginian, greek, italic, celtic]

# CHANGE HERE FOR OTHER MODS - Same as the function in generate_buildings.py, if you changed that one you can simply copy it
def translate_faction_name(faction):
    if faction == 'romans_julii':
        return "The House of Julii"
    elif faction == 'romans_brutii':
        return "The House of Brutii"
    elif faction == 'romans_scipii':
        return "The House of Scipii"
    elif faction == 'romans_senate':
        return "S.P.Q.R."
    elif faction == 'roman_empire':
        return "Roman Empire"
    elif faction == 'carthage':
        return "Council of Carthage"
    elif faction == 'carthage_hannonian':
        return "Hannonian Dynasty"
    elif faction == 'carthage_barcid':
        return "Barcid Dynasty"
    elif faction == 'carthage_magonid':
        return "Magonid Dynasty"
    elif faction == 'numidia':
        return "Numidia"
    elif faction == 'greek_cities':
        return "Sparta"
    elif faction == 'thebes':
        return "Thebes"
    elif faction == 'corinth':
        return "Corinth"
    elif faction == 'syracuse':
        return "Syracuse"
    elif faction == 'athens':
        return "Athens"
    elif faction == 'eretria':
        return "Eretria"
    elif faction == 'argos':
        return "Argos"
    elif faction == 'pergamon':
        return "Pergamon"
    elif faction == 'massilia':
        return "Massilia"
    elif faction == 'samnites':
        return "Samnites"
    elif faction == 'etruscans':
        return "Etruscans"
    elif faction == 'spain':
        return "Lusitani"
    elif faction == 'turdetani':
        return "Turdetani"
    elif faction == 'celtiberi':
        return "Celtiberi"
    
def find_faction_description(faction):
    # CHANGE HERE FOR OTHER MODS - Or don't. I'm not sure why this works different for the romans lol
    if faction.startswith('romans_'):
        faction = faction.replace("romans_", '')
    res = ''
    followup = False
    for line in text_lines:
        if line.startswith('{IMPERIAL_CAMPAIGN_' + faction.upper() + '_DESCR}'):
           res += line.replace('{IMPERIAL_CAMPAIGN_' + faction.upper() + '_DESCR}', '')
           followup = True
        elif followup and (line.startswith('{') or line.startswith('¬')):
            followup = False
        elif followup:
            res += line
    return res.replace('\\n', '\n')

def replace_culture(list):
    for item in list:
        for culture in cultures:
            if item == culture[0]:
                for faction in culture[1]:
                    list.append(faction)
    return list
        

def find_unit_ownership(unit):
    res = []
    this_unit = False
    for line in edu_lines:
        if line.startswith("dictionary       " + unit):
            this_unit = True
        elif this_unit and line.startswith("ownership"):
            res = line.replace("ownership", '').strip().split(',')
            for i in range(len(res)):
                res[i] = res[i].strip()
            return replace_culture(res)
    return res
        
def find_faction_units(faction):
    res = []
    with open('Units.md', "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith('- '):
                unit_type = line.split('(')[1].replace('(', '').replace(')', '')
                if faction in find_unit_ownership(unit_type):
                    res.append(line)
    return res

def find_faction_buildings(faction):
    res = []
    building_files = [f for f in os.listdir('Buildings') if f.endswith(".md") and f != "README.md"]
    for building in sorted(building_files):
        path = os.path.join('Buildings', building)
        in_factions_section = False
        with open(path, "r", encoding="utf-8") as f:
            title = ''
            for line in f:
                if line.startswith('# '):
                    title = line
                elif line.startswith('### Available to:'):
                    in_factions_section = True
                elif line.startswith('###') and in_factions_section:
                    in_factions_section = False

                if in_factions_section and line.startswith(' - '):
                    faction_type = line.split('(')[1].replace('(', '').replace(')', '').strip()
                    if faction_type == faction:
                        b = '- [' + title[2:].replace('\n', '') + '](' + building.replace('.md', '') + ')\n'
                        res.append(b)
    return res

def copy_faction_symbol(faction):
    l_card_path = path_to_card.replace('FACTION', faction)
    l_dst_card = dst_card.replace('FACTION', faction)

    if os.path.exists(l_card_path):
        shutil.copy(l_card_path, l_dst_card)

template = "# FACTION_NAME\n\n![](Factions/Images/FACTION_TYPE.PNG)\n\n### Culture: CULTURE_NAME\n\nDESCRIPTION\n\n## Units:\n\nUNITS\n\n## Buildings:\n\nBUILDINGS\n"

for culture in cultures:
    for faction in culture[1]:
        name = translate_faction_name(faction)
        description = find_faction_description(faction)
        units = find_faction_units(faction)
        buildings = find_faction_buildings(faction)
        copy_faction_symbol(faction)

        units_string = ''
        buildings_string = ''
        for unit in units:
            units_string += unit
        for building in buildings:
            buildings_string += building

        faction_file = template.replace("FACTION_TYPE", faction)
        faction_file = faction_file.replace('FACTION_NAME', name)
        faction_file = faction_file.replace('CULTURE_NAME', culture[0].capitalize())
        faction_file = faction_file.replace('DESCRIPTION', description)
        faction_file = faction_file.replace('UNITS', units_string)
        faction_file = faction_file.replace('BUILDINGS', buildings_string)

        output_file = 'Factions/' + faction + '.md'

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(faction_file)

faction_list = '# List of Factions\n\n'

for culture in cultures:
    faction_list += '## ' + culture[0].capitalize() + ' Culture:\n\n'
    for faction in culture[1]:
        faction_list += '- [' + translate_faction_name(faction) + '](' + faction + ')\n'

with open('Factions.md', "w", encoding="utf-8") as f:
    f.write(faction_list)