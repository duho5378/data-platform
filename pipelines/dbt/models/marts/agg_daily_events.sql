{{ config(
    materialized='table',
    order_by=['event_date', 'event_type', 'event_name']
) }}

with fct_events as (
    select * from {{ ref('fct_events') }}
)

select
    toDate(event_timestamp) as event_date,
    event_type,
    event_name,
    count(distinct event_id) as total_events,
    count(distinct user_id) as unique_users
from fct_events
group by 1, 2, 3
