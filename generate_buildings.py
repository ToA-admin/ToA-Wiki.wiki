import shutil
import os
import re

modfolder = 'D:/ToA_versions/Greeks'

path_to_edu = modfolder + '/data/export_descr_unit.txt'
path_to_utext = modfolder + '/data/text/export_units.txt'
path_to_edb = modfolder + '/data/export_descr_buildings.txt'
path_to_text = modfolder + '/data/text/export_buildings.txt'
path_to_ebi = modfolder + '/data/text/expanded_bi.txt'

path_to_card = modfolder + '/data/ui/png/buildings/#CULTURE_BUILDING_NAME.PNG'
dst_card = "C:/Users/emts2/Desktop/toa-wiki/ToA-Wiki.wiki/Buildings/Images/CULTURE_BUILDING_NAME.PNG"

with open(path_to_edb, "r", encoding="utf-8") as f:
    edb_lines = f.readlines()

with open(path_to_text, "r", encoding="utf-16le") as f:
    text_lines = f.readlines()
    
with open(path_to_ebi, "r", encoding="utf-16le") as f:
    ebi_lines = f.readlines()
    
with open(path_to_edu, "r", encoding="utf-8") as f:
    edu_lines = f.readlines()
    
with open(path_to_utext, "r", encoding="utf-16le") as f:
    utext_lines = f.readlines()

def find_line(start, lines):
    for line in lines:
        if line[0] == start:
            return line
    return None
        
def find_next_line(start, lines):
    for i in range(len(lines)):
        if lines[i].startswith(start):
            return lines[i+1]
    return None
        
def find_line_text(start, lines):
    for i in range(len(lines)):
        if lines[i].startswith(start):
            return lines[i]
    return None


roman = ["roman", ["romans_julii", "romans_brutii", "romans_scipii", "romans_senate", "roman_empire"], None]
carthaginian = ["carthaginian", ["carthage", "carthage_hannonian", "carthage_barcid", "carthage_magonid", "numidia"], "eastern"]
greek = ["greek", ["greek_cities", "thebes", "corinth", "syracuse", "athens", "eretria", "argos", "pergamon", "massilia"], "roman"]
italic = ["italic", ["samnites", "etruscans"], "roman"]
celtic = ["celtic", ["spain", "turdetani", "celtiberi"], "barbarian"]

cultures = [roman, carthaginian, greek, italic, celtic]

# building format: [name, requirements, capabilities, cost, turns, settlement_level, upgrade]
#buildings = []

#for line in edb_lines:
#    if line.startswith("\t\t"):

def parse_buildings(filename):
    buildings = []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    current_building = ""
    current_requirements = ""
    current_capabilities = []
    current_cost = ""
    current_turns = ""
    current_settlement_level = ""
    current_upgrade = None

    line = 0
    while line < len(lines):
        if lines[line].startswith("\t\t") and not lines[line].strip() == '' and not (lines[line].strip()[0] == '{' or lines[line].strip()[0] == '}'):
            current_building = lines[line].strip().split()[0]
            current_requirements = ' '.join(lines[line].strip().split()[1:])
            while not lines[line].strip() == 'capability':
                #print(current_building + " " + lines[line].strip())
                line += 1
            while not lines[line].strip() == '{':
                line += 1
            line += 1
            while lines[line].strip() != '}':
                if not "not is_player" in lines[line]:
                    current_capabilities.append(lines[line].strip())
                line += 1
            
            while not lines[line].strip().startswith("construction"):
                line += 1
            current_turns = lines[line].strip().split()[1]
            while not lines[line].strip().startswith("cost"):
                line += 1
            current_cost = lines[line].strip().split()[1]
            while not lines[line].strip().startswith("settlement_min"):
                line += 1
            current_settlement_level = lines[line].strip().split()[1]
            while not lines[line].strip() == 'upgrades':
                line += 1
            while not lines[line].strip() == '{':
                line += 1
            line += 1
            while lines[line].strip() != '}':
                current_upgrade = lines[line].strip()
                line += 1

            buildings.append([current_building, current_requirements, current_capabilities, current_cost, current_turns, current_settlement_level, current_upgrade])

            current_building = ""
            current_requirements = ""
            current_capabilities = []
            current_cost = ""
            current_turns = ""
            current_settlement_level = ""
            current_upgrade = None
        else:
            line += 1

    return buildings

