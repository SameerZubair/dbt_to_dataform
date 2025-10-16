import os
import re
import yaml

def convert_dbt_to_dataform(dbt_project_path, dataform_project_path):
    """
    Converts a DBT project to a Dataform project.
    """
    dataform_definitions_path = os.path.join(dataform_project_path, "definitions")
    os.makedirs(dataform_definitions_path, exist_ok=True)

    # Read materialization from dbt_project.yml
    dbt_project_yml_path = os.path.join(dbt_project_path, "dbt_project.yml")
    with open(dbt_project_yml_path, "r") as f:
        dbt_project_yml = yaml.safe_load(f)
    materialization = dbt_project_yml.get("models", {}).get("sample_dbt_project", {}).get("example", {}).get("+materialized", "view")


    dbt_models_path = os.path.join(dbt_project_path, "models")
    for root, _, files in os.walk(dbt_models_path):
        for file in files:
            if file.endswith(".sql"):
                dbt_model_path = os.path.join(root, file)
                with open(dbt_model_path, "r") as f:
                    dbt_sql = f.read()

                dataform_sqlx, sources = convert_dbt_sql_to_dataform_sqlx(dbt_sql, materialization)

                # Create a separate file for declaring sources
                if sources:
                    source_declarations = "\n".join(
                        f'const {source_name}_{table_name} = source("{source_name}", "{table_name}");'
                        for source_name, table_name in sources
                    )
                    with open(os.path.join(dataform_definitions_path, "sources.js"), "w") as f:
                        f.write(source_declarations)

                relative_path = os.path.relpath(dbt_model_path, dbt_models_path)
                dataform_model_path = os.path.join(
                    dataform_definitions_path,
                    relative_path
                ).replace(".sql", ".sqlx")

                os.makedirs(os.path.dirname(dataform_model_path), exist_ok=True)
                with open(dataform_model_path, "w") as f:
                    f.write(dataform_sqlx)

def convert_dbt_sql_to_dataform_sqlx(dbt_sql, materialization="view"):
    """
    Converts a DBT SQL query to a Dataform SQLX query.
    """
    # Convert refs
    dataform_sqlx = re.sub(
        r"\{\{\s*ref\(['\"]([^'\"]+)['\"]\)\s*\}\}",
        r'${ref("\1")}',
        dbt_sql
    )

    # Convert sources and collect them
    sources = re.findall(
        r"\{\{\s*source\(['\"]([^'\"]+)['\"],\s*['\"]([^'\"]+)['\"]\)\s*\}\}",
        dataform_sqlx
    )
    dataform_sqlx = re.sub(
        r"\{\{\s*source\(['\"]([^'\"]+)['\"],\s*['\"]([^'\"]+)['\"]\)\s*\}\}",
        r'${source("\1", "\2")}',
        dataform_sqlx
    )

    return f"""config {{ type: "{materialization}" }}

{dataform_sqlx}
""", sources