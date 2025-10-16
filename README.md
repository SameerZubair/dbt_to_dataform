# DBT to Dataform Converter

This agent converts a DBT (Data Build Tool) project into a Dataform project. It is designed to help teams migrate their data transformation pipelines from DBT to Google Cloud's Dataform.

## Features

*   Converts DBT models (`.sql` files) to Dataform models (`.sqlx` files).
*   Preserves the directory structure of the DBT `models` directory.
*   Creates a `definitions` directory in the Dataform project, as is standard practice.
*   Provides a command-line interface for easy conversion.

## Usage

To convert a DBT project, run the following command:

```bash
python src/main.py <path_to_dbt_project> <path_to_output_dataform_project>
```

For example:

```bash
python src/main.py ./my_dbt_project ./my_dataform_project
```

## How it Works

The agent works by performing the following steps:

1.  **Finds DBT Projects**: It searches for `dbt_project.yml` files to identify DBT projects within the specified directory.
2.  **Reads DBT Models**: It reads all the `.sql` files from the `models` directory of the DBT project.
3.  **Converts to Dataform**: It converts each DBT model into a Dataform `sqlx` file. The conversion process involves:
    *   Adding a `config` block to the top of the file to define the model type (e.g., `view`).
    *   Copying the original SQL content.
4.  **Creates Dataform Project**: It creates a new directory for the Dataform project and places the converted `sqlx` files in the `definitions` directory, mirroring the original DBT project's structure.

## Future Improvements

*   **Advanced Model Conversion**: Implement more sophisticated conversion logic to handle DBT-specific features like macros, refs, and sources, and translate them into their Dataform equivalents.
*   **Configuration File Handling**: Add support for converting DBT configuration files (`dbt_project.yml`) to Dataform's `dataform.json`.
*   **Error Handling**: Improve error handling to provide more informative messages when the conversion process fails.
*   **Testing**: Expand the test suite to cover a wider range of DBT project structures and model types.