building_template = "# BUILDING_NAME\n\n![](Buildings/Images/CULTURE_BUILDING_CODE.PNG)\n\n| COST denarii | TIME turns | SETTLEMENT_LEVEL | Upgrades to UPGRADE |\n|------|------|------------------|---------------------|\n\nDESCRIPTION\n\n### Available to:\n\nFACTIONS\n\n### Requirements:\n\nREQUIREMENTS\n\n### Effects:\n\nEFFECTS\n"

# roman = ["roman", ["romans_julii", "romans_brutii", "romans_scipii", "romans_senate", "roman_empire"], None]
# carthaginian = ["carthaginian", ["carthage", "carthage_hannonian", "carthage_barcid", "carthage_magonid", "numidia"], "eastern"]
# greek = ["greek", ["greek_cities", "thebes", "corinth", "syracuse", "athens", "eretria", "argos", "pergamon", "massilia"], "roman"]
# italic = ["italic", ["samnites", "etruscans"], "roman"]
# celtic = ["celtic", ["spain", "turdetani", "celtiberi"], "barbarian"]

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
    
def translate_agent_type(agent):
    if agent == 'spy':
        return 'Spies'
    if agent == 'merchant':
        return 'Merchants'
    if agent == 'diplomat':
        return 'Diplomats'
    if agent == 'assassin':
        return 'Assassins'
    
def find_dummy_effect_text(dummy):
    line = find_line_text('{' + dummy + '}', ebi_lines)
    line = line.replace('{' + dummy + '}', '').strip()
    return line

def find_unit_names(type):
    line = find_next_line("type             " + type, edu_lines)
    dic = line.strip().split()[1]
    name = ' '.join(find_line_text("{" + dic + "}", utext_lines).split()[1:])
    return dic, name

def get_recruit_effect(l):
    unit = ''
    word = 0
    while not l[word].endswith('"'):
        unit += ' ' + l[word]
        word += 1
    unit += ' ' + l[word]
    unit = unit.strip().replace('"', '')
    exp = l[word+1]
    dic, name = find_unit_names(unit)
    res = '[' + name + '](' + dic + ')'
    if exp != '0':
        res += ' (Exp ' + exp + ')'
    return "Allows recruitment of " + res
    

