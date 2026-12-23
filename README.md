Spain had about 2,000 km of motorway in 1980. It now has 16,000 km, a fifth of all the motorway in the European Union and more than any other member. This dataset gives the length of motorways in 41 European countries at the end of each year since 1970, and since 1963 for six of them.

## What stands out

- **Spain passed Italy in 1992, France in 2004 and Germany in 2007.** Its building has slowed since: about 800 km in the ten years to 2024, against 5,700 km in the ten years before 2007.
- **Poland's network is five times as long as in 2000,** up from about 360 km to 1,900 km. Romania went from 110 km in 2003 to almost 1,300 km in 2025.
- **The Netherlands has the densest network:** 83 km for every 1,000 square km of land, against 38 in Germany and 32 in Spain. Luxembourg and Belgium come next.
- **Croatia has the most for its population,** 35 km per 100,000 people. Spain has 33 and Germany 16.

## Data

- `data/motorways.csv`: length of motorways per country and year, with Eurostat's marks for estimates and breaks.
- `data/european-union.csv`: the 27 EU countries added together.
- `data/density.csv`: motorway length for each country's land area and population, latest year. Calculated by DataHub. Cyprus is understated, because its area covers the whole island.

## Caveats

- **Spain's figure includes autovías,** free dual carriageways that, by the [Spanish definition](https://econet.carm.es/inicio/-/crem/anuario/a2020/TomoI/pdf/R11_fuentes_def.pdf), do not meet every requirement of a full motorway. The 2024 total is 1,900 km of toll motorway plus [14,000 km of autovías and free motorways](https://econet.carm.es/inicio/-/crem/sicrem/PU_Transporte/pdf/sec2.pdf).
- **Germany counts only roads classed as Autobahn.** Another [3,600 km of its federal highways](https://fba.bund.de/fileadmin/user_upload/PDFs/L%C3%A4ngenstatistik/20260810_Laengenstatistik_2026.pdf) are dual carriageways; with them it would have about 16,800 km. Spain also leaves out 1,800 km of other multi-lane roads.
- **Poland's expressways are not counted.** At the end of 2025 there were [3,500 km of them](https://publikacje.new.stat.gov.pl/file/229088/download?token=ruYaFRPY), nearly twice the length of its motorways. Czechia has counted most of its expressways as motorways since 2016, and [Slovakia](https://www.cdb.sk/en/Maps-and-statistical-outputs-of-Road-Databank/Statistical-outputs/Lenght-of-the-road.alej) since 2020, so both jump in those years.
- **Germany includes East Germany from 1970.** Figures for 1963 to 1969 are for West Germany only.
- **The `series` column goes up by one at each known change in what is counted.** Other sudden jumps, such as Greece in 2009, are marked in `note`; Eurostat gives no reason for them.
- **Some years are missing,** mostly before 1990; the chart draws straight lines across them. Greece's figures since 1993 are estimates or were filled in by an EU agency.
- **The UK stops at 2018 and Kosovo is left out,** because Eurostat's open licence covers only EU, EFTA and candidate countries.

## Source and licence

Eurostat, [Length of motorways and e-roads](https://ec.europa.eu/eurostat/databrowser/view/road_if_motorwa/default/table) (road_if_motorwa), reported by national authorities, with its land area and population tables. Eurostat [defines a motorway](https://ec.europa.eu/eurostat/statistics-explained/index.php/Glossary:Motorway) as a road built for motor vehicles, with separate carriageways, no level crossings and no direct access to neighbouring property.

Licence: [CC BY 4.0](https://ec.europa.eu/eurostat/help/copyright-notice). DataHub added the notes, `series` numbers and densities. Eurostat is not responsible for this version.

## Upkeep

Updated monthly: a job checks Eurostat and saves any change that passes a data check. New figures come once a year, in December. Figures quoted here are from the update of 13 December 2026.
