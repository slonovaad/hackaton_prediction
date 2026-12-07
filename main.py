import csv
from collections import defaultdict

def count_by_value(d, key, value):
    return len([i for i in d if i[key] == value])

def add_ratio_to_arr(arr, d, key, value):
    value_count = count_by_value(d, key, value)
    arr.append(value_count / len(d))

def process_csv(filename: str, result_filename: str):
    '''
    столбцы:
    Команда, Пол, Вуз, Курс, Направление подготовки, Тимлид, Место
    результат:
    название, количество участников, доля девочек,
    доля МАИ, доля ФУ, доля других, соотношение МАИ и не МАИ,
    доля 1 курса, доля 2 курса, доля 3 курса, доля 4 курса,
    доля ПМИ, доля ФИИТ, доля ИВТ, доля других, доля (вуз + направление),
    вуз тимлида, курс тимлида, направление тимлида
    '''
    commands_members = defaultdict(list)
    with open(filename, 'r', newline='', encoding='utf-8') as csv_file:
        reader = csv.reader(csv_file)
        f = False
        for row in reader:
            if not f:
                f = True
                continue
            command, gender, university, grade, profile, is_teamlead, place = row
            print(command, gender, university, grade, profile, is_teamlead, place)
            if university not in ('МАИ', 'ФУ'):
                university = 'ДР'
            if profile not in ('ПМИ', 'ФИИТ', 'ИВТ'):
                profile = 'ДР'
            commands_members[command].append({
                'gender': gender,
                'university': university,
                'grade': int(grade),
                'profile': profile,
                'is_teamlead': bool(int(is_teamlead)),
                'place': int(place)
            })

        header = ['name', 'members_count', 'girls',
                  'mai', 'fu', 'other_university', 'mai_to_not_mai',
                  'grade1', 'grade2', 'grade3', 'grade4',
                  'pmi', 'fiit', 'ivt', 'other_profile',
                  'mai_pmi', 'mai_fiit', 'mai_ivt', 'mai_other',
                  'fu_pmi', 'fu_fiit', 'fu_ivt', 'fu_other',
                  'other_pmi', 'other_fiit', 'other_ivt', 'other_other',
                  'teamlead_university', 'teamlead_grade', 'teamlead_profile',]
        result_table = [header]
        for command, members in commands_members.items():
            count_members = len(members)
            line = [command, count_members]

            girls_count = count_by_value(members, 'gender', 'ж')
            line.append(girls_count / count_members)

            add_ratio_to_arr(line, members, 'university', 'МАИ')
            add_ratio_to_arr(line, members, 'university', 'ФУ')
            add_ratio_to_arr(line, members, 'university', 'ДР')

            add_ratio_to_arr(line, members, 'grade', 1)
            add_ratio_to_arr(line, members, 'grade', 2)
            add_ratio_to_arr(line, members, 'grade', 3)
            add_ratio_to_arr(line, members, 'grade', 4)

            add_ratio_to_arr(line, members, 'profile', 'ПМИ')
            add_ratio_to_arr(line, members, 'profile', 'ФИИТ')
            add_ratio_to_arr(line, members, 'profile', 'ИВТ')
            add_ratio_to_arr(line, members, 'profile', 'ДР')

            mai_pmi_count = len([i for i in members if i['university'] == 'МАИ' and i['profile'] == 'ПМИ'])
            line.append(mai_pmi_count / count_members)
            mai_fiit_count = len([i for i in members if i['university'] == 'МАИ' and i['profile'] == 'ФИИТ'])
            line.append(mai_fiit_count / count_members)
            mai_ivt_count = len([i for i in members if i['university'] == 'МАИ' and i['profile'] == 'ИВТ'])
            line.append(mai_ivt_count / count_members)
            mai_other_count = len([i for i in members if i['university'] == 'МАИ' and i['profile'] == 'ДР'])
            line.append(mai_other_count / count_members)

            fu_pmi_count = len([i for i in members if i['university'] == 'ФУ' and i['profile'] == 'ПМИ'])
            line.append(fu_pmi_count / count_members)
            fu_fiit_count = len([i for i in members if i['university'] == 'ФУ' and i['profile'] == 'ФИИТ'])
            line.append(fu_fiit_count / count_members)
            fu_ivt_count = len([i for i in members if i['university'] == 'ФУ' and i['profile'] == 'ИВТ'])
            line.append(fu_ivt_count / count_members)
            fu_other_count = len([i for i in members if i['university'] == 'ФУ' and i['profile'] == 'ДР'])
            line.append(fu_other_count / count_members)

            other_pmi_count = len([i for i in members if i['university'] == 'ДР' and i['profile'] == 'ПМИ'])
            line.append(other_pmi_count / count_members)
            other_fiit_count = len([i for i in members if i['university'] == 'ДР' and i['profile'] == 'ФИИТ'])
            line.append(other_fiit_count / count_members)
            other_ivt_count = len([i for i in members if i['university'] == 'ДР' and i['profile'] == 'ИВТ'])
            line.append(other_ivt_count / count_members)
            other_other_count = len([i for i in members if i['university'] == 'ДР' and i['profile'] == 'ДР'])
            line.append(other_other_count / count_members)

            teamlead = {}
            for i in members:
                if i['is_teamlead']:
                    teamlead = i
                    break

            line.append(teamlead['university'])
            line.append(teamlead['grade'])
            line.append(teamlead['profile'])

            result_table.append(line)

    with open(result_filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(result_table)



process_csv('ai_challenge_commands.csv', 'commands_table.csv')

print("Done")