def translate_building_capability(cap, culture):
    cap = cap.split()
    if cap[0] == 'population_growth_bonus':
        if int(cap[2]) * 5 >= 0:
            return "+" + str(int(cap[2]) * 0.5) + "%" + " Growth"
        else:
            return str(int(cap[2]) * 0.5) + "%" + " Growth"
    elif cap[0] == 'population_health_bonus':
        if int(cap[2]) * 5 >= 0:
            return "+" + str(int(cap[2]) * 0.5) + "%" + " Health"
        else:
            return str(int(cap[2]) * 0.5) + "%" + " Health"
    elif cap[0] == 'trade_base_income_bonus':
        if int(cap[2]) * 5 >= 0:
            return "+" + str(int(cap[2]) * 5) + "%" + " Trade"
        else:
            return str(int(cap[2]) * 5) + "%" + " Trade"
    elif cap[0] == 'trade_fleet':
        return "+" + cap[1] + " Trade Fleet"
    elif cap[0] == 'taxable_income_bonus':
        if int(cap[2]) * 5 >= 0:
            return "+" + cap[2] + "%" + " Taxes"
        else:
            return cap[2] + "%" + " Taxes"
    elif cap[0] == 'mine_resource':
        if int(cap[1]) * 5 >= 0:
            return "+" + str(int(cap[1]) * 50) + " Mining Income"
        else:
            return str(int(cap[1]) * 50) + " Mining Income"
    elif cap[0] == 'farming_level':
        if cap[1] == 'bonus':
            cap.pop(1)
        if int(cap[1]) * 5 >= 0:
            return "+" + str(int(cap[1]) * 0.5) + "%" + " Growth and +" + str(int(cap[1]) * 80) + " Income"
        else:
            return str(int(cap[1]) * 0.5) + "%" + " Growth and -" + str(int(cap[1]) * 80) + " Income"
    elif cap[0] == 'road_level':
        return "Upgraded Roads"
    elif cap[0] == 'gate_strength':
        return "Upgraded Gateway"
    elif cap[0] == 'gate_defences':
        return "Upgraded Gatehouse"
    elif cap[0] == 'wall_level':
        return "Upgraded Walls"
    elif cap[0] == 'tower_level':
        return "Upgraded Towers"
    elif cap[0] == 'road_level':
        return "Upgraded Roads"
    elif cap[0] == 'armour':
        if cap[1] == 'bonus':
            cap.pop(1)
        return "+" + cap[1] + " Armour Upgrade"
    elif cap[0] == 'weapon_simple':
        if cap[1] == 'bonus':
            cap.pop(1)
        return "+" + cap[1] + " Light Weapons Upgrade"
    elif cap[0] == 'weapon_bladed':
        if cap[1] == 'bonus':
            cap.pop(1)
        return "+" + cap[1] + " Heavy Weapons Upgrade"
    elif cap[0] == 'weapon_missile':
        if cap[1] == 'bonus':
            cap.pop(1)
        return "+" + cap[1] + " Missile Weapons Upgrade"
    elif cap[0] == 'stage_games' and culture[0] == 'roman':
        return "Allows Staging Games"
    elif cap[0] == 'stage_races' and culture[0] == 'roman':
        return "Allows Staging Races"
    elif cap[0] == 'recruits_morale_bonus':
        return "+" + cap[2] + " Morale for troops recruited in the settlement"
    elif cap[0] == 'recruits_exp_bonus':
        return "+" + cap[2] + " Experience for troops recruited in the settlement"
    elif cap[0] == 'happiness_bonus':
        if int(cap[2]) * 5 >= 0:
            return "+" + str(int(cap[2]) * 5) + "%" + " Happiness"
        else:
            return str(int(cap[2]) * 5) + "%" + " Happiness"
    elif cap[0] == 'law_bonus':
        if int(cap[2]) * 5 >= 0:
            return "+" + str(int(cap[2]) * 5) + "%" + " Law"
        else:
            return str(int(cap[2]) * 5) + "%" + " Law"
    elif cap[0] == 'construction_cost_bonus_religious':
        return "-" + cap[2] + "%" + " Cost when building temples"
    elif cap[0] == 'construction_cost_bonus_military':
        return "-" + cap[2] + "%" + " Cost when building military buildings"
    elif cap[0] == 'construction_cost_bonus_defensive':
        return "-" + cap[2] + "%" + " Cost when building walls"
    elif cap[0] == 'construction_cost_bonus_other':
        return "-" + cap[2] + "%" + " Cost when building civilian buildings"
    elif cap[0] == 'construction_time_bonus_religious':
        return "-" + cap[2] + "%" + " Time when building temples"
    elif cap[0] == 'construction_time_bonus_military':
        return "-" + cap[2] + "%" + " Time when building military buildings"
    elif cap[0] == 'construction_time_bonus_defensive':
        return "-" + cap[2] + "%" + " Time when building walls"
    elif cap[0] == 'construction_time_bonus_other':
        return "-" + cap[2] + "%" + " Time when building civilian buildings"
    elif cap[0] == 'extra_recruitment_points':
        return "+" + cap[1] + " Extra recruitment points"
    elif cap[0] == 'extra_construction_points':
        return "+" + cap[1] + " Extra construction points"
    elif cap[0] == 'agent':
        return "Allows the recruitment of " + translate_agent_type(cap[1])
    elif cap[0] == 'dummy':
        return find_dummy_effect_text(cap[1])
    elif cap[0] == 'recruit':
        return get_recruit_effect(cap[1:])
    return None
    
def factions_requirement(culture, req):
    if culture[0] + ',' in req:
        return culture[0]
    res = []
    for faction in culture[1]:
        if faction + ',' in req:
            res.append(faction)
    return res

def get_buildings_required(culture, req):
    req = req.strip().split()
    res = ''
    pop_list = []
    for i in range(len(req)):
        if req[i] == "building_present_min_level":
            pop_list.append(i)
            name = req[i+2]
            text = find_line_text("{" + name + "_" + culture[0] + "}", text_lines)
            if not text:
                text = find_line_text("{" + name + "}", text_lines)
            text = ' '.join(text.split()[1:]).strip()
            res += '[' + text + '](' + culture[0] + '_' + name + '), '
    i = len(pop_list) - 1
    while i >= 0:
        req.pop(pop_list[i] + 2)
        req.pop(pop_list[i] + 1)
        req.pop(pop_list[i])
        i -= 1
    
    req = ' '.join(req).replace('and ', '').replace('or ', '')

    return res, req

