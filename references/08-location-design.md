# Location design: check the ground plan before drawing

A reference should answer a blocking question: **what is on either side of the actor, what connects to what, and where can someone actually stand?** It is not a reference for linework, costume, palette or camera composition. These are retrospective checks of three mapped families, not a claim that all 323 sites were individually researched before they were drawn. For a new site, do the check before choosing its anchors.

## Three reference-to-plan comparisons

### Orchard — water between plantings, not paving under trees

**Source:** US National Park Service, Capitol Reef National Park, [Orchards](https://www.nps.gov/care/learn/historyculture/orchards.htm), especially the [furrow irrigation photograph](https://www.nps.gov/care/learn/historyculture/images/irrigation-2015-AH_1.JPG). In the photograph, long, narrow runs of water lie in the grassy planted plot. They are distinct from the trunks and do not read as a paved avenue.

**Mapped decision:** In the high view of `mapped_orchard_jackfruit_pick`, the repeated brown rectangles looked like paving, with little indication of a working grove. The jackfruit and coconut picking sites now repeat trees along a planted line and put thin wet furrows in earth at the outer edges. The collector's approach from `meeting` to `workside` stays dry. This does not change rows used for racks or queues in other families.

**Limit:** Fruita, Utah, is a reference for the relationship between planting and irrigation, not evidence of Thai jackfruit or coconut cultivation methods, spacing or water requirements. In particular, the [UNESCO description of the Rice Terraces of the Philippine Cordilleras](https://whc.unesco.org/en/list/722/) describes contour-following **pond fields**. That is a different system: do not reuse orchard furrows as evidence for either a mountain terrace or a lowland Thai delta paddy.

### Port — one water surface on the wet side of the berth

**Source:** US National Park Service, [San Francisco Maritime National Historical Park](https://www.nps.gov/safr/index.htm), [photograph of the historic sailing ship moored alongside a pier](https://www.nps.gov/common/uploads/grid_builder/safr/crop16_9/E968CBDB-954B-EB5B-8DCCE9C14B7A6531.jpg). The hull sits in the open harbor water; the hard pier edge is alongside it. The vessel does not have a separate pool on the landward apron.

**Mapped decision:** `mapped_port_marina_supply#high` exposed a sliver of land between the yacht's water patch and the harbor. The yacht anchor is now inside the existing harbor surface. The shoreward approach stops before the water; the supply rack and actor marks stay on land. Check `#reverse` as well: the pier should separate the actor from the hull, not pass beneath the actor as water.

**Limit:** This is a berth relationship, not a plan for a shipyard, a tidal estuary or a launch ramp. The reference vessel is not the mapped yacht. No tide, draft, mooring specification or navigable depth is inferred.

### Rail — reserve a continuous strip for the railway

**Source:** US National Park Service, [Golden Spike National Historical Park](https://www.nps.gov/gosp/index.htm), [two replica locomotives on the original grade](https://www.nps.gov/common/uploads/structured_data/3C7E7FBB-1DD8-B71B-0BA82B3A17812A08.jpg). The locomotives align on a common track with a distinct gravel bed. The useful relationship is the continuity of that strip, not the locomotives' silhouettes.

**Mapped decision:** At `mapped_rail_lost_luggage` the north–south aisle continued across the two rails although the site is a baggage office, not a crossing. The rail family now carries both rails and the repeated sleepers on a continuous ballast strip beyond the circulation spines. A site intended to show an actual level crossing would need a separately authored crossing, not a path overpainted on the tracks.

**Limit:** The Utah historic grade does not establish Thai station geometry, track gauge, passenger-platform height or safe setbacks. Mapped coordinates are for cartoon staging, not engineering.

## Before drawing another site

1. Find an identified site photograph or plan from the operator, a survey or a heritage authority. Record its title, URL, and the specific image or plan sheet. Inspect the image itself. If distance, grade or the far side is not visible, mark it unknown rather than inferring a measurement.
2. Describe the relationship in a sentence without color or style words. Mark the landmark footprint, working side, actor route and any boundary the route must not cross. Borrow that relationship only; do not trace or incorporate the reference image.
3. Project the same anchors into `eye`, `reverse`, `side_track` and `high`. Use `high` to find an isolated water patch or a route through an obstacle, then check the low views with an actor at the angle-qualified spot. The in-memory `stickman.mapped_check` tests clearances and occlusion; it cannot tell a furrow from a sidewalk.
4. Keep stationary vehicles and landmark props at their real footprint, but verify their **projected** envelope against every angle-qualified mark with `& $PY tools\check_staging.py --layout <layout> --mood day,night --angles all`. If a wide prop covers an actor's body/head, move the prop's plan footprint, move the mark, or stage the prop as a checked `thing` — never bake it across the performing lane. A plan-correct object can still be a staging error once projected.

The other families, including `orbit` and `fable`, are not validated by these three photographs. A plausible analogy is a design choice, not documentation of a real place.
