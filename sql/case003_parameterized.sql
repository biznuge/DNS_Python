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
        AND district = ANY(%s)  -- Filter sectors by districts from Case002
    GROUP BY
        area, district, sector
    -- No HAVING clause needed since we're already filtering by multi-country districts

) AS results -- The subquery needs an alias
ORDER BY
    usecase, POSTCODE;