def translate_major_event(me):
    if me == 'marian_reforms':
        return "[Marian Reforms](Marian_Reforms)"
    if me == 'legion_reforms':
        return "[Legion Reforms](Legion_Reforms)"
    if me == 'imperial_reforms':
        return "[Imperial Reforms](Imperial_Reforms)"
    if me == 'carthage_cataphract_elephant':
        return "[Indian Elephants](Carthaginian_Elephants) available in Carthage"
    if me == 'carthage_unified':
        return "Carthage is unified"
    
def get_reforms_required(req):
    req = req.strip().split()
    res = ''
    pop_list = []
    for i in range(len(req)):
        if req[i] == "major_event":
            name = req[i+1]
            text = translate_major_event(name.replace('"', ''))
            neg = False
            if i != 0:
                if req[i-1] == 'not':
                    neg = True
            if text:
                if neg:
                    res += 'not ' + text + ', '
                else:
                    res += text + ', '
            pop_list.append((i, neg))
    i = len(pop_list) - 1
    while i >= 0:
        req.pop(pop_list[i][0] + 1)
        req.pop(pop_list[i][0])
        if pop_list[i][1]:
            req.pop(pop_list[i][0] - 1)
        i -= 1

    req = ' '.join(req)

    return res, req

def overlap(ownership, culture):
    if culture[0] in ownership:
        return 'total'
    res = []
    for faction in ownership:
        if faction in culture[1]:
            res.append(faction)
    if len(res) == 0:
        return res
    is_total = True
    for faction in culture[1]:
        if not faction in res:
            is_total = False

    if is_total:
        return 'total'
    return res

def find_unit_ownership(l):
    unit = ''
    word = 0
    while not l[word].endswith('"'):
        unit += ' ' + l[word]
        word += 1
    unit += ' ' + l[word]
    unit = unit.strip().replace('"', '')

    res = []
    this_unit = False
    for line in edu_lines:
        if line.startswith("type             " + unit):
            this_unit = True
        elif this_unit and line.startswith("ownership"):
            res = line.replace("ownership", '').strip().split(',')
            for i in range(len(res)):
                res[i] = res[i].strip()
            return res

roman_dominions = ['[Subjugated Polity](occupied_settlement)',
                   '[Aligned Polity](annexed_settlement)',
                   '[Allied Polity](integrated_city)',
                   '[Roman Polity](industrial_city)',
                   '[Core Polity](core_city)']
