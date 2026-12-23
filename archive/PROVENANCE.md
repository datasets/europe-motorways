# Provenance

All files retrieved 23 December 2026 with User-Agent `DataHub (datahub.io)`. ec.europa.eu's robots.txt does not bar the paths used. The raw files are on disk only, not in git, because they hold figures for the UK after 2018 and for Kosovo that Eurostat's open licence does not cover.

| File | URL | Last updated by Eurostat | sha256 |
|---|---|---|---|
| road_if_motorwa.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/road_if_motorwa/A.MWAY.KM.?format=SDMX-CSV | 13/12/26 23:00:00 | d3f0380b7fbb23b28781fcdf07569585790f4e7979fc3d02d7421e127b4554db |
| reg_area3.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/reg_area3/ (land area L0008, list of countries in scripts/build.py) | 22/01/26 23:00:00 | ad12d9b58cb9f1949819d5e049833fba18a258ba37a1dc4698e3eb85971d9744 |
| demo_pjan.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_pjan/A.NR.TOTAL.T.?format=SDMX-CSV | 10/12/26 23:00:00 | 25a076382bc404117b55922d846931ab8ac69cca87acc7dd0ce5ff4a910c74c6 |

## Terms

https://ec.europa.eu/eurostat/help/copyright-notice: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Editorial content is licensed under CC BY 4.0. "When reuse involves translations of publications or modifications to the data or text, this must be stated clearly to the end user of the information. A disclaimer regarding the non-responsibility of Eurostat shall be included."

Exception, not for commercial reuse: "Data for countries other than: Member States of the European Union (EU); Member States of the European Free Trade Association (EFTA); official EU acceding and candidate countries." In this table that means Kosovo, which is left out, and the UK since it left the EU on 31 January 2020. UK figures are kept up to 2018, when it was a member, and those for 2021 to 2024 are left out. Neither the table nor its metadata names any other exception.

## Definition

Eurostat's glossary (https://ec.europa.eu/eurostat/statistics-explained/index.php/Glossary:Motorway): "A motorway is a road specially designed and built for motor vehicle traffic, which does not directly provide access to the properties bordering on it", with separated carriageways, no crossings at the same level and motorway signs. Entry and exit lanes and urban motorways are included. Lengths are at 31 December. The metadata (https://ec.europa.eu/eurostat/cache/metadata/en/road_if_esms.htm, 3 June 2026) has no notes by country; it says breaks "that cannot be avoided are flagged", but some are not.

## What each country counts, checked against national sources

- Spain: Eurostat's 15,886 km for 2024 equals "Autopistas y autovías" in the Transport Ministry's yearbook, as reproduced by Murcia's statistics office (https://econet.carm.es/inicio/-/crem/sicrem/PU_datosBasicos/pdf/sec101.pdf): 1,902 km of toll motorway and 13,984 km of autovías and free motorways (.../PU_Transporte/pdf/sec2.pdf). "Carreteras multicarril", 1,806 km, are separate and not in the Eurostat figure. City streets run by town halls are not covered.
- Germany, Autobahn only: Eurostat's 13,259 km for 2025 equals the Bundesautobahnen total at 1 January 2026 (Längenstatistik 2026, table 1). Table 2b gives 3,559 km of federal highways with two carriageways.
- Germany, East and West: at 1 January 1970 West Germany had 4,110 km (Bundestag paper 12/2113, https://dserver.bundestag.de/btd/12/021/1202113.pdf), which is Eurostat's figure for 1969. At 1 January 1981 it had 7,539 km; with East Germany's 1,687 km (Statistisches Jahrbuch der DDR 1982) that makes 9,226, against Eurostat's 9,225 for 1980. For 1990 the paper gives 8,959 + 1,895 = 10,854, Eurostat's figure exactly. For 1970 the same sum gives 4,461 + 1,413 = 5,874 against Eurostat's 6,061: closer than West Germany alone, but not a match. That Eurostat's figures from 1970 include East Germany is our reading of these sums; Eurostat does not say so.
- Poland: Eurostat's 1,897 km for 2025 equals the motorway total from Statistics Poland, which gives 3,519.1 km of expressways (some of them single carriageway) separately.
- Slovakia: 495 km in 2019 is motorways alone. 818 km in 2020 is motorways (521) plus expressways (297) in the Slovak road databank.
- Czechia: expressways became motorways when a new law took effect at the turn of 2016 (Ministry of Transport leaflet, October 2015, https://md.gov.cz/getattachment/Media/Media-a-tiskove-zpravy/Novela-zakona-o-pozemnich-komunikacich-rychlosti/nove_pojeti_letak.pdf.aspx). Eurostat flags the break.
- Montenegro is 0 in every year to 2024 in Eurostat's table; we have not checked this against a national source.

## Changes made

Codes replaced by country names. Blank rows dropped. E-roads, the table's other measure, left out. `series` and `note` added by hand in scripts/build.py. Densities use land area for the same year and population on 1 January of that year. No Eurostat figure is altered.
