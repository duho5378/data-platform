with source as (
    select * from {{ source('clickhouse_raw', 'raw_file_metadata') }}
),

staged as (
    select
        filename,
        size as file_size_bytes,
        content_type,
        uploaded_at,
        bucket,
        path as file_path,
        schema_version,
        idempotency_key,
        partition_path
    from source
)

select * from staged
