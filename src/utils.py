import os

def find_dbt_projects(start_path):
    """
    Finds all dbt_project.yml files in a given directory.
    """
    dbt_projects = []
    for root, _, files in os.walk(start_path):
        if "dbt_project.yml" in files:
            dbt_projects.append(root)
    return dbt_projects