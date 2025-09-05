SELECT
    usecase,
    POSTCODE,
    CASE
        WHEN country_count = 1 THEN 'N'
        WHEN country_count > 1 THEN 'Y'
    END AS is_multi_country,
    _area,
    _district,
    _sector
FROM (

    SELECT
        '0000003' as usecase,
        sector as POSTCODE,
        COUNT(DISTINCT country) AS country_count,
        area as _area,
        district as _district,
        sector as _sector
    FROM
        address_data
    WHERE
        sector IS NOT NULL
        AND sector <> ''
    GROUP BY
        area, district, sector
    HAVING
        MAX(country) = 'S' -- This ensures 'S' is in the group

) AS results -- The subquery needs an alias
ORDER BY
    usecase, POSTCODE;
