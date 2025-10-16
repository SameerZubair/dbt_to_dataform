import argparse
from converter import convert_dbt_to_dataform
from utils import find_dbt_projects

def main():
    parser = argparse.ArgumentParser(description="Convert a DBT project to a Dataform project.")
    parser.add_argument("dbt_project_path", help="The path to the DBT project.")
    parser.add_argument("dataform_project_path", help="The path to the output Dataform project.")
    args = parser.parse_args()

    # Find DBT projects
    dbt_projects = find_dbt_projects(args.dbt_project_path)
    if not dbt_projects:
        print(f"No DBT projects found in {args.dbt_project_path}")
        return

    # For simplicity, convert the first project found
    convert_dbt_to_dataform(dbt_projects[0], args.dataform_project_path)
    print(f"Successfully converted {dbt_projects[0]} to {args.dataform_project_path}")

if __name__ == "__main__":
    main()