SELECT
    usecase,
    POSTCODE,
    CASE
        WHEN country_count = 1 THEN 'N'
        WHEN country_count > 1 THEN 'Y'
    END AS is_multi_country,
    _area,
    '' as _district,
    '' as _sector
FROM (
    -- Your original query is nested here, without the ORDER BY
    SELECT
        '0000001' as usecase,
        area as POSTCODE,
        COUNT(DISTINCT country) AS country_count,
        area as _area
        
    FROM
        address_data
    WHERE
        area IS NOT NULL
        AND area <> ''
    GROUP BY
        area
    HAVING
        MAX(country) = 'S' -- This ensures 'S' is in the group

) AS results -- The subquery needs an alias
ORDER BY
    usecase, POSTCODE;