SELECT
    usecase,
    POSTCODE,
    CASE
        WHEN country_count = 1 THEN 'N'
        WHEN country_count > 1 THEN 'Y'
    END AS is_multi_country,
    _area,
    _district,
    '' as _sector
FROM (

    SELECT
        '0000002' as usecase,
        district as POSTCODE,
        COUNT(DISTINCT country) AS country_count,
        area as _area,
        district as _district
    FROM
        address_data
    WHERE
        district IS NOT NULL
        AND district <> ''
        AND area = ANY(%s)  -- Filter districts by areas from Case001
    GROUP BY
        area, district
    HAVING
        MAX(country) = 'S' -- This ensures 'S' is in the group

) AS results -- The subquery needs an alias
ORDER BY
    usecase, POSTCODE;