# building format: [name, requirements, capabilities, cost, turns, settlement_level, upgrade]
buildings = parse_buildings(path_to_edb)
for building in buildings:
    print(building[0])
    for culture in cultures:
        present = False
        whole_culture = False
        if culture[0] in building[1]:
            present = True
            whole_culture = True
        for faction in culture[1]:
            if faction in building[1]:
                present = True
        

        if present:
            this_building = building_template.replace("COST", building[3]).replace("TIME", building[4]).replace("BUILDING_CODE", building[0])

            building_req = ' '.join(building[1].strip().split()[1:])
            building_req = re.sub(r'factions\s*\{[^}]*\}\s*(and\s*)?', '', building_req)
            building_req = building_req.replace(' and ', ' ').replace(' or ', ' ')
            if building_req.startswith('and '):
                building_req = building_req[4:]
            elif building_req.startswith('or '):
                building_req = building_req[3:]
            if culture[0] != 'roman':
                building_req = building_req.replace('roman_dominion_1', '')
                building_req = building_req.replace('roman_dominion_2', '')
                building_req = building_req.replace('roman_dominion_3', '')
                building_req = building_req.replace('roman_dominion_4', '')
                building_req = building_req.replace('roman_dominion_5', '')
                if building_req.strip() == '':
                    this_building = this_building.replace("### Requirements:\n\nREQUIREMENTS\n\n", '')
                else:
                    b, building_req = get_buildings_required(culture, building_req)
                    if b != '':
                        b = ' - ' + b[:-2] + '\n'
                    r, building_req = get_reforms_required(building_req)
                    if r != '':
                        r = ' - ' + r[:-2] + '\n'
                    if building_req.strip() != '':
                        this_building = this_building.replace("REQUIREMENTS", b + r + ' - ' + building_req)
                    else:
                        this_building = this_building.replace("REQUIREMENTS", b + r)
            else:
                if building_req.strip() == '':
                    this_building = this_building.replace("### Requirements:\n\nREQUIREMENTS\n\n", '')
                else: 
                    b, building_req = get_buildings_required(culture, building_req)
                    if b != '':
                        b = ' - ' + b[:-2] + '\n'
                    r, building_req = get_reforms_required(building_req)
                    if r != '':
                        r = ' - ' + r[:-2] + '\n'
                    if "roman_dominion_" in building_req:
                        n = 0
                        for word in building_req.split():
                            if word.startswith('roman_dominion_'):
                                n = word[-1]
                        building_req = building_req.replace('roman_dominion_1', '')
                        building_req = building_req.replace('roman_dominion_2', '')
                        building_req = building_req.replace('roman_dominion_3', '')
                        building_req = building_req.replace('roman_dominion_4', '')
                        building_req = building_req.replace('roman_dominion_5', '')
                        dominion_str = ' - ' + roman_dominions[int(n) - 1] + '\n'
                    if building_req.strip() != '':
                        this_building = this_building.replace("REQUIREMENTS", b + r + dominion_str + ' - ' + building_req)
                    else:
                        this_building = this_building.replace("REQUIREMENTS", b + r + dominion_str)

            building_name = find_line_text("{" + building[0] + "_" + culture[0] + "}", text_lines)
            building_description = find_next_line("{" + building[0] + "_" + culture[0] + "_desc}", text_lines)

            if not building_name:
                for faction in culture[1]:
                    building_name = find_line_text("{" + building[0] + "_" + faction + "}", text_lines)
                    if building_name:
                        break
                if not building_name:
                    building_name = find_line_text("{" + building[0] + "}", text_lines)
            if not building_description:
                for faction in culture[1]:
                    building_description = find_next_line("{" + building[0] + "_" + faction + "_desc}", text_lines)
                    if building_description:
                        break
                if not building_description:
                    building_description = find_next_line("{" + building[0] + "_desc}", text_lines)

            building_name = ' '.join(building_name.split()[1:]).strip()

            building_description = building_description.replace('\\n', '\n')

            this_building = this_building.replace("BUILDING_NAME", building_name).replace("DESCRIPTION", building_description)

            if building[6]:
                upgrade_name = find_line_text("{" + building[6] + "_" + culture[0] + "}", text_lines)
                if not upgrade_name:
                    upgrade_name = find_line_text("{" + building[6] + "}", text_lines)
                upgrade_name = ' '.join(upgrade_name.split()[1:]).strip()

                upgrade_building = None
                for b in buildings:
                    if b[0] == building[6]:
                        upgrade_building = b
                upgrade_present = False
                if culture[0] in upgrade_building[1]:
                    upgrade_present = True
                for faction in culture[1]:
                    if faction in upgrade_building[1]:
                        upgrade_present = True
                if upgrade_present:
                    this_building = this_building.replace("UPGRADE", "[" + upgrade_name + "](" + culture[0] + '_' + building[6] + ')')
                else:
                    this_building = this_building.replace(" Upgrades to UPGRADE |", '').replace("---------------------|", '')

            else:
                this_building = this_building.replace(" Upgrades to UPGRADE |", '').replace("---------------------|", '')

            if building[5] == "village":
                this_building = this_building.replace("SETTLEMENT_LEVEL", "Village")
            elif building[5] == "town":
                this_building = this_building.replace("SETTLEMENT_LEVEL", "Town")
            elif building[5] == "large_town":
                this_building = this_building.replace("SETTLEMENT_LEVEL", "Large Town")
            elif building[5] == "city":
                this_building = this_building.replace("SETTLEMENT_LEVEL", "Minor City")
            elif building[5] == "large_city":
                this_building = this_building.replace("SETTLEMENT_LEVEL", "Large City")
            elif building[5] == "huge_city":
                this_building = this_building.replace("SETTLEMENT_LEVEL", "Huge City")

            available_to = ''
            faction_template = ' - [TEXT](NAME)\n'
            if whole_culture:
                for faction in culture[1]:
                    available_to += faction_template.replace("TEXT", translate_faction_name(faction)).replace("NAME", faction)

            else:
                for faction in culture[1]:
                    if faction in building[1]:
                        available_to += faction_template.replace("TEXT", translate_faction_name(faction)).replace("NAME", faction)

            this_building = this_building.replace("FACTIONS", available_to)

            
            # TO DO: Effects
            eff_list = []
            for eff in building[2]:
                if building[0] == 'army_barracks' and culture[0] == 'carthaginian':
                    print("here")
                eff = eff.split("requires")
                cap = eff[0].strip()
                req = None
                ignore = False
                if len(eff) > 1:
                    req = eff[1].strip()
                    if "is_toggled" in req:
                        ignore = True
                cap_text = translate_building_capability(cap, culture)
                if cap_text and req and not ignore:
                    faction_approved = True
                    if 'factions {' in req:
                        faction_approved = False
                        if not factions_requirement(culture, req) == []:
                                faction_approved = True
                                all_factions = True
                                if not culture[0] in factions_requirement(culture, req):
                                    for faction in culture[1]:
                                        if not faction in factions_requirement(culture, req):
                                            all_factions = False
                                    if not all_factions:
                                        cap_text += ' ('
                                        for faction in factions_requirement(culture, req):
                                            cap_text += '[' + translate_faction_name(faction) +'](' + faction + '), '
                                        cap_text = cap_text[:-2] + ')'
                                req = re.sub(r'factions\s*\{[^}]*\}\s*(and\s*)?', '', req)

                    if cap.strip().startswith('recruit '):
                        ownership = find_unit_ownership(cap.strip().split()[1:])
                            
                        if overlap(ownership, culture) != [] and overlap(ownership, culture) != 'total':
                            cap_text += ' ('
                            for faction in overlap(ownership, culture):
                                cap_text += "[" + translate_faction_name(faction) + "](" + faction + "), "
                            cap_text = cap_text[:-2] + ')'
                        elif not overlap(ownership, culture) == 'total':
                            faction_approved = False

                    req_buildings, req = get_buildings_required(culture, req)
                    if req_buildings != '':
                        cap_text += ' (needs ' + req_buildings[:-2] + ')'
                    req_me, req = get_reforms_required(req)
                    if req_me != '':
                        cap_text += ' (with ' + req_me[:-2] + ')'
                    
                    if req.strip() != 'and' and req.strip() != 'or':
                        cap_text += ' ' + req


                    if faction_approved:
                        eff_list.append(cap_text)
                
                elif cap_text and not req and not ignore:
                    if not cap.strip().startswith('recruit '):
                        eff_list.append(cap_text)
                    else:
                        ownership = find_unit_ownership(cap.strip().split()[1:])
                        if overlap(ownership, culture) == 'total':
                            eff_list.append(cap_text)
                        elif overlap(ownership, culture) != []:
                            cap_text += ' ('
                            for faction in overlap(ownership, culture):
                                cap_text += "[" + translate_faction_name(faction) + "](" + faction + "), "
                            cap_text = cap_text[:-2] + ')'
                            eff_list.append(cap_text)

            effects_str = ''
            for effect in eff_list:
                effects_str += ' - ' + effect + '\n'
            this_building = this_building.replace("EFFECTS", effects_str)
            this_building = this_building.replace("no_other_temple", "No other temples in the settlement")

            src = path_to_card.replace("BUILDING_NAME", building[0]).replace("CULTURE", culture[0])
            dst = dst_card.replace("BUILDING_NAME", building[0]).replace("CULTURE", culture[0])
            if not os.path.exists(src) and culture[2]:
                src = path_to_card.replace("BUILDING_NAME", building[0]).replace("CULTURE", culture[2])
                dst = dst_card.replace("BUILDING_NAME", building[0]).replace("CULTURE", culture[2])
                this_building = this_building.replace("CULTURE", culture[2])
            else:
                this_building = this_building.replace("CULTURE", culture[0])

            if os.path.exists(src):
                shutil.copy(src, dst)

                    
            this_building = this_building.replace('with not', 'without')

            output = "Buildings/" + culture[0] + '_' + building[0] + ".md"
            with open(output, "w", encoding="utf-8") as f:
                f.write(this_building)

