with source as (
    select * from {{ source('clickhouse_raw', 'raw_events') }}
),

staged as (
    select
        event_id,
        schema_version,
        idempotency_key,
        event_type,
        event_name,
        source as event_source,
        status,
        created_at as event_timestamp,
        
        -- Extract common fields from JSON using ClickHouse JSON functions
        JSONExtractString(data, 'user_id') as user_id,
        JSONExtractString(data, 'session_id') as session_id,
        
        -- Keep the raw json for any specialized downstream needs
        data as raw_data
    from source
)

select * from staged
