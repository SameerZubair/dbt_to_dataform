-- models/example_with_refs.sql
SELECT * FROM {{ ref('example') }}
UNION ALL
SELECT * FROM {{ source('my_source', 'my_table') }}