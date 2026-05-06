with events as (
    select * from {{ ref('stg_events') }}
),

-- Here we would join with user data or do deduplication
deduped_events as (
    select *
    from events
    where status = 'success'
      -- Deduplication by idempotency_key using ClickHouse LIMIT 1 BY clause
      LIMIT 1 BY idempotency_key
)

select * from deduped_events
