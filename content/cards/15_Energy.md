# Energy

**So what?** Gas keeps many power plants running, and electricity keeps much of the gas moving. In a hard winter, when one falters the other can follow, and each can drag the other further down.

**Depends on:** Water, Nuclear
**Depended on by:** Water, Nuclear

## Sector framework — Energy Sector Framework (DBA-EN-SF)
A sector framework states what a sector's systems must be built to withstand, from ordinary accidents up to deliberate military action. It covers electric power, natural gas and petroleum. Gas and electricity depend on each other in both directions: gas fuels a large share of power plants, and electricity drives many of the compressors that move gas, so a failure on either side can feed on itself. The framework treats that two-way cascade as an event in its own right, analyzed from both the electric and the gas side, not as a side effect. Where an energy asset is the only supply to a high-consequence facility in another sector, the framework holds that asset to a tighter design basis.
*Source: DBA-EN-SF_Energy_Sector_Framework_v0_25*

## Use case — Gas-Electric Cascade (DBA-EN-UC-1)
A use case runs a postulated scenario forward through the design to see where it holds and where it does not. This is a sector-wide case, written for the whole energy sector rather than one facility class. It traces the cascade between gas and electricity from its start to its end state, against the most severe real case in U.S. history, Winter Storm Uri in February 2021. The case shows that a deliberate version need not cause more physical damage than Uri did to do more lasting harm. It finds that gas and electric operators have not worked out together how they would operate through the cascade, a gap that needs coordination and exercises, not new law. This document is available to defenders and regulators on request.
*Source: DBA-EN-UC-1_Gas_Electric_Cascade_v0_3*

### Subsector — Electric power

## Sector framework — Electricity Sector Design Basis Framework (DBA-ES-Sector_Framework)
A sector framework states what a sector's systems must be built to withstand, from ordinary accidents up to deliberate military action. This one covers electric power. It begins from what the sector is for: generating power and delivering it continuously to every load it serves, keeping a failure from cascading, and keeping its equipment from harming people or starting fires. It groups facilities by where the harm from their failure travels, not by which agency oversees them, so a large hydroelectric dam sits here as well as in the Dams sector. It also holds that a small distribution substation can matter a great deal when it is the only main power feed to a hospital or a military base.
*Source: DBA-ES-Sector_Framework_v0_22*

## Facility class — EHV Substation (DBA-ES-TX-FC2)
A facility class takes the sector framework down to one kind of facility. This one covers the largest transmission substations: the extra-high-voltage stations that ring a major city. Their governing weakness is the large power transformer, which is built to order and slow to replace. The class separates two kinds of damage. Damage confined to a transformer's cooling system, if the transformer is shut down before it overheats, is a repair measured in weeks. Damage that reaches the transformer itself means replacing it, and that longer case sets the design basis. The class also states how the stations must stand up to storms, earthquakes and a severe geomagnetic storm, which reaches every station around the city at once.
*Source: DBA-ES-TX-FC2_EHV_Substation_v0_17*

## Reference event — Attack on the Metcalf Transmission Substation (DBA-ES-RE-1)
**Date:** 16 Apr 2013
**Tier:** Adversarial, not military action
A reference event reads a real event back through the design basis to ask whether the method was sufficient. In April 2013, attackers cut communications cables near the Metcalf substation outside San Jose, California, then fired on seventeen of its transformers, draining their cooling oil. Power was rerouted, there were no outages, and the station was back in service after 27 days. The instrument finds that the attack began with the cut to the area's communications, and that the carriers' outages were never connected to the attack across sectors. Damage to cooling was repaired in weeks, and the attackers left within minutes. Intentionality and precision were present; persistence and denial were not, so this was not military action.
*Source: DBA-ES-RE-1_Attack_on_the_Metcalf_Transmission_Substation_v0_5*

## Use case — Coordinated Multi-Node Attack on an Interconnection (DBA-EN-UC-2)
A use case runs a postulated attack forward through the design to see where it holds and where it does not. Here a capable adversary takes several parts of the grid out of service at once. The grid is planned to survive the loss of any single part; the case asks what happens when chosen losses arrive together. It traces the consequence from a regional outage into the hospitals, water systems and communications that depend on it, for as long as the damaged equipment takes to replace. The case shows that the national planning standard requires study of what the grid must survive in such wide-area events, but not of how a deliberate adversary would bring one about. This document is available to defenders and regulators on request.
*Source: DBA-EN-UC-2_Multi_Node_Attack_v0_5*

### Subsector — Natural gas

