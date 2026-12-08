# How Much Would It Cost to Recreate OpenStreetMap?

<!-- Polish source SHA-256: c50be3e126da893be4ac09d6e8ccd238b015feacb4840ce9c1f3480f131d138d -->

**Three cost scenarios for building a global geospatial database, developing selected software, and providing five years of maintenance**

| Field | Value |
|---|---|
| Author | Włodzimierz Bartczak |
| Contact | wlodzimierz.bartczak@openstreetmap.pl |
| OpenStreetMap account | [Cristoffs](https://www.openstreetmap.org/user/Cristoffs) |
| Report date | 3 December 2026 |
| Currency and price basis | EUR at constant 2026 prices |
| License for the text and figures | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) |
| AI assistance | ChatGPT (OpenAI, GPT-6) and GLM-5.3 (Z.ai, via CloudFerro Sherlock). Section 17 describes how these tools were used. |

**Language:** English translation · [Polski tekst źródłowy](raport.md) · [Glossary](#18-glossary-and-abbreviations)

## Summary

A volunteer community has been developing OpenStreetMap (OSM), a global geospatial database, since 2004. The report uses OSM as a reference point to estimate the commercial cost of building a separate global database, developing selected software, and providing five years of maintenance after construction is complete.

The three scenarios differ in scope, assumed data quality, and build time.

- **Low scenario.** Data collection relies on remote sensing, the integration of existing geospatial data, and AI and machine learning. This scenario has no field verification.
- **Reference scenario.** This serves as the baseline. It includes manual review and limited field verification.
- **High scenario.** This assumes more extensive fieldwork, particularly for points of interest and small infrastructure.

The cost of developing selected software is included in the build phase. During the maintenance phase, the model covers updating and collecting data, buying new imagery, and technical operations. Initial imagery purchases for the world's land area were estimated from list prices. No quote confirming coverage and open publication rights for derived vector data at this scale is available.

The estimated total cost of each scenario is as follows.

- **EUR 1.058 billion** in the low scenario.
- **EUR 3.143 billion** in the reference scenario.
- **EUR 6.380 billion** in the high scenario.

The figures are model results under the assumptions of each scenario. Comparability with OSM in terms of functions and data quality remains unverified. In the sensitivity analysis, changes in remote data collection rates, the number of building units, and the rate of database growth had the largest effects on the reference estimate. Small infrastructure counts are less well documented, and the change in their number had a smaller effect on the estimate.

Global OSM element totals and publicly listed imagery prices refer to 30 November 2026. Category counts draw on Taginfo snapshots from different dates and the estimates described in Section 3. The full Planet PBF file was not used to verify the counts.

## 1. In Place of an Introduction

OSM data are used by map application developers and public institutions, among others. Alongside streets and building footprints, the database includes local names, crossings, accessibility information for people with disabilities, service locations, defibrillators, and inland waterway signs. Data collection draws on local knowledge, publicly available sources, aerial photographs, and satellite imagery.

Volunteers around the world add to and verify the data. As an OSM contributor, I examined the expenditure required to build a global geospatial database on a commercial basis.

OSM reflects the needs, interests, and knowledge of local communities. Fully reproducing that knowledge and valuing the community's contributions and the entire OSM software ecosystem fall outside the scope of the analysis.

## 2. Objective and Research Questions

The main objective is to estimate the cost of building a global geospatial database, developing selected software, and providing five years of maintenance in three scenarios that use OpenStreetMap data and applications as a reference.

The analysis has three specific objectives.

1. Identify which types of data are hardest and most expensive to recreate and how gaps in those data limit what the database can be used for.
2. Compare the three scenarios in terms of cost, expected quality, completeness, and potential uses.
3. Compare the hypothetical commercial expenditure with the finances of the OpenStreetMap Foundation (OSMF).

**Research questions**

- **RQ0.** What costs does each scenario imply for building a global geospatial database, developing selected software, and providing five years of maintenance?
- **RQ1.** Which types of data are hardest and most expensive to recreate? How does missing that information limit what the database can be used for?
- **RQ2.** How do costs, assumed quality and completeness, and potential uses differ across the three scenarios?
- **RQ3.** How does the estimated expenditure on maintaining a commercial database compare with OSMF's reported operating costs?

## 3. Recreation Scope and Source Data

### 3.1. Reference Snapshot

The Taginfo reading at 00:59 UTC on 30 November 2026 reported **11,028,405,003 nodes**, **1,237,889,020 ways (lines and areas)**, and **15,377,534 relations**. These figures count elements stored in the database. A single physical feature, such as a building, may be represented by an outline made up of many nodes. The repository records the values from the reading. The live Taginfo view changes as the service updates and cannot replace a copy of the original response. [Recorded values in the model inputs](data/parameters.json), [current Taginfo statistics](https://taginfo.openstreetmap.org/sources/db).

At least one tag, or descriptive attribute, was present on **300,521,015 nodes (2.72%)**. The remaining **10,727,883,988 nodes (97.28%)** had coordinates but no tags. Many of them define the paths of lines and the boundaries of areas. Their collection cost is included in the cost of creating the geometry of the feature they belong to.

The estimate also used statistics for selected tags from 28 November 2026 and data on small infrastructure tags from 15 October 2026. For some tags, the counts as of 30 November 2026 remain unconfirmed. [Model inputs](data/parameters.json).

### 3.1.1. Verification of Input Data

| Data | Source and date | Scope of verification |
|---|---|---|
| Total nodes, ways, and relations | Taginfo, 30 November 2026, 00:59 UTC | The totals from the reading were recorded. The repository does not contain a copy of the original response for that date |
| Counts of buildings, roads, points of interest (POIs), and other categories | Author's figures from 28 November 2026 and estimates | Some figures are approximate. Overlaps between categories were not checked |
| Eleven small infrastructure tags | [Taginfo reading published by GSDSI](https://www.gsdsi.com/resources/openstreetmap-amenity-tags-are-not-businesses), 15 October 2026 | The counts of occurrences for the tags listed below were used |
| Sixteen small infrastructure tags | Taginfo, 3 December 2026, 00:59 UTC | Global occurrence counts were recorded. Section 3.3 gives the scope of each count. The repository does not contain copies of the original responses |
| Satellite imagery | Averages from public price lists checked on 30 November 2026 | There is no quote for worldwide coverage or confirmation of rights to publish vector data openly |
| Labor costs, growth rates, and updates | Selected local projects and the author's estimates | No verification through a global pilot or procurement quotes |

The table gives the full inventory used in the small infrastructure taxonomy, along with related tags for transport, communications, and accessibility. The 15 October snapshot contains **9,100,912 occurrences**, and the 3 December snapshot contains **1,775,368 occurrences** used in the model. Each count shows the snapshot date and the category from which the units were transferred. A dash indicates a row with no separate count in the model. [Taxonomy and tag documentation](data/taxonomy.csv), [model inputs](data/parameters.json).

| OSM tag | Meaning | Occurrences | Treatment in the model |
|---|---|---:|---|
| `amenity=bench` | Bench for sitting. | 3,437,646 | 2026-10-15 · POIs |
| `amenity=waste_basket` | Small litter bin accessible to pedestrians. | 1,264,147 | 2026-10-15 · POIs |
| `amenity=bicycle_parking` | Bicycle parking, such as a rack or bike shelter. | 948,559 | 2026-10-15 · POIs |
| `amenity=shelter` | Small shelter from bad weather. | 691,780 | 2026-10-15 · POIs |
| `amenity=recycling` | Recycling container or collection point. | 590,231 | 2026-10-15 · POIs |
| `amenity=toilets` | Publicly accessible toilets, free or paid. | 525,351 | 2026-10-15 · POIs |
| `amenity=post_box` | Post box for sending mail. | 413,447 | 2026-10-15 · POIs |
| `amenity=drinking_water` | Drinking water point, such as a drinking fountain. | 369,864 | 2026-10-15 · POIs |
| `amenity=vending_machine` | Vending machine, for example for tickets, drinks, or snacks. | 371,887 | 2026-10-15 · POIs |
| `amenity=parking_entrance` | Car park access point, such as an entrance or exit to an underground garage. | 284,864 | 2026-10-15 · POIs |
| `amenity=fountain` | Fountain, for example one with a decorative, historic, or recreational purpose. | 203,136 | 2026-10-15 · POIs |
| `amenity=bicycle_rental` | Bicycle rental point, including a bike-share station. | 94,999 | 2026-12-03 · POIs |
| `amenity=bicycle_repair_station` | Self-service station with bicycle repair tools. | 24,091 | 2026-12-03 · POIs |
| `amenity=charging_station` | Charging station for electric vehicles. | 212,592 | 2026-12-03 · POIs |
| `amenity=give_box` | Public box or point for exchanging items free of charge. | 1,578 | 2026-12-03 · POIs |
| `amenity=taxi` | Taxi stand. | 52,594 | 2026-12-03 · POIs |
| `amenity=telephone` | Public telephone. | 74,266 | 2026-12-03 · POIs |
| `amenity=ticket_validator` | Device for scanning or validating tickets. | 15,508 | 2026-12-03 · POIs |
| `emergency=assembly_point` | Designated assembly point during an evacuation or other emergency. | 16,754 | 2026-12-03 · Other point features |
| `emergency=siren` | Outdoor warning siren. | 26,296 | 2026-12-03 · Other point features |
| `highway=elevator` | Elevator connecting routes on different levels. | 51,001 | 2026-12-03 · Other point features |
| `highway=speed_display` | Electronic sign displaying a passing vehicle’s speed. | 5,671 | 2026-12-03 · Other point features |
| `leisure=fitness_station` | Outdoor fitness station or set of exercise equipment. | 64,455 | 2026-12-03 · Other point features |
| `man_made=monitoring_station` | Monitoring station, for example for air quality, noise, or water levels. | 59,976 | 2026-12-03 · Other point features |
| `railway=level_crossing` | Level crossing where a road crosses railway tracks. | 1,006,610 | 2026-12-03 · Other point features |
| `railway=subway_entrance` | Entrance or exit for a metro station. | 54,190 | 2026-12-03 · Other point features |
| `railway=train_station_entrance` | Entrance to a railway station. | 14,787 | 2026-12-03 · Other point features |
| `amenity=public_bookcase` | Public bookcase or shelf for exchanging books. | - | Feature inventory |
| `amenity=parcel_locker` | Parcel locker for sending or collecting parcels. | - | Feature inventory |
| `amenity=waste_disposal` | Location of medium or large waste containers. | - | Feature inventory |
| `emergency=defibrillator` | Automated external defibrillator (AED). | - | Feature inventory |
| `emergency=fire_hydrant` | Fire hydrant for drawing water for firefighting. | - | Feature inventory |
| `emergency=life_ring` | Lifebuoy near water. | - | Feature inventory |
| `highway=street_lamp` | Lamp lighting a street, footway, or other public space. | - | Feature inventory |
| `highway=traffic_signals` | Traffic lights controlling the flow of traffic. | - | Feature inventory |
| `highway=crossing` | Place where pedestrians or cyclists can cross a road. | - | Feature inventory |
| `barrier=bollard` | Bollard restricting vehicle access. | - | Feature inventory |
| `barrier=stile` | Stile or narrow pedestrian passage through a fence or wall. | - | Feature inventory |
| `man_made=street_cabinet` | Street cabinet, for example for control or telecommunications equipment. | - | Feature inventory |
| `man_made=manhole` | Manhole providing access to underground infrastructure. | - | Feature inventory |
| `man_made=water_tap` | Tap or valve for drawing water. | - | Feature inventory |
| `barrier=kerb` | A kerb can be mapped as a separate feature along a footway or at a crossing. | - | Footway or crossing detail |
| `public_transport=platform` | Platform or passenger waiting area at a stop. | - | Stop infrastructure |
| `traffic_calming=table` | Flat-topped speed hump, for example at a raised pedestrian crossing. | - | Road or crossing detail |
| `man_made=manhole` + `manhole=drain` + `inlet=grate` | Drain manhole with a grated inlet. | - | Manhole type and fittings |
| `passenger_information_display=yes` | Real-time passenger information display at a stop or station. | - | Stop or station equipment |
| `highway=busway` | Dedicated bus roadway. | - | Road network |
| `man_made=street_cabinet` + `street_cabinet=traffic_control` | Street cabinet for traffic control, such as traffic signal control. | - | Street cabinet type |
| `amenity=parking` + `park_ride=yes` | Park-and-ride facility for transferring to public transport. | - | POI |
| `amenity=parking_space` + `parking_space=disabled` | Parking space reserved for people with disabilities. | - | Parking space detail |
| `restriction=loading_only` | Restricts stopping at a designated location to loading or unloading. | - | Parking or street segment detail |
| `man_made=street_cabinet` + `utility=telecom` | Telecommunications street cabinet. | - | Street cabinet type |
| `internet_access=wlan` | Wi-Fi access at a location. | - | Feature attribute |
| `tactile_paving=*` | Indicates tactile paving for blind or partially sighted people. | - | Crossing, footway, or platform attribute |
| `kerb=*` | Type or approximate height of the kerb. | - | Kerb or crossing attribute |
| `traffic_signals:sound=*` | Indicates an audible signal at pedestrian traffic lights. | - | Crossing or traffic signal attribute |

The results can be recalculated from the published parameters. Before updating the parameters, check the unit definitions, the snapshot date, and possible overlaps between categories.

**Expanding the report in 2027 - auditing feature counts**

I invite anyone who can help process the full Planet PBF file using shared classification rules to contribute to the 2027 edition. The file can be used to count OSM elements assigned to each category and identify elements that meet the criteria for more than one category. Identifying multiple records of the same physical feature and determining the number of operations needed would require separate rules and validation on a sample.

### 3.2. Costing Units

A costing unit conventionally represents one item to be recorded or verified in a given category. Unit counts approximate the workload. For example, one building can have several records, and the number of road segments depends on how the road is divided in the database. The table gives the assumed counts and rates for each scenario.

| Category | Number of units | Low [EUR/unit] | Reference [EUR/unit] | High [EUR/unit] |
|---|---:|---:|---:|---:|
| Buildings | 715,441,914 | 0.30 | 1.55 | 2.81 |
| Roads | 270,308,197 | 0.30 | 0.90 | 1.80 |
| POIs | 33,220,300 | 0.15 | 0.60 | 1.19 |
| Small infrastructure | 21,775,368 | 0.15 | 0.73 | 1.19 |
| Other lines and areas | 253,500,000 | 0.30 | 1.19 | 2.40 |
| Other point features | 245,801,172 | 0.10 | 0.30 | 0.60 |


The example tags define the scope of each category. Section 3.1.1 gives the snapshot sources and dates and explains which counts were estimated.

| Category | What each costing unit covers |
|---|---|
| Buildings | A building or its footprint, usually tagged `building=*`. Several elements with this tag can describe the same building. |
| Roads | A section of a street, road, or path, stored as a way tagged `highway=*`. Nodes define the course of the segment. |
| POIs | A feature tagged with `amenity=*`, `shop=*`, or a similar tag, such as a school, a service location, or a car park. It can be stored as a point, area, or relation. In the calculations, some `amenity=*` features were assigned to small infrastructure. |
| Small infrastructure | An individual fixture or piece of equipment, such as a bench, litter bin, hydrant, AED, or street light. Its attributes are included in the same unit. [Tag list](data/taxonomy.csv). |
| Other lines and areas | Tagged lines and areas that fall outside the other categories, such as waterways, green spaces, and boundaries. The audit script also includes the remaining relations here. |
| Other point features | Other tagged nodes representing distinct features or places, such as trees and place names. |

The audit script assigns each tagged OSM element to one category. It gives precedence to buildings (`building=*` except `no`), followed by small infrastructure, roads, POIs (`amenity=*` or `shop=*`), and the remaining elements. The road category includes OSM ways tagged `highway=*` and excludes `highway=no`, platforms (`highway=platform`), and areas tagged `area=yes`. The model counts come from other sources. The script was not run on the full Planet PBF file for this report. [Audit script](scripts/audit_planet.py), [definition of `highway=platform`](https://wiki.openstreetmap.org/wiki/Tag:highway%3Dplatform).

The building and road counts come from the 28 November 2026 snapshot. The counts for the two residual categories are estimates. A feature with both `amenity` and `shop` may be counted twice. The model uses a broad definition of POIs that includes car parks.

The model covers **21,775,368 small infrastructure units**. This figure combines an estimate of **20,000,000 units** with **1,775,368 units** assigned using the December reading described in Section 3.3. The full breakdown of transfers is shown below.

| Basis for the transfer | Category from which units were deducted | Number of units |
|---|---|---:|
| Eleven values of the `amenity` key from the October reading | POIs | 9,100,912 |
| Remainder of the estimate of 20,000,000 units | Other points | 10,899,088 |
| Values of the `amenity` key from the December reading | POIs | 475,628 |
| Nodes with other tags from the December reading | Other points | 1,299,740 |

The transfers preserve the total number of units across all categories. Assigning the remainder of the estimate to the other-points pool is a model assumption based on aggregate counts. Section 3.1.1 shows the assignments for the observed tags. Checking for overlaps between categories and identifying multiple records of the same feature require a separate audit.

The calculations assume that 3% of small infrastructure features are inside buildings. The low and reference scenarios omit these features. The high scenario counts them in the same category and includes them in the assumption of 50% additional features identified in the field.

### 3.3. Scope of Small Infrastructure

Small infrastructure includes benches, street litter bins, bicycle racks, hydrants, automated external defibrillators (AEDs), street lights, bollards, post boxes, utility cabinets, manholes, drinking fountains, ticket machines, parcel lockers, and selected accessibility features. Tags such as `tactile_paving=*`, `kerb=*`, and `traffic_signals:sound=*` describe the attributes of these features. The model includes them in the cost of collecting data on the feature itself. [Main tags](data/taxonomy.csv).

This category also includes equipment and locations used in managing cities. Transport examples include rail and metro entrances, elevators, ticket validators, taxi stands, bike-share stations, self-service bicycle repair stations, charging stations, speed displays, and railway level crossings. Other examples include environmental monitoring stations, warning sirens, emergency assembly points, public telephones, community exchange boxes, and outdoor fitness equipment.

The model assigns **1,775,368 costing units** to this category based on the Taginfo snapshot from 3 December 2026 (00:59 UTC). All OSM element types were counted for `amenity` tags, and only nodes were counted for the other keys. These global counts also cover features outside cities. The model deducts the corresponding counts from POIs or other point features as shown in the table in Section 3.1.1. [Taginfo API documentation](https://taginfo.openstreetmap.org/taginfo/apidoc), [recorded counts in the model inputs](data/parameters.json).

Equipment and attributes such as a departure display at a stop, audible signals at a crossing, a drain inlet on a mapped manhole, or Wi-Fi at a building are recorded with the feature they belong to. Telecom and traffic signal control cabinets fall under the existing utility cabinet type. Dedicated busways are counted in the road network, and park-and-ride facilities are counted as POIs. Accessible parking and loading zone designations add detail to parking spaces, parking facilities, or street segments. These data can guide passengers to the right station entrance and support accessibility assessments and delivery planning.

Specialized and local registers cover some of these items, and OSM brings many types together in a single global database. Omitting the category would limit analyses of accessibility, urban amenities, safety, and emergency response. Reliable data on indoor fixtures require sources other than satellite imagery. [OpenStreetMap Wiki, street furniture](https://wiki.openstreetmap.org/wiki/Street_furniture).

## 4. Cost Estimation Method

The model uses a *bottom-up* method. For each category, the cost of collecting data is the number of operations multiplied by the applicable unit rate. Imagery, software, and infrastructure are added to the cost of the data. The calculations cover two stages.

1. **Initial recreation** takes 4, 6, or 8 years, depending on the scenario. It includes updates to data that become outdated while the database is being built.
2. **Maintenance** lasts five years from the end of the initial build. Costs are calculated separately for each year.

Results are presented in **EUR at constant 2026 prices**. Amounts calculated in USD were converted at the ECB reference rate for 30 November 2026, when EUR 1 equaled USD 1.0894. The calculations exclude inflation forecasts and discounting of future expenditure. [ECB reference rates for 30 November 2026](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/11/20261130.pdf).

The following equation gives the total cost for scenario `s`.

```math
K_s=K_{\mathrm{initial\ data},s}+K_{\mathrm{initial\ imagery},s}+K_{\mathrm{software},s}+K_{\mathrm{initial\ infrastructure},s}+\sum_{t=1}^{5}K_{\mathrm{maintenance},s,t}.
```

Model parameters vary by data category `i`, scenario `s`, and year `t`, among other factors.

| Symbol | Definition |
|---|---|
| `N[s,i]` | Number of costing units assigned to the category |
| `c[s,i]` | Unit cost of initial collection |
| `p_w[s,i]` | Share of units requiring field verification |
| `p_n[s,i]` | Additional units discovered in the field as a share of those identified beforehand |
| `c_t` | Fixed cost of one field operation, EUR 2.57 |
| `g[s]` | Annual growth rate in the number of units assumed in the model |
| `r[i]` | Annual share of units requiring updates |
| `w[s,i]` | Update cost as a share of the initial collection cost |
| `A[k]`, `P[k]` | Area and imagery rate for a terrain class |

Identifying a new feature in the field is charged to fieldwork. For a feature collected remotely, the model may include the cost of collection and subsequent field verification. The model distinguishes the costs of buying and processing imagery and carrying out field checks.

Order-of-magnitude comparisons use an extrapolated cost per km² (*top-down*) and the costs of projects involving similar work. A rate per unit area does not capture differences in feature density and complexity well, and the projects used for comparison differ in scope from this analysis. The main estimate comes from the bottom-up model.

## 5. Three Scenarios and Expected Quality

| Area of comparison | Low | Reference | High |
|---|---|---|---|
| Initial recreation | 4 years | 6 years | 8 years |
| Main method | Automation and freely available registers | Automation and manual mapping | Automation, manual mapping, and checks at selected locations |
| Field data collection | None | Limited | More extensive where other reliable sources are unavailable |
| Buildings | Footprints collected remotely, with possible gaps | More manual review | Field verification mainly of building use |
| Roads | Possible topology and attribute errors | More frequent corrections | Checks at selected problem locations |
| POIs | Substantial gaps and outdated information | Some gaps filled | Extensive gap filling and verification |
| Small infrastructure | Limited mapping from available sources | Partial recreation, including selected street fixtures and transport access features | More extensive verification, including selected interiors and interchange facilities |
| Indoor features | Outside scope | Outside scope | Selected features |
| Geographic coverage | Possible large gaps in some regions | Smaller gaps | Broadest coverage achievable with the available methods |

The reference scenario assumes **6 years** to build the database. Alongside remote data collection, it includes manual review, filling gaps, and limited field verification. The low scenario assumes **4 years** because it relies mainly on automation and integration of available data, with no fieldwork. The high scenario assumes **8 years** to allow for organizing more extensive fieldwork, incorporating its results into the database, and checking the quality of the data collected.

The build time varies by two years on either side of the reference scenario to make the scenarios comparable. Estimating actual delivery times would require assessing team productivity and determining which tasks can run in parallel. In each scenario, five years of maintenance begin once the database is built.

The table describes the expected quality in each scenario. In the low scenario, automatically detected errors can be corrected and gaps can be filled as new sources become available. In the high scenario, field verification focuses on features with a high risk of error. This approach does not produce a globally representative sample.

### 5.1. Criteria for Functional Comparability

Assessing comparability with OSM requires common acceptance criteria. For each category, an assessment would need to measure feature and attribute completeness against independent field data, positional accuracy, currency, and the share of areas without reliable data. For roads, network continuity and topology also need to be checked. The sample should account for continent, population density, and source availability. Results should show how regions differ.

The analysis did not carry out such a test or set acceptance thresholds. The comparison covers costs and scope of work at the assumed levels of quality. It did not confirm that the database would support a range of uses comparable to OSM in any scenario.

**Expanding the report in 2027 - testing data quality**

Local OSM communities and data users can help set acceptance criteria and identify areas to compare. Selected examples can show whether data completeness, accuracy, and currency are sufficient for specific uses, such as accessible routing.

## 6. Purchasing Satellite Imagery

In all scenarios, the model includes buying imagery for **148.94 million km²** of land. Any marine areas that might require mapping were not costed separately. The estimate assumes that urban areas account for 1% of the land area, suburban and rural areas for 24%, and sparsely populated areas for 75%. These shares are based on expert judgment. [CIA World Factbook, land area](https://www.cia.gov/the-world-factbook/about/archives/2024/static/6c4d9b9a41b27707b6720720df7161d6/Physical_World.pdf).

| Area type | Area [million km²] | Pixel size for storage estimate [m] | Archive imagery [EUR/km²] | Cost [million EUR] |
|---|---:|---:|---:|---:|
| Urban | 1.49 | 0.49 | 12.43 | 18.51 |
| Suburban and rural | 35.75 | 0.75 | 5.74 | 205.08 |
| Sparsely populated | 111.70 | 3.00 | 1.84 | 205.08 |


The initial imagery purchase costs **EUR 428.66 million** in each scenario. For each terrain class, an unweighted arithmetic mean was calculated using one public offer per selected supplier. Archive imagery and standard new tasking were priced separately. Average new tasking rates are EUR 20.66/km² for urban areas, EUR 9.18/km² for suburban and rural areas, and EUR 2.75/km² for sparsely populated areas. [Ten offers and currency conversions](data/imagery_quotes.csv).

SkyWatch and XRTech were included in all three terrain classes. Geopera KOMPSAT-3A was added for urban areas, Planet SkySat and Satellogic for suburban and rural areas, and LAND INFO SPOT 6 for sparsely populated areas. [SkyWatch](https://skywatch.com/data-pricing/), [XRTech](https://xrtechgroup.com/satellite-imagery-pricing-archive-new-tasking-costs/), [Geopera KOMPSAT-3A](https://geopera.com/pricing), [Planet SkySat](https://www.planet.com/pricing/satellite-tasking/), [Satellogic](https://satellogic.com/products/multispectral-imagery/), [LAND INFO SPOT 6](https://landinfo.com/wp-content/uploads/Imagery_LandInfo_202601-1.pdf).

Geopera's price list gives approximate EUR prices based on AUD rates. These were converted to USD at the rate in Section 4 to calculate the averages in a single currency. Average prices per km² were rounded to the nearest US cent before calculating the total cost for each class. Rates and costs are shown in EUR.

The products differ in resolution, purchase terms, and licensing rights. The native resolution of Satellogic imagery is 70 or 99 cm. Its 50 cm product may be produced using super-resolution processing. The pixel size in the table is an assumption used to estimate storage requirements. The 3 m assumption for sparsely populated areas may understate storage costs if imagery at 1–2 m resolution needs to be retained.

List prices cannot establish the cost of a single purchase of current, cloud-free imagery for the entire world. The posted Planet Select price for SkySat applies to point orders. Planet quotes larger area orders individually. UP42 was excluded because its prices vary. The availability of archive scenes depends on the area, cloud cover, and when the images were taken. [Planet](https://www.planet.com/pricing/satellite-tasking/), [UP42](https://docs.sa.up42.com/getting-started/pricing), [SkyWatch ordering documentation](https://intercom.help/skywatch-ab92e82e1a0a/en/articles/9853374-how-to-place-archive-orders-on-hub).

![Imagery purchases by area type](figures/en/04-satellite-imagery.png)

For updates, the model includes buying new imagery only where changes have been detected or are highly likely. It assumes that free imagery, registers, and third-party services are used to detect changes. Paid change alert subscriptions are excluded. The share of land requiring new imagery was estimated separately for each scenario.

Gaps in archives, cloud cover, minimum order areas, and fees for broader licensing rights may increase the actual purchase cost. It remains unconfirmed whether imagery can be purchased commercially for every area.

**License terms** vary by product and agreement. Imagery analysis, digitization, and open publication of derived vector data may require different permissions. Google Maps Platform terms prohibit digitizing features from the satellite basemap. Google imagery was excluded from the price comparison. Satellogic's standard license permits digitization and feature extraction, with limits on the purposes for which derived data may be used and on their distribution. Model training requires separate permission. Planet Insights Platform terms restrict further distribution of derived products by end users. A separate agreement may grant a different set of rights. [Google Maps Platform](https://cloud.google.com/maps-platform/terms), [Satellogic](https://satellogic.com/license-agreement/), [Planet Insights Platform](https://www.planet.com/terms-of-use/).

List prices are the basis for the calculation. For a project of this scale, price and procurement feasibility depend on a quote specifying coverage, imagery age, resolution, and acceptable cloud cover, as well as terms for digitization and publication of vector data under the target license. The available price lists do not establish the cost of obtaining those rights. [OSM rules for using data sources](https://wiki.openstreetmap.org/wiki/Editing_FAQ).

**Expanding the report in 2027 - imagery prices and licenses**

Comparable quotes would help inform the next edition for areas that differ in cloud cover, imagery age, and the availability of archived scenes. Working with imagery providers and users would help verify costs, the availability of up-to-date imagery, and the terms for openly publishing data derived from it.

## 7. Data Creation and Verification Costs

Remote data collection costs were calculated for six categories. Building rates draw on costs and productivity reported by Humanitarian OpenStreetMap Team pilots. For the other categories, each rate is based on the time needed per unit and a cartographer's wage. Section 7.3 gives the calculations for each category. Field verification and identification were costed separately at **EUR 2.57** per operation.

### 7.1. Field Verification Cost

In the model, verifying or identifying a feature in the field costs **EUR 2.57**. The same rate applies across categories and regions, despite differences in wages, travel, and how features are verified.

The benchmark was a US address verification program carried out in 2019. The average cost was **USD 2.12 per address worked**, including fieldwork, quality control, travel, and training. The published assessment documents the program's scale and unit cost. Applying the rate worldwide and to features other than addresses is a model assumption. [2020 Census In-Field Address Canvassing, Table 17, p. 68](https://www2.census.gov/programs-surveys/decennial/2020/program-management/evaluate-docs/EAE-2020-IFAC-Assessment.pdf).

The US Consumer Price Index for All Urban Consumers (CPI-U) was used to convert this rate into October 2026 prices. [BLS, CPI-U](https://www.bls.gov/news.release/archives/cpi_11102026.htm).

```math
c_{t,2026}=2.12\times\frac{337.511}{255.657}=2.80\ \mathrm{USD}.
```

At the exchange rate in Section 4, the rate is EUR 2.57. The conversion uses the 2019 average CPI-U and the October 2026 reading, the latest available on 30 November 2026. CPI-U measures changes in consumer prices. Changes in the prices of GIS services were not examined separately.

### 7.2. Scope of Fieldwork

The table shows the assumed shares of features to be verified and additional features to be identified in the field in the high scenario.

| Category | Features to verify | Additional features to collect | Rate [EUR/operation] |
|---|---:|---:|---:|
| Buildings | 2.0% | 0.0% | 2.57 |
| Roads | 5.0% | 2.0% | 2.57 |
| POIs | 15.0% | 25.0% | 2.57 |
| Small infrastructure | 25.0% | 50.0% | 2.57 |
| Other lines and areas | 3.0% | 3.0% | 2.57 |
| Other point features | 8.0% | 8.0% | 2.57 |


Fieldwork shares were estimated for each category based on how visible the features are in imagery, how stable their geometry is, and how readily their attributes can be obtained. For buildings, field verification mainly concerns their use. Higher fieldwork shares were assumed for POIs and small infrastructure because they are less visible and change more often. The cited studies describe differences between the categories. The percentages in the table are based on expert judgment. [Herfort et al.](https://doi.org/10.1038/s41467-023-39698-6), [Klinkhardt et al.](https://doi.org/10.1177/03611981231169280), [Ptak-Wojciechowska et al.](https://doi.org/10.3390/su17188251).

Fieldwork shares are lower in the reference scenario than in the high scenario, and are 0% in the low scenario. The number of additional features is calculated from the number identified before fieldwork begins. [Model parameters](data/parameters.json).

![Data creation costs by category](figures/en/06-data-categories.png)

### 7.3. Basis for the Unit Rates

#### Buildings

- **Low scenario - EUR 0.30 per building.** In HOT's Tanzania and Uganda pilot, mappers processed 2,500–3,000 footprints per day where AI suggestions were of good quality. At 2,750 footprints per eight-hour workday, this gives 10.5 seconds per footprint. The estimate adds 20 seconds for checking and corrections. Applying the US median wage for cartographers and photogrammetrists, equivalent to EUR 35.92 per hour, to the total of 30.5 seconds gives the low scenario rate. [HOT pilot in Tanzania and Uganda](https://media.ccc.de/v/sotm2022-18643-satellite-imagery-for-social-good-our-reflections), [BLS wages for cartographers and photogrammetrists](https://www.bls.gov/ooh/architecture-and-engineering/cartographers-and-photogrammetrists.htm).
- **Reference scenario - EUR 1.55 per building.** HOT's pilot in Indonesia mapped 163,912 buildings. The USD 107,000 spent on software was deducted from the USD 294,910 budget, and the remainder was divided by the building count. The resulting average of about USD 1.15 per building was adjusted to October 2026 prices and converted to euros. The pilot also included training, GPS surveys, and field questionnaires. The budget does not itemize the cost of remote work, so the rate is an approximation based on the cost of a broader scope of work. For buildings, the reference model assumes **0.0% field verification** and **0.0% additional field collection**. [HOT report, pilot budget](https://openstreetmap.id/docs/Community_Mapping_for_Exposure_in_Indonesia_EN.pdf#page=29), [workflows in Dompu and Bima](https://openstreetmap.id/docs/Community_Mapping_for_Exposure_in_Indonesia_EN.pdf#page=14), [scenario parameters](data/parameters.json).
- **High scenario - EUR 2.81 per building.** The same project report gives a cost of USD 2.08 per building mapped by the winners of a university competition. Building attributes were collected. This amount was adjusted in the same way as the reference rate. [HOT report, Section 6.1.3](https://openstreetmap.id/docs/Community_Mapping_for_Exposure_in_Indonesia_EN.pdf#page=17).

The rate of work observed in the Tanzania and Uganda pilot applies to processing footprints in areas with good AI suggestions. The additional 20 seconds for checking and corrections is a model assumption. Estimating the full commercial cost of data collection would require measuring productivity and corrections in areas where AI suggestions are weaker or unavailable.

Costs from the Indonesian pilot were multiplied by the October 2026 US CPI-U (337.511) divided by the 2012 average (229.594). The model's rates were rounded to the nearest US cent and converted to euros at the rate in Section 4. After those adjustments, the entire pilot, including software, cost about EUR 2.43 per building. The pilot operated under local conditions, and costs depended on the way the work was organized and the scope of data collection. [BLS historical CPI-U data](https://www.bls.gov/regions/northeast/data/consumerpriceindex_us_table.htm), [October 2026 CPI-U](https://www.bls.gov/news.release/archives/cpi_11102026.htm).

Respondents to a Polish Geoforum survey reported average net pay of **PLN 7,200 per month** in 2025. The Polish figure is a self-reported net average, while the US figure is a gross median from a survey of employers. [Geoforum pay survey](https://geoforum.pl/news/36713/nadal-przewaga-niezadowolonych-place-w-branzy-geodezyjnej-2025).

Google Open Buildings v3 illustrates the scale of automated detection. The dataset contains around **1.8 billion detections** across **58 million km²**. Microsoft reports about **129.6 million footprints** for the US. A footprint describes geometry. Data on building use, address, or number of floors require other sources or verification. Research on buildings added to OSM using AI shows differences in how the method is used and in the characteristics of the resulting data. [Google Open Buildings](https://sites.research.google/gr/open-buildings/), [Microsoft US Building Footprints](https://github.com/microsoft/USBuildingFootprints), [Fila et al. (2025)](https://doi.org/10.1080/17538947.2025.2473637).

#### Roads, POIs, small infrastructure, and other features

The unit cost was calculated by dividing the number of seconds of work by 3,600 and multiplying by the hourly rate. The benchmark was the May 2025 US median wage for cartographers and photogrammetrists, equivalent to **EUR 35.92 per hour**. The rates used in the model were rounded to the nearest US cent and are shown in euros in the table. The estimates cover remote labor. Imagery purchases, software, infrastructure, and fieldwork are separate items in the model. [BLS wages for cartographers and photogrammetrists](https://www.bls.gov/ooh/architecture-and-engineering/cartographers-and-photogrammetrists.htm).

| Category | Time [s/unit], low / reference / high | Low [EUR/unit] | Reference [EUR/unit] | High [EUR/unit] |
|---|---:|---:|---:|---:|
| Roads | 30 / 90 / 180 | 0.30 | 0.90 | 1.80 |
| POIs | 15 / 60 / 120 | 0.15 | 0.60 | 1.19 |
| Small infrastructure | 15 / 73 / 120 | 0.15 | 0.73 | 1.19 |
| Other lines and areas | 30 / 120 / 240 | 0.30 | 1.19 | 2.40 |
| Other point features | 10 / 30 / 60 | 0.10 | 0.30 | 0.60 |


In the low scenario, times reflect the use of ready-made data and automation. The reference scenario allows more time to match geometry, add attributes, and check the data. The high scenario provides more time for manual work and corrections. The reference scenario allows 20 seconds each to match a POI record, add attributes, and check the result. For a road segment, it allows 60 seconds for geometry and classification and 30 seconds to check connections and make corrections. For other lines and areas, it allows two minutes to prepare geometry, add attributes, and check the result. For other points, it allows 30 seconds to locate, tag, and check the feature. These assumptions can be tested in a pilot. [RMSI's description of POI mapping work](https://www.rmsi.com/blog/2023/01/adding-pois-in-openstreetmap-an-experience-of-working-with-points-of-interest-pois-in-india/).

The reference time for small infrastructure was based on a roadside inventory study. Extracting 1,141 features from video took 1,390 minutes, or about 73 seconds per feature on average. This figure applies to roadside features visible in the recordings. A project in Pakistan provides a separate road benchmark. The equivalent cost was EUR 0.50 per kilometer of road added through full mapping and EUR 1.78 through priority mapping, with no inflation adjustment to the historical amounts. Comparing these figures with the OSM road segment rate requires determining the distribution of segment lengths and checking whether the work was comparable. [Roadside inventory study, Table 6-3](https://rosap.ntl.bts.gov/view/dot/26708/dot_26708_DS1.pdf#page=47), [World Bank road mapping project in Pakistan](https://documents1.worldbank.org/curated/en/099237505262242604/pdf/IDU04a6410c00ffff0498b099880c778702292e9.pdf#page=10).

### 7.4. Testing Rates in a Pilot

**Expanding the report in 2027 - piloting data collection costs**

This edition did not include a series of pilots. I invite teams that can run a local pilot or share results from completed projects to contribute to the 2027 edition. The aim is to compare the full cost of collecting data on buildings, roads, POIs, and small infrastructure, as well as attributes gathered in the field, through to acceptance after quality control. A shared worksheet should record working time, travel, corrections, rejected data, gaps in source data, and supervision. Results from regions with different population densities and levels of access to registers and imagery would be particularly valuable.

## 8. Software and Infrastructure

### 8.1. Software

The estimate covers building equivalents of selected OSM tools from scratch to edit, update, publish, and check the data. This part of the estimate draws on code from the **20 repositories** listed below. The cost of server automation and additional moderation tools is based on the estimated effort. The cost of implementing a specific architecture or reusing open-source code would depend on the components selected and the scope of integration.

#### Scope and Code Size

The measurement covered the default branch of each repository as of **1 December 2026**, excluding its history. Code size came from the GitHub API, which reports bytes by language. The estimate uses 1 MB = 1,000,000 bytes. Lines were counted independently with `scc` 4.1.0. Selected source languages were included, along with tests. Exclusions included JSON, XML, YAML, SVG, CSV, documentation, and code identified as generated or minified. The `scons` and `deps` directories were also omitted from Mapnik, and CartoCSS `.mss` style files were counted as CSS. The line count serves as an approximate measure of implementation size. [Measurement records and revision identifiers](results/software_audit_2026-12-01.json), [language list and aggregation rules](scripts/summarize_software_audit.py), [GitHub API](https://docs.github.com/en/rest/repos/repos#list-repository-languages), [`scc` 4.1.0](https://github.com/boyter/scc).

| Repository | Function | Code [MB] | Source lines of code |
|---|---|---:|---:|
| [openstreetmap-website](https://github.com/openstreetmap/openstreetmap-website) | Main website, accounts, and editing API | 3.248 | 69,744 |
| [cgimap](https://github.com/zerebubuth/openstreetmap-cgimap) | More efficient API endpoints under heavy load | 2.656 | 53,327 |
| [osmdbt](https://github.com/openstreetmap/osmdbt) | Streams changes from the central database to services that update their data | 0.903 | 18,642 |
| [Overpass API](https://github.com/drolbr/Overpass-API) | Advanced queries on OSM features | 4.206 | 89,340 |
| [iD](https://github.com/openstreetmap/iD) | Browser-based data editing | 4.435 | 97,019 |
| [JOSM](https://github.com/JOSM/josm) | Advanced desktop editor. The measurement covers the unofficial GitHub mirror | 18.065 | 312,484 |
| [StreetComplete](https://github.com/streetcomplete/StreetComplete) | Task-based collection of missing attributes in the field | 5.782 | 116,480 |
| [Every Door](https://github.com/Zverik/every_door) | Field inventory of shops, services, and other POIs | 3.067 | 56,247 |
| [osm2pgsql](https://github.com/osm2pgsql-dev/osm2pgsql) | Import into PostGIS for the map and derived services | 5.370 | 96,005 |
| [libosmium](https://github.com/osmcode/libosmium) | Processing of OSM files and data structures | 2.969 | 55,076 |
| [Nominatim](https://github.com/osm-search/Nominatim) | Address and place search and reverse geocoding | 2.279 | 61,710 |
| [Mapnik](https://github.com/mapnik/mapnik) | Raster map rendering engine | 5.955 | 127,742 |
| [mod_tile](https://github.com/openstreetmap/mod_tile) | Serves raster tiles and coordinates their rendering | 2.141 | 40,459 |
| [openstreetmap-carto](https://github.com/openstreetmap-carto/openstreetmap-carto) | Raster map style for Mapnik | 0.509 | 11,843 |
| [planetiler](https://github.com/onthegomap/planetiler) | Planet-scale vector tile generation | 3.473 | 76,905 |
| [tilemaker](https://github.com/systemed/tilemaker) | Alternative vector tile generator | 1.692 | 56,484 |
| [OSMCha frontend](https://github.com/OSMCha/osmcha-frontend) | Changeset review interface | 0.334 | 10,613 |
| [OSMCha backend](https://github.com/OSMCha/osmcha-django) | Database and API required by the OSMCha frontend | 0.503 | 11,336 |
| [Osmose backend](https://github.com/osmose-qa/osmose-backend) | Automated detection of data errors | 9.389 | 98,531 |
| [Osmose frontend](https://github.com/osmose-qa/osmose-frontend) | Displays and manages detected issues on the map | 0.425 | 14,006 |
| **Total, from unrounded values** | **20 repositories** | **77.400** | **1,473,993** |

| Functional group | Repository count | Code [MB] | Source lines of code |
|---|---:|---:|---:|
| Platform and API | 4 | 11.012 | 231,053 |
| Editing | 4 | 31.349 | 582,230 |
| Processing | 2 | 8.339 | 151,081 |
| Search | 1 | 2.279 | 61,710 |
| Raster map | 3 | 8.604 | 180,044 |
| Vector tiles | 2 | 5.166 | 133,389 |
| Quality control | 4 | 10.651 | 134,486 |
| **Total** | **20** | **77.400** | **1,473,993** |

The measurement includes Planetiler and tilemaker, although a deployment could use just one of these generators. Vespucci, pyosmium, Tirex, TileServer GL, and Martin are outside the scope. In particular, the estimate does not cost a dedicated vector tile serving service separately or specify how to distribute vector tiles as static files. The Nominatim documentation lists pyosmium as a dependency for continuous updates. The estimate may therefore omit some integration work. The JOSM measurement uses the GitHub mirror. The official source code is available in SVN. [Nominatim documentation](https://github.com/osm-search/Nominatim/blob/master/docs/admin/Installation.md), [JOSM source code](https://josm.openstreetmap.de/wiki/Source%20code).

#### From Code Size to Development Cost

Effort was calculated using `E = 2.4 × KLOC^1.05`, the basic *organic* variant of COCOMO 81. KLOC is thousands of lines of code, and E is effort in person-months. This variant was developed for smaller, less complex projects, so applying it to the full set of tools gives an approximate result. Actual effort would depend on the architecture, division of work, opportunities to reuse code, and scope of the functions, among other factors. [COCOMO 81 coefficients, ICL Technical Journal, Table 2](https://www.ancientgeek.org.uk/ICL/ICL-Technical-Journal-v04i01.pdf).

The estimate uses the May 2025 median US software developer salary of **USD 135,980 a year**. In the reference scenario, total employment cost was calculated by dividing monthly pay by 0.692. That was the wage share of employment costs reported in June 2026 for professional and related occupations in the US private sector. The high scenario uses 2.4 times monthly pay to account for broader organizational costs. [BLS software developer wages](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm), [BLS employment costs, Table 4](https://www.bls.gov/news.release/ecec.t04.htm).

| Scenario | Lines of code used | Basis for monthly cost | Effort [person-months] | Calculated cost [million EUR] | Amount in the model after conversion [million EUR] |
|---|---:|---|---:|---:|---:|
| Low | 1,105,495 (75% of measured lines) | Salary (EUR 10,402) | 3,767 | 39.179 | **39.471** |
| Reference | 1,473,993 | Salary and benefits (EUR 15,031) | 5,095 | 76.583 | **76.189** |
| High | 1,473,993 | Salary × 2.4 (EUR 24,964) | 5,095 | 127.189 | **127.593** |

The low scenario uses 75% of the measured lines of code as a proxy for a narrower software scope. The reference and high scenarios use all lines counted across the 20 repositories. They differ in employment and organizational costs. Effort and cost were calculated from unrounded values. Amounts entered into the model were rounded to whole millions of US dollars at 2026 prices. The table shows their equivalents in euros. Applying COCOMO 81 to the combined line count across multiple projects gives an indicative cost for the software measured.

The Linux Foundation used a similar approach in 2008. It estimated that writing the Linux kernel included in Fedora 9, with about 6.8 million lines, would cost around **USD 1.4 billion**. The estimate used a different code scope and wage assumptions. [Linux Foundation study, 2008](https://www.linuxfoundation.org/press/press-release/linux-foundation-publishes-study-estimating-the-value-of-linux).

#### Server Automation and Moderation Tools

**Server automation.** The benchmark is `openstreetmap/chef`, the OpenStreetMap Foundation's (OSMF) public repository for automating server configuration. The estimate covers scripts and configuration for deployment, monitoring, backups, and disaster recovery, including tests. `osmdbt` already covers the code that generates change files for database replication. Ongoing maintenance of the automation is assigned to the technical operations team in Section 8.2. [OSMF server configuration](https://github.com/openstreetmap/chef), [`osmdbt` replication tools](https://github.com/openstreetmap/osmdbt).

**Data moderation tools.** The estimate covers scripts to revert edits in bulk and redact object versions from public history, and integration into the ticket workflow. The model assumes configuration of an existing ticket system. The `openstreetmap-website` code already covers basic reporting, edit blocks, and functions for redacting versions. OSMCha and Osmose cover data quality checks. [`osm-revert-scripts`](https://github.com/woodpeck/osm-revert-scripts), [Data Working Group responsibilities](https://osmfoundation.org/wiki/Data_Working_Group), [DWG Q4 2025 report](https://osmfoundation.org/wiki/Data_Working_Group/DWG_Activity_Report_Q4_2025#Statistics).

The effort is an expert assumption. The low scenario assumes a simpler configuration and fewer test cases. The high scenario allows for wider disaster recovery testing and more work on handling complex reverts. Person-months were multiplied by the same monthly rates as in the estimate for the 20 measured repositories. The total software cost includes both additions. [Model parameters](data/parameters.json).

| Scenario | Server automation [person-months] | Cost [million EUR] | Moderation tools [person-months] | Cost [million EUR] | All software [million EUR] |
|---|---:|---:|---:|---:|---:|
| Low | 12 | 0.125 | 4 | 0.042 | 39.638 |
| Reference | 24 | 0.361 | 8 | 0.120 | 76.670 |
| High | 48 | 1.198 | 16 | 0.399 | 129.191 |


### 8.2. Technical Infrastructure

Infrastructure costs cover computing, data storage, data transfer, and technical operations. A Hetzner CCX23 instance with 4 dedicated vCPUs was priced at the equivalent of EUR 93.16 per month. The equivalent AWS rates were EUR 0.0211/GB per month for S3 object storage, EUR 0.0734/GB per month for EBS block storage, and EUR 0.0826/GB for transfer. [Model parameters](data/parameters.json), [Hetzner CCX23](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/), [Amazon S3](https://aws.amazon.com/s3/pricing/), [Amazon EBS](https://aws.amazon.com/ebs/pricing/), [AWS transfer](https://aws.amazon.com/vpc/pricing/).

For comparison, CloudFerro lists the following prices excluding VAT for the WAW3-2 region.

- An `eo2a.xlarge` instance with 4 vCores, 16 GB of RAM, and 64 GB of network SSD storage costs EUR 114.14 per month with monthly billing. [Virtual machines](https://www.cloudferro.com/pricing/pricing-tables/waw3-2-cloud/virtual-machines-vm/).
- Monthly object storage rates are EUR 0.020/GB up to 500 TB, EUR 0.019/GB in the 501–1,000 TB tier, and EUR 0.017/GB above 1,000 TB. [Object Storage Standard](https://www.cloudferro.com/pl/cennik/object-storage-w-chmurze-waw3-2-tabele-oplat/).
- Monthly block storage rates are EUR 0.04/GB at 300 IOPS or EUR 0.10/GB at 3,000 IOPS. [Block Storage](https://www.cloudferro.com/pricing/pricing-tables/waw3-2-cloud/storage/).
- Transfer to the internet costs EUR 0.0064/GB. [Data transfer](https://www.cloudferro.com/pricing/pricing-tables/waw3-2-cloud/internet-data-transmission/).

These rates show how the choice of provider can affect infrastructure costs, especially data transfer. Recalculating the model for CloudFerro would require comparing the performance of 4 vCores with Hetzner's 4 dedicated vCPUs and accounting for the SSD storage included in the instance price. [CloudFerro price list](https://www.cloudferro.com/pricing/).

The size of the imagery dataset was estimated from pixel size, four 8-bit channels, and 2:1 compression. The estimate allows for storage capacity equal to 2.5 times the dataset size. vCPU and SSD requirements, data transfer volumes, and the cost of a full-time technical operations role were estimated using expert judgment. Each full-time role was costed at the equivalent of about EUR 184,000 a year. Resource requirements were calculated separately for each scenario. [Infrastructure parameters](data/parameters.json).

The estimate uses rates from several cloud providers. The model does not cost construction of a dedicated data center or capture all charges related to GPUs, managed GIS services, cross-region replication, or traffic delivery through a CDN. Actual deployment costs would depend on the configuration and any discounts for large orders.

**Expanding the report in 2027 - costs of deploying and operating services**

Teams operating OSM-based services can contribute workload measurements and cost estimates for specific deployments. These would help compare architecture costs and assess the work required to deploy and integrate existing open-source software.

## 9. Costs by Stage

### 9.1. Initial Recreation

| Cost component [million EUR] | Low | Reference | High |
|---|---:|---:|---:|
| Remote data collection | 408.19 | 1,765.14 | 3,315.55 |
| Field verification | 0.00 | 14.84 | 168.40 |
| Identification of new features in the field | 0.00 | 14.00 | 133.31 |
| Initial imagery purchase | 428.66 | 428.66 | 428.66 |
| Data refresh during construction | 4.65 | 33.37 | 132.14 |
| Imagery refresh during construction | 15.38 | 37.53 | 77.12 |
| Software development | 39.64 | 76.67 | 129.19 |
| Initial-stage infrastructure | 8.03 | 19.04 | 41.64 |
| **Initial recreation total** | **904.56** | **2,389.25** | **4,426.01** |


Infrastructure costs for the first stage were calculated for 4, 6, and 8 years. Update costs arise while the database is still being built. The model assumes that data are collected at a steady rate, so they are on average 2, 3, or 4 years old, respectively, when construction ends.

### 9.2. Five Years of Maintenance

The maintenance period starts once the database has been built. Each year's cost covers adding new features, updating existing ones, purchasing imagery for selected areas, and operating the infrastructure. Ongoing maintenance of server automation is assigned to technical operations. Maintaining and developing the full set of applications would require a separate cost estimate.

The three scenarios assume annual growth in the number of units of **4%, 6%, and 8%**, respectively. Within each scenario, the same rate applies to every category. Historical growth in the number of OSM elements serves as a reference for these expert assumptions. It does not establish how fast the number of costing units would grow in each category of a commercial database. Growth can result from changes on the ground and from mapping features not previously included.

On 26 November 2021, OSM contained 7,338,510,331 nodes and 818,534,800 ways. Compared with the snapshot from 30 November 2026, the number of these elements grew by around 8.5% a year on average. [OSMF Chairperson's report for 2021](https://osmfoundation.org/wiki/Annual_General_Meetings/2021/Chairperson%E2%80%99s_report).

Annual updates were assumed for 1% of buildings, 3% of roads, 12% of POIs, 6% of small infrastructure, 2% of other lines and areas, and 5% of other point features. These shares reflect how often the features are expected to change. Information about businesses may need updating more often than building geometry. OSM edit counts also include error corrections and the addition of tags, so the shares cannot be inferred directly from them. Depending on the category and scenario, an update costs 20% to 60% of initial data collection. [Update parameters](data/parameters.json).

The number of units grows at rate `g` in year `t`. The number of updates is calculated from the previous year's total.

```math
N_{s,i,t}=N_{s,i,0}(1+g_s)^t,\qquad
N_{\mathrm{update},s,i,t}=N_{s,i,t-1}r_i.
```

| Year | Low [million EUR] | Reference [million EUR] | High [million EUR] |
|---:|---:|---:|---:|
| 1 | 29.03 | 135.74 | 337.11 |
| 2 | 29.79 | 142.84 | 361.88 |
| 3 | 30.57 | 150.36 | 388.63 |
| 4 | 31.39 | 158.34 | 417.52 |
| 5 | 32.24 | 166.79 | 448.73 |


![Maintenance costs by year](figures/en/03-annual-maintenance.png)

![Growth in database size](figures/en/05-database-growth.png)

**Expanding the report in 2027 - frequency and cost of updates**

Data from repeated inventories would help verify maintenance costs. A study could cover one category, such as service locations in a single city, and show how often the information changes and how much it costs to check it again.

### 9.3. Comparing Time Frames

The scenarios have different build times, each followed by five years of maintenance. Both the project timeline and assumed data quality affect the differences in cost. Comparing bids for the same scope would require a common delivery date, the same operating period, and identical acceptance criteria.

## 10. Results by Scenario

| Scenario | Initial recreation [million EUR] | Five-year maintenance [million EUR] | Total [billion EUR] |
|---|---:|---:|---:|
| Low | 904.56 | 153.01 | **1.058** |
| Reference | 2,389.25 | 754.08 | **3.143** |
| High | 4,426.01 | 1,953.87 | **6.380** |


![Total results for the three scenarios](figures/en/01-total-costs.png)

![Initial recreation and maintenance](figures/en/02-project-stages.png)

The table below combines costs from both stages by type of expenditure. Data collection and updates, imagery purchases, software, and infrastructure are shown separately.

| Scenario | Data collection and updates [million EUR] | Imagery [million EUR] | Software [million EUR] | Infrastructure [million EUR] |
|---|---:|---:|---:|---:|
| Low | 513.88 | 482.50 | 39.64 | 21.55 |
| Reference | 2,491.81 | 528.75 | 76.67 | 46.11 |
| High | 5,561.84 | 602.17 | 129.19 | 86.67 |


The table shows how assigning the units from the 3 December snapshot (Section 3.3) to small infrastructure affects the total cost. The comparison uses a calculation that assigns those units to POIs or other point features and keeps the other model assumptions the same.

| Scenario | Change in total cost [million EUR] |
|---|---:|
| Low | 0.06 |
| Reference | 1.28 |
| High | 5.36 |


Each figure reflects the assumptions of its scenario. Section 16 explains how to reproduce the results.

## 11. Sensitivity Analysis

Studies of OSM quality do not establish how many features would need to be verified or identified in the field worldwide. For the high scenario, fieldwork costs were therefore calculated for 25% fewer and 25% more operations than the baseline. Both calculations use the same unit rate of **EUR 2.57**.

| Number of field operations | Fieldwork cost [million EUR] | Change from baseline [million EUR] |
|---|---:|---:|
| 25% fewer | 330.51 | -110.17 |
| Baseline count | 440.68 | 0.00 |
| 25% more | 550.85 | 110.17 |


![Sensitivity of fieldwork costs](figures/en/07-fieldwork-sensitivity.png)

The table and figure show how the number of operations affects fieldwork costs. The combined effect of changes in prices, data completeness, source quality, and the project schedule was not estimated.

### 11.1. Effect of Key Parameters on the Reference Estimate

The calculations show the effects of changing individual assumptions and of changing remote data collection rates and database growth together. Each calculation retains the other assumptions of the reference scenario. No probabilities were assigned to the parameter changes, so the results do not define a statistical confidence interval.

| Changed assumption | Total cost [billion EUR] | Change from the reference scenario [million EUR] |
|---|---:|---:|
| Remote data collection rates +25% | 3.756 | 612.89 |
| Number of building units +25% | 3.521 | 377.31 |
| Number of building units −10% | 2.992 | -150.92 |
| Imagery prices +25% | 3.276 | 132.19 |
| Annual growth 0% instead of 6% | 2.534 | -609.11 |
| Annual growth 12% instead of 6% | 3.906 | 762.83 |
| Double the number of small infrastructure units | 3.163 | 20.12 |
| Remote data collection rates +25% and annual growth 8% instead of 6% | 4.051 | 907.24 |


Reducing the number of building units by 10% shows the effect of changing the assumed workload. This change is illustrative and provides no estimate of the extent of any double counting. The combined calculation pairs a 25% increase in remote data collection rates with annual database growth of 8% instead of 6%. Both the unit cost and the number of units collected during the maintenance years rise in this variant. The size of each parameter's effect depends on the size of the change tested.

## 12. Order-of-Magnitude Comparisons

**Area-based method.** Completing road network data in Pakistan's Khyber Pakhtunkhwa province cost about USD 0.45–0.89/km². Applying those rates to 148.94 million km² of land gives **EUR 61.52–121.68 million**. The result covers roads only and assumes the same rate per unit area regardless of road network density. [World Bank, 2022](https://documents1.worldbank.org/curated/en/099237505262242604/pdf/IDU04a6410c00ffff0498b099880c778702292e9.pdf).

**Comparison with a field project.** Surveying and valuing around 150,000 properties in Freetown cost less than USD 5 per property. Applying a rate of USD 5 to the historical OSM count of 715.44 million buildings gives **EUR 3,283.65 million**. The Freetown project included valuation, and its unit of account was the property. The comparison uses the historical rate without converting it to 2026 prices. [World Bank Land Conference 2024](https://www.worldbank.org/en/news/video/2024/05/15/world-bank-land-conference-2024-revolutionizing-land-administration).

**Assessment of the method.** GAO guidance recommends defining the technical scope, checking for omissions and double counting, analyzing sensitivity and risk, and preparing an independent cost estimate. The examples above provide benchmarks for selected types of work. Independent verification would require a cost estimate with the same scope and quality requirements. In terms of the UK Geospatial Commission's guidance, this report covers the expenditure needed to create and maintain the resource. Assessing the benefits of using the data would require a separate study. [GAO guide](https://www.gao.gov/assets/gao-20-195g.pdf), [Geospatial Commission guidance](https://www.gov.uk/government/publications/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data).

### 12.1. Other Estimates and Approaches

OSMF's 2020 annual report cites an Accenture estimate that valued OSM data at more than **USD 1.67 billion**. The reference scenario in this analysis covers creating the data, developing the software, and five years of maintenance. OSMF's report provides a historical benchmark. A direct comparison would require a common scope and access to Accenture's full valuation methodology. [OSMF annual report for 2020](https://osmfoundation.org/wiki/Annual_General_Meetings/2020/Chairperson%E2%80%99s_report).

OSM recorded its hundred millionth changeset in 2021. Contributors' historical effort could be estimated from editing sessions, as Geiger and Halfaker did for Wikipedia. Estimating the benefits for businesses, public authorities, and users would require an analysis of how the data are used. [OSM announcement of the hundred millionth changeset](https://blog.openstreetmap.org/2021/02/25/100-million-edits-to-openstreetmap/), [Geiger and Halfaker (2013)](https://doi.org/10.1145/2441776.2441873), [Geospatial Commission guidance](https://www.gov.uk/government/publications/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data).

## 13. OSMF and the Economics of Community Contributions

OSMF's budget covers the foundation's legal, organizational, technical, and project work. OpenStreetMap also benefits from work by volunteers and independent organizations and from in-kind support by service providers. The Treasurer's report highlights the importance of this support and of funding earmarked for specific software development work. [OSMF Treasurer's report for 2025, presented in 2026](https://osmfoundation.org/wiki/Annual_General_Meetings/2026/Treasurer%27s_report).

### 13.1. Foundation Finances, 2020–2025

Amounts are given in nominal GBP. Operating costs include cost of sales and administrative expenses. The operating result and result after tax come from the income statement. Cash at bank comes from the balance sheet. The 2021 and 2024 figures come from the comparative figures in the unaudited accounts for 2022 and 2025, respectively. [2020 accounts](https://osmfoundation.org/w/images/d/df/OSMF_directors_report_and_unaudited_financial_statements_year_ended_20201231.PDF), [2022 accounts](https://osmfoundation.org/w/images/9/98/FY2022_Full_accounts.pdf), [2023 accounts](https://osmfoundation.org/w/images/5/5a/FY2023_Full_accounts.pdf), [2025 accounts](https://osmfoundation.org/w/images/c/c6/FY2025_Full_accounts.pdf).

| Year | Revenue | Operating costs | Operating result | Result after tax | Cash at bank at year-end |
|---|---:|---:|---:|---:|---:|
| 2020 | 226,273 | 167,179 | 59,094 | 48,477 | 551,184 |
| 2021 | 354,561 | 192,946 | 161,615 | 159,428 | 637,590 |
| 2022 | 374,424 | 419,043 | −44,619 | −50,758 | 567,272 |
| 2023 | 445,794 | 434,855 | 10,939 | 9,023 | 640,940 |
| 2024 | 470,211 | 558,102 | −87,891 | −91,775 | 574,537 |
| 2025 | 575,045 | 539,067 | 35,978 | 33,349 | 716,712 |

The foundation reported **GBP 539,067** in operating costs in 2025, or about **EUR 643,000** at an illustrative rate of USD 1.30 per pound and the EUR/USD rate in Section 4. The model puts the first year of maintaining the global database at about **EUR 29–337 million**, with about **EUR 136 million** in the reference scenario (Section 9.2). This covers data collection and updates, imagery purchases, and technical operations. The two sets of figures cover different activities.

### 13.2. Corporate Editing

According to Tockner and co-authors, edits attributed to companies accounted for about **10.8%** of all OSM edits in 2019, **15%** in 2020, **13%** in 2021, and **5.2%** in 2023. The findings depend on how the study identified corporate editors. Other data would be needed to estimate how much of the current database companies contributed, how many hours they worked, or what share of recreation costs their work would represent. [Tockner et al., Figure 1(a) and Section 4](https://www.tandfonline.com/doi/pdf/10.1080/10095020.2025.2493076).

**Expanding the report in 2027 - community and corporate contributions and the benefits of OSM**

A broader edition could examine the work contributed by volunteers and companies, as well as the benefits of using OSM data. I invite contributors to propose ways to measure these, share data on the work involved, and describe specific uses in government, business, and community projects.

## 14. Limitations of the Analysis

1. **Category counts.** Some figures were estimated, and the full Planet PBF file was not processed using a common classification rule. The extent of overlap between categories and the number of separate operations corresponding to records of the same feature remain unknown.
2. **Small infrastructure.** The number of units is based on an estimate and counts of tag occurrences. Estimating the number of distinct features would require checking for overlaps between categories and for multiple representations of the same feature. The same unit rates and fieldwork shares apply across the category.
3. **Imagery availability.** List prices and the assumed breakdown by terrain do not establish that current imagery of sufficient resolution is available worldwide. The greatest difficulties arise in areas with frequent cloud cover, limited archives, or restricted access.
4. **Data collection and fieldwork rates.** The reference building collection rate comes from a pilot budget that also covered fieldwork. The budget does not allow the cost of remote collection alone to be isolated. Section 7.3 gives the shares of separately costed field operations for buildings. The fieldwork rate is based on verifying addresses in the US and is applied across categories and regions.
5. **Software and infrastructure.** Lines of code, computing requirements, staffing, and service rates provide the basis for an approximate estimate. Costs would depend on the chosen architecture, including GPU requirements. Server automation and moderation tools were costed from publicly documented functions. A full estimate for this software would also require an inventory of non-public code and configuration.
6. **Prices and discounting.** Amounts are given at constant 2026 prices, without accounting for future inflation or discounting expenditure.
7. **Usability of the database.** Gaps in geographic coverage, the road network, and attributes in lower-cost scenarios may rule out some analyses or other uses.
8. **Local knowledge and history.** OSM's content reflects the needs and interests of local communities. Reproducing all of that knowledge and the edit history is outside the scope of even the high scenario.
9. **Interpreting the figures.** Each figure estimates costs under particular assumptions. Results should be cited along with the scope of the relevant scenario.
10. **Acceptance criteria.** The completeness, accuracy, and currency of data that each scenario would deliver were not measured. Comparability with OSM's uses remains unverified.
11. **Project timescales.** The scenarios differ in both build time and assumed quality. The difference in costs alone cannot show what an improvement in quality would cost.
12. **Rights to source material.** The model assumes that free registers and imagery offered at list prices are available and suitable. The rights to create and publish derived data openly have not been confirmed worldwide.

## 15. Answers to the Research Questions

**RQ0. Cost of building and maintaining the database.** The table covers building a global geospatial database, developing selected software, and providing five years of maintenance after construction is complete. All amounts are in **million EUR** at constant 2026 prices.

| Cost component | Low | Reference | High |
|---|---:|---:|---:|
| **By type of expenditure** | | | |
| Geospatial data collection and updates | 513.88 | 2,491.81 | 5,561.84 |
| Satellite imagery purchases | 482.50 | 528.75 | 602.17 |
| Software | 39.64 | 76.67 | 129.19 |
| Technical infrastructure | 21.55 | 46.11 | 86.67 |
| **By stage** | | | |
| Initial recreation | 904.56 | 2,389.25 | 4,426.01 |
| Five-year maintenance | 153.01 | 754.08 | 1,953.87 |
| **Total** | **1,057.57** | **3,143.33** | **6,379.87** |

The breakdown by type of expenditure covers both stages. Totals were calculated before rounding the individual figures. Determining which OSM uses the database could support in each scenario would require the tests described in Section 5.1.

**RQ1. Data that are hardest and most expensive to recreate, and the effects of gaps.** POIs (such as local services), small infrastructure features, and attributes requiring local verification are the hardest to collect remotely. A building footprint can often be drawn from imagery, but establishing its use or accessibility requires other sources. In the high scenario, small infrastructure and POIs have the highest assumed shares of features to verify and additional features to collect in the field. These shares are model assumptions (Section 7.2).

**Buildings** account for the highest total acquisition cost in all three scenarios. Remote data collection and initial fieldwork together cost about **EUR 216.72 million, 1,109.87 million, and 2,046.37 million** in the low, reference, and high scenarios, respectively. Buildings account for about **62%** of data acquisition costs on this basis in the reference scenario. This is mainly due to the number of buildings included in the model.

Gaps in POI data make it harder to find local services. Missing data on crossings and kerbs make it harder to plan a route for a wheelchair user. Without data on station entrances, elevators, and the levels they serve, it is hard to tell whether an entire transfer can be made without steps. Gaps in defibrillator data may lead an app to overlook a closer device. For these uses, the usefulness of the database depends on the completeness of specific attributes at each location.

**RQ2. Costs, quality, completeness, and uses in each scenario.** Moving from the low to the reference scenario increases the total cost by **EUR 2.09 billion**. Moving from the reference to the high scenario adds another **EUR 3.24 billion**. Data collection and updates account for most of both increases (Section 10).

- **Low (4 years to build).** In areas with good coverage, building footprints and road layouts could support basic mapping and analysis of building distribution. Breaks in the road network, missing road attributes, and incomplete POI data would limit routing and service searches.
- **Reference (6 years to build).** Manual checks of connections in the road network and partially filling gaps in POI data could improve routing and service searches. Accessibility analysis would be possible where the necessary attributes had been collected.
- **High (8 years to build).** More extensive fieldwork would increase the expected completeness of POIs and small infrastructure. In areas covered by the fieldwork, the database could include selected indoor features, such as elevators and station levels needed for step-free routing.

The scenarios differ in scope and build time. Measuring the extent of any improvement in data accuracy, completeness, and currency would require assessing all three scenarios against common acceptance criteria (Section 5.1).

**RQ3. Commercial expenditure, OSMF finances, and community contributions.** OSMF's operating costs in 2025 were equivalent to about **EUR 643,000** using the conversion in Section 13.1. In the model, the first year of maintaining the commercial database costs about **EUR 29 million** in the low scenario, **EUR 136 million** in the reference scenario, and **EUR 337 million** in the high scenario (Section 9.2). These amounts are about **45, 211, and 524 times** the foundation's annual operating costs, respectively.

The multiples show the relationship between estimated annual commercial expenditure and the foundation's reported operating costs. Volunteers, companies, and other organizations also create and update OSM data. The project also receives in-kind support. Estimating the full cost of operating OSM and the value of individual contributions would require separate data on time spent, work completed, and the value of services provided.

## 16. Sources and Reproducibility

The full register gives source dates, how each source was used, and its limitations. [Source register](data/sources.csv).

**Main sources**

- [Taginfo, current global OSM statistics](https://taginfo.openstreetmap.org/sources/db) and [the figures used in the report](data/parameters.json).
- [OSMF report for 2021](https://osmfoundation.org/wiki/Annual_General_Meetings/2021/Chairperson%E2%80%99s_report).
- [Taginfo API documentation](https://taginfo.openstreetmap.org/taginfo/apidoc).
- Imagery price lists from [SkyWatch](https://skywatch.com/data-pricing/), [Planet](https://www.planet.com/pricing/satellite-tasking/), [Satellogic](https://satellogic.com/products/multispectral-imagery/), [Geopera](https://geopera.com/pricing), [XRTech](https://xrtechgroup.com/satellite-imagery-pricing-archive-new-tasking-costs/), and [LAND INFO](https://landinfo.com/wp-content/uploads/Imagery_LandInfo_202601-1.pdf).
- [Satellogic license](https://satellogic.com/license-agreement/), [Planet terms](https://www.planet.com/terms-of-use/), [Google Maps Platform terms](https://cloud.google.com/maps-platform/terms), and [ECB exchange rate](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/11/20261130.pdf).
- [US Census Bureau IFAC assessment, Table 17](https://www2.census.gov/programs-surveys/decennial/2020/program-management/evaluate-docs/EAE-2020-IFAC-Assessment.pdf).
- [BLS CPI-U, October 2026](https://www.bls.gov/news.release/archives/cpi_11102026.htm).
- [World Bank, road mapping costs](https://documents1.worldbank.org/curated/en/099237505262242604/pdf/IDU04a6410c00ffff0498b099880c778702292e9.pdf).
- [OSMF financial report](https://osmfoundation.org/wiki/Annual_General_Meetings/2026/Treasurer%27s_report).
- [Herfort et al. (2023), buildings](https://doi.org/10.1038/s41467-023-39698-6).
- [Klinkhardt et al. (2023), POIs](https://doi.org/10.1177/03611981231169280).
- [Ptak-Wojciechowska et al. (2025), urban benches](https://doi.org/10.3390/su17188251).
- [GAO guidance for preparing and assessing cost estimates](https://www.gao.gov/assets/gao-20-195g.pdf).
- [UK Geospatial Commission guidance on valuing location data](https://www.gov.uk/government/publications/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data/measuring-the-economic-social-and-environmental-value-of-public-sector-location-data).

**Reproducing the calculations**

```bash
python -m pip install -r requirements.txt
python scripts/build.py --lang all
python -m unittest discover -s tests -v
```

The script writes numerical results in USD to `results/results.json`, `results/summary.csv`, `results/maintenance_by_year.csv`, and `results/sensitivity.csv`. The Polish report is generated from `report/raport.template.md`, and its PNG and SVG figures are saved in `figures/pl/`. The English report and figures (`report.md` and `figures/en/`) are generated from the same data. The calculations themselves do not require an internet connection.

The `scripts/audit_planet.py` script counts OSM elements assigned to categories in a downloaded Planet PBF file. Comparing its counts with the model requires accounting for the file date, classification rules, and the difference between an OSM element and a costing unit.

## 17. AI Assistance and Author Responsibility

Włodzimierz Bartczak prepared this report with assistance from **ChatGPT (OpenAI, GPT-6)** and **[GLM-5.3 (Z.ai)](https://www.cloudferro.com/products/managed-genai-services/)**, available through CloudFerro Sherlock.

AI tools helped find and analyze sources, develop the method, analyze data, edit the text, implement the model in Python, and prepare tables and figures. ChatGPT also helped critically review assumptions and the interpretation of results and run additional sensitivity calculations.

The research objectives, method, and main assumptions were established under the author's direction. Estimates developed with AI assistance are described as expert assumptions.

AI-generated responses do not serve as stand-alone sources of data. The author is responsible for verifying sources, interpreting results, and the content of the published report.

The use of AI does not imply that OpenAI, Z.ai, or CloudFerro independently verified, approved, or endorsed the report's findings.

## 18. Glossary and Abbreviations

### 18.1. Terms

| Term | Meaning in this report |
|---|---|
| OSM element | A record in the database represented as a node, way, or relation. A node has coordinates, a way is an ordered list of nodes and can define an area, and a relation groups elements for a specific purpose. Several elements can describe one physical feature. |
| Tag | A key–value pair that describes an OSM element, such as `amenity=bench` for a bench. An element can have many tags. |
| Taginfo | A service that publishes statistics on the use of keys and tags in OSM. A tag occurrence count refers to records in the database. [Taginfo documentation](https://taginfo.openstreetmap.org/about). |
| Planet PBF | A global OSM data dump in `.osm.pbf` format. [PBF format documentation](https://wiki.openstreetmap.org/wiki/PBF_Format). |
| Costing unit | An item to which the model applies a collection or verification rate. The counting rule depends on the data category and may differ from counting physical features. |
| Remote data collection | Creating or improving data using imagery, registers, and other sources available without a field visit. |
| Field verification and discovery of new features | Verification checks an already identified feature. Discovery finds and records a feature that has yet to be captured. The model uses the same rate for both types of operation. |
| Digitization | Recording geometry visible in imagery as vector data, for example by tracing a building footprint. |
| Road network topology | The way road segments connect. It helps determine whether routing software can move from one segment to another. |
| Archive imagery | Images captured previously and available to order from an archive. |
| New imagery acquisition (*tasking*) | Commissioning a provider to capture new satellite imagery of a specified area. |
| Pixel size on the ground | The distance on Earth's surface represented by one image pixel. In the report, it is used to estimate the capacity needed to store imagery. |
| Raster and vector tiles | Pieces of a map prepared for a specified area and zoom level. A raster tile contains a ready-made image, while a vector tile contains geometry and attributes from which an application draws the map. |
| Bottom-up method | Estimating costs by calculating and adding the costs for individual data categories and stages of work. |
| Area-based method (*top-down*) | Applying a cost per unit of area to a larger area. In the report, it serves as an order-of-magnitude cost comparison. |
| Sensitivity analysis | Rerunning the model with selected assumptions changed to measure their effect on the estimate. |
| Constant 2026 prices | Amounts expressed at the 2026 price level. The model omits projected inflation after 2026 and discounting of future expenditure. |
| Person-month | A unit of effort equivalent to one person working full-time for one month. |

### 18.2. Abbreviations

| Abbreviation | Expansion or meaning |
|---|---|
| AED | *Automated external defibrillator*. |
| AI, ML | *Artificial intelligence* and *machine learning*, respectively. |
| API | *Application programming interface*, an interface through which software can use another system's data or functionality. |
| AUD, EUR, GBP, USD | Currency codes for the Australian dollar, euro, pound sterling, and US dollar, respectively. |
| AWS | *Amazon Web Services*, a cloud service provider. |
| BLS | *U.S. Bureau of Labor Statistics*, a US government agency for labor statistics. |
| CDN | *Content delivery network*, a network of servers used to deliver content to users. |
| COCOMO 81 | The 1981 *Constructive Cost Model*, a model for estimating software development effort. |
| CPI-U | *Consumer Price Index for All Urban Consumers*, a US consumer price index for the urban population. |
| CSV, JSON | *Comma-separated values* and *JavaScript Object Notation*, file formats used for inputs and results. |
| DWG | *Data Working Group*, the OSMF team that handles data disputes and serious violations of editing rules, among other matters. |
| ECB (Polish: EBC) | *European Central Bank*, the source of the EUR/USD exchange rate used in the report. |
| EBS, S3 | *Amazon Elastic Block Store* and *Amazon Simple Storage Service*, block and object storage services, respectively. |
| GAO | *U.S. Government Accountability Office*, the US agency that audits public institutions and examines their accountability. |
| GIS | *Geographic information system*. |
| GPS, GPU | *Global Positioning System*, a satellite positioning system, and *graphics processing unit*, a processor for graphics. |
| HOT | *Humanitarian OpenStreetMap Team*, an organization that supports the use of OSM for humanitarian purposes. |
| IFAC | *In-Field Address Canvassing*, the address verification fieldwork conducted as part of a U.S. Census Bureau program. [Program assessment report](https://www2.census.gov/programs-surveys/decennial/2020/program-management/evaluate-docs/EAE-2020-IFAC-Assessment.pdf). |
| IOPS | *Input/output operations per second*. |
| KLOC | Thousands of lines of code. |
| MB, GB, TB | Megabyte, gigabyte, and terabyte, units of data size or storage capacity. |
| OSM, OSMF | *OpenStreetMap*, the project and geographic database, and the *OpenStreetMap Foundation*, which supports the project. |
| RQ0–RQ3 (Polish: PB0–PB3) | Labels for the research questions in Section 2. |
| PBF | *Protocolbuffer Binary Format*, a binary OSM data format based on Protocol Buffers. |
| POI | *Point of interest*, such as a shop, school, or parking facility. OSM can also represent such a feature as an area or relation. |
| RAM, SSD | *Random-access memory* and *solid-state drive*, working memory and a storage device without moving parts, respectively. |
| UTC | *Coordinated Universal Time*, the time standard used for the reported snapshot times. |
| vCPU, vCore | *Virtual central processing unit* and *virtual core*, units of computing capacity offered by infrastructure providers. Performance depends on the configuration. |
