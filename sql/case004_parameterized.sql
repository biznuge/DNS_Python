SELECT
    usecase,
    POSTCODE,
    CASE
        WHEN country_count = 1 THEN 'N'
        WHEN country_count > 1 THEN 'Y'
    END AS is_multi_country,
    _area,
    _district,
    _sector,
    _postcode
FROM (

    SELECT
        '0000004' as usecase,
        POSTCODE_LOCATOR as POSTCODE,
        COUNT(DISTINCT country) AS country_count,
        area as _area,
        district as _district,
        sector as _sector,
        POSTCODE_LOCATOR as _postcode
    FROM
        address_data
    WHERE
        POSTCODE_LOCATOR IS NOT NULL
        AND POSTCODE_LOCATOR <> ''
        AND sector = ANY(%s)  -- Filter postcodes by sectors from Case003
    GROUP BY
        area, district, sector, POSTCODE_LOCATOR
    -- No HAVING clause needed since we're already filtering by multi-country sectors

) AS results -- The subquery needs an alias
ORDER BY
    usecase, POSTCODE;
