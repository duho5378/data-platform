{{ config(
    materialized='table',
    order_by=['event_timestamp']
) }}

with events as (
    select * from {{ ref('int_events_enriched') }}
)

select
    event_id,
    event_timestamp,
    event_type,
    event_name,
    user_id,
    session_id,
    event_source
from events