## Sector framework — Natural Gas Sector Framework (DBA-GAS-Sector_Framework)
A sector framework states what a sector's systems must be built to withstand, from ordinary accidents up to deliberate military action. This one covers natural gas, from the well to the burner tip. Its safety function is to keep gas contained and its pressure within limits, and pressure can fail in two directions. Too much can rupture a pipeline or cause fires and explosions in homes. Too little can starve power plants, and in a neighborhood system appliances may be left unsafe, so every home must be visited before gas is restored. The framework also holds that work altering what a protective device senses, or cutting power or control to a station that holds pressure, changes the protection itself.
*Source: DBA-GAS-Sector_Framework_v1_20*

## Facility class — Underground Storage (DBA-GAS-FC3)
A facility class takes the sector framework down to one kind of facility. This one is underground gas storage: salt caverns, depleted oil and gas fields and aquifers that store gas when demand is low for use when it is high, with the wells and compressors on the surface that reach them. Storage is the system's buffer. It is what lets a supply built for average days get through the coldest and hottest ones. The rock itself cannot be destroyed directly, but the wells that reach it can fail, and a failed well can take a field out of service for months or years. Even when such a field returns to service, it may come back at reduced capacity.
*Source: DBA-GAS-FC3_Underground_Storage_v0_12*

## Reference event — Aliso Canyon Gas Release (DBA-GAS-RE-1)
**Date:** Oct 2015 – Feb 2016
**Tier:** No adversary established
A reference event reads a real event back through the design basis to ask whether the method was sufficient. In October 2015 a leak was found at a storage well at Aliso Canyon, beside Porter Ranch in Los Angeles. Surface attempts failed; a relief well sealed it after about sixteen weeks. Thousands of households moved out temporarily, and the field's loss raised warnings of summer gas shortages to power plants. The field returned to limited operation about twenty-one months later. The instrument finds the design basis should account for the time to drill a relief well, the people beside the field, and a lasting loss of capacity. Three of the four marks were absent, so this was not military action.
*Source: DBA-GAS-RE-1_Aliso_Canyon_Gas_Release_v0_4*

## Use case — LNG Terminal Attack (DBA-GAS-UC-LNG)
A use case runs a postulated attack forward through the design to see where it holds and where it does not. Here a deliberate, coordinated attack takes a liquefied natural gas export terminal out of service. Fire and explosion at the terminal are part of the consequence, but the larger loss is supply. Since the Nord Stream pipelines were destroyed in 2022, much of Europe's gas arrives by sea as liquefied gas, so a terminal's loss reaches allies as well as the U.S. market. The case shows that each disruption alone can be worked around, but several at once can exceed every path to recovery, and that federal export approval has no emergency arrangement in place for redirecting supply. This document is available to defenders and regulators on request.
*Source: DBA-GAS-UC-LNG_LNG_Terminal_Attack_v1_2*

### Subsector — Petroleum

## Sector framework — Petroleum Sector Framework (DBA-OIL-Sector_Framework)
A sector framework states what a sector's systems must be built to withstand, from ordinary accidents up to deliberate military action. This one covers petroleum: producing crude oil, refining it, and moving and storing fuel until it reaches the people, industries and military forces that depend on it. Its safety function is to keep those hydrocarbons contained so that they neither ignite nor reach the environment. The framework measures the harm of a pipeline loss by how long deliveries stay cut, from the event until full flow returns. It names the military's fuel supply as the sector's most consequential dependency under attack, because the armed forces' aircraft, vehicles and ships run on fuel from domestic refineries.
*Source: DBA-OIL-Sector_Framework_v1_19*

## Facility class — Petroleum Refining (DBA-OIL-FC1)
A facility class takes the sector framework down to one kind of facility. This one covers petroleum refineries, where crude oil becomes gasoline, diesel, jet fuel, heating oil and the feedstocks for plastics, fertilizers and medicines. No other kind of petroleum facility takes longer to recover, and a refinery's loss reaches every sector that runs on its products. Without an attacker, its governing events are a major fire or explosion, a control system failure, and a refinery cluster lost together with the pipeline serving its market. Under military action, its design event is a coordinated attack combining several kinds of attack at once, drawing on strikes on refineries by both sides in the war between Russia and Ukraine.
*Source: DBA-OIL-FC1_Petroleum_Refining_v1_16*

## Reference event — BP Texas City Refinery Explosion (DBA-OIL-RE-1)
**Date:** 23 Mar 2005
**Tier:** No adversary established
A reference event reads a real event back through the design basis to ask whether the method was sufficient. In March 2005, during the startup of a unit at BP's Texas City refinery, operators overfilled a distillation tower for more than three hours while its gauge showed the level falling and a backup alarm stayed silent. The overflow was released to the open air, formed a vapor cloud and ignited, killing fifteen workers in or near trailers sited near the unit and injuring about 180. The instrument finds that the consequence was set by where people were, and that false readings can mislead operators with no adversary present. None of the four marks of military action was present.
*Source: DBA-OIL-RE-1_BP_Texas_City_Refinery_Explosion_v0_2*
