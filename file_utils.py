"""Обработка файлов."""
import csv
from typing import Any, Dict, List

from models import Engineer, Position, Skill, Team


def csv_files_to_objects(
    file_list: str,
) -> List[Engineer]:
    """Прочитать данные и вернуть объекты списком."""
    positions: Dict[str, Position] = {}
    teams: Dict[str, Team] = {}
    skills: Dict[str, Skill] = {}
    engineers: List[Engineer] = []

    for file_name in file_list:
        try:
            with open(file_name, mode='r', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader)

                for row in reader:
                    (
                        name,
                        position,
                        completed_tasks,
                        performance,
                        skill_data,
                        team,
                        experience_years,
                    ) = row

                    if position not in positions:
                        positions[position] = Position(position)
                    position_obj = positions[position]

                    if team not in teams:
                        teams[team] = Team(team)
                    team_obj = teams[team]

                    skill_lst = []
                    for skill in skill_data.split(', '):
                        if skill not in skills:
                            skills[skill] = Skill(skill)
                        skill_lst.append(skills[skill])

                    engineers.append(
                        Engineer(
                            name,
                            position_obj,
                            int(completed_tasks),
                            float(performance),
                            skill_lst,
                            team_obj,
                            int(experience_years),
                        )
                    )

        except Exception as e:
            print(f'Ошибка при обработке файла {file_name}: {str(e)}.')

    return engineers


def save_to_csv(
    data: List[Any],
    headers: List[str],
    filename: str,
):
    """Сохранить в csv-файл."""
    try:
        with open(filename, mode='w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            for row in data:
                writer.writerow(row)
        print(f'Результаты успешно сохранены в {filename}.')
    except Exception as e:
        print(f'Ошибка: {str(e)}')
