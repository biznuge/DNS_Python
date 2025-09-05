SELECT
    usecase,
    UPRN,
    POSTCODE,
    is_multi_country,
    _area,
    _district,
    _sector,
    _postcode,
    _uprn,
    country,
    town_name,
    administrative_area
FROM (

    SELECT
        '0000005' as usecase,
        a.uprn as UPRN,
        a.postcode_locator as POSTCODE,
        CASE
            WHEN mc.country_count = 1 THEN 'N'
            WHEN mc.country_count > 1 THEN 'Y'
        END AS is_multi_country,
        a.area as _area,
        a.district as _district,
        a.sector as _sector,
        a.postcode_locator as _postcode,
        a.uprn as _uprn,
        a.country,
        a.town_name,
        a.administrative_area
    FROM
        address_data a
    JOIN (
        SELECT 
            postcode_locator,
            COUNT(DISTINCT country) as country_count
        FROM address_data
        WHERE postcode_locator IS NOT NULL AND postcode_locator <> ''
        GROUP BY postcode_locator
        HAVING COUNT(DISTINCT country) > 1
    ) mc ON a.postcode_locator = mc.postcode_locator
    WHERE
        a.postcode_locator IS NOT NULL
        AND a.postcode_locator <> ''
        AND a.postcode_locator = ANY(%s)  -- Filter properties by multi-country postcodes from Case004

) AS results
ORDER BY
    usecase, POSTCODE, UPRN;
