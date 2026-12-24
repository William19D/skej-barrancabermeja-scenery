# Evidence log - Aeropuerto Yariguíes, Barrancabermeja (SKEJ)

One row per photo, video, map or document. A detail without a row here is an assumption, and is listed at the bottom.
Plan axes: +s along the runway towards end 22 (north-east), +t to the right (south-east); the terminal is at negative t. Distances in metres.

| Id | What it shows | URL or file | Date taken | Owner | What it proves |
|----|---------------|-------------|------------|-------|----------------|
| D1 | AIP Colombia, AD 2 SKEJ and its charts | https://atccol.com/aip/SKEJ.pdf | 12 Jun 2025 to 22 Jan 2026 | Aerocivil | runway 04/22, 1,607 m between thresholds, 45 m wide; taxiways A, B, C of 15 m; stands 1 to 6; lights of runway and taxiways; PAPI at 04 only; beacon; wind cone in front of the tower; VOR/DME EJA; elevation 413.68 ft; frequencies |
| S1 | Satellite, 0.15 to 0.3 m per pixel | Google Maps (reference only, not redistributed) | 2024 to 2025 | Google, Airbus, Maxar | all outlines and paint, slabs, roofs, hedges, masts, trees |
| S2 | Map | OpenStreetMap | 2026 | contributors, ODbL | first draft of roads |
| P1 | 360 photo from the apron, eight directions | Google Maps, photo CIHM0ogKEICAgICpzaP_Og | Aug 2023 | xplore3D | tower, white terminal, letters, walkway, fire station, stands 4 and 5, zone markings |
| P2 | Photos of visitors: apron side, hall, arrivals side, water tank, Avianca A320 | Google Maps gallery of the airport | 2019 to 2025 | their authors | facades and colours, hall, INVERSA tractor and dollies, stairs, belt loader |
| P3 | Street View at the entrance | Google Maps, 7.02585, -73.80950 | Jul 2025 | Google | mesh gates, fence with bent posts, billboard, poles, pay booth, water tank |
| P4 | Photos found through image search (terminal, tower, letters, car park) | Google Images | 2017 to 2025 | their authors | solved cameras: heights of every facade, slats, awnings, garden |
| V1 | Apron and hall of the airport | YouTube HCdZFVOBNcM | about 2021 | Torre ElDorado | white fire building, vaulted store, fire trucks, inside of the walkway, hall |
| V2 | Landing on runway 22, taxi, apron | YouTube iAJ6L75HFUw | 11 Sep 2022 | Andres M.T. | runway and taxiway paint, holding points, equipment on the apron |
| V3 | Take-off in an ATR | YouTube UjzV3CQp0EA | 20 Jun 2023 | Oscar Ortiz | apron, fuel plant, strips |
| V4 | Leaving the airport by road | YouTube zjCjEonLrFo | about 2025 | Mucho Zurrón | awning with masts and cables, taxis, arrows, hedges, lamps, palms |
| V5 | Night works on the strips | YouTube yIEFBYjnabM | 6 Aug 2025 | SCINGCON | regraded runway strips |
| V6 | Take-off of an Avianca A319 | YouTube 862mDRqneb8 | about 2019 | its author | older state, used only to cross-check |
| N1 | Apron side: tower, old building, letters, walkway | viajarsimple.com, page of the airport | 2020 or 2021 | its author | windows of the old building, aerials of the tower roof, drum ENTELCOM, slope with plants |
| N2 | An aircraft on the apron with the whole front behind | jetphotos.com | 14 Feb 2025 | its author | the newest photo of the front: silver palm with its skirt of dry leaves, clipped tree in two pieces, hedges, thin canopy with its steel posts, slope with plants |
| N3 | Front with the letters and the garden | vanguardia.com | Jan 2024 | Vanguardia | sunshades of round tubes, open passenger entrance, garden plant by plant, pebble bed, arched canopy |
| N4 | Same front from further away | pulzo.com | before 2023 (older paint) | its author | proportions of letters, roofs and tower |
| N5 | Car park and arrivals side | viajarsimple.com, page of the airport | about 2023 | its author | blue bays with yellow edges, wheel stops, hedge without a gap at the lamp, arms of the lamp, feathery tree, notice |

## Measured
| Element | Value (m) | How | Error |
|---------|-----------|-----|-------|
| Runway | 1,800 x 45 of asphalt, thresholds 1,607 apart, true heading 30.96 | D1 and S1 | 1 |
| Apron | 108 x 240 | S1 | 0.5 |
| Terminal, tower, letters, walkway | see `buildings/` | eleven photos solved together, points seen in two or more of them | 0.1 to 0.3 |
| Floodlight masts | 24.5 high, seven bands of 3.5 | solved photos | 0.4 |
| Car park lamps | 10 high | solved photos and shadows of S1 | 0.4 |
| Taxiway signs | twelve, 0.8 high | V2 (seconds 260 to 283) for text and colours, S1 for the place | 0.5 |
| Slabs of the apron | one straight grid, 5.0 m along the runway by 3.555 m across, joints in line on both sides: 1,488 slabs with their own faint tone (`losas.json`). An earlier build had them staggered like bricks, with black joints 25 cm wide: the test in the simulator showed that this was wrong | S1, `tools/losas.py`; the median tone from photos on the ground (N1, N2, N4) | 0.3 |
| Aerials, lamps and beacon on the tower roof | place and height of each one | N1, N2, N3 and P1 solved together | 0.3 |
| Garden, slope, palms and hedges | plant by plant | N1, N2, N3, N5 | 0.4 |
| Entrance, ring road and both car parks | every kerb, bay, arrow and blue bay traced on the satellite image at zoom 21; edge lines, kerbs, wheel stops (two to a bay) and pavement from the video of the road and photo 15; gates from Street View | S1, V4, P3, P4 | 0.3 |
| Second billboard south of the entrance | 8.6 m long, seen only from above: front left white | S1 | 0.5 |
| Trees | 838 where the satellite shows forest, 80 one by one near the terminal | colour and texture of S1 | position 2 to 3 |

## Which source won
- **Apron paint: the satellite image (S1), not the photos.** P1 (August 2023), N1 and N4 show older paint, some 6 m away in crossing, stop bars and stand lines. The coordinates of the stands in the
  AIP (D1, 2025-2026) fall on the lines of the satellite image, so those are the ones of today.
- **Spots for the pushback:** four yellow discs of 1.5 m on the taxilane, measured on Google Maps at zoom 22 (24 Dec 2026): 1 at the entry of stands 1 to 3, 2 behind stand 4, 3 behind stand 5, 4 behind stand 6. A thin bar crosses each disc and, on the side of the runway, S1 to S4 is painted in yellow on the concrete, 2.2 m high, without a plate: S1 is read in V2 (second 319) and S2 is seen in it (second 299).
  Confirmed on 24 Dec 2026 by the person in charge of this project: the four are yellow and numbered 1 to 4 from left to right (seen from the runway, south to north). The AIP (AD 2.20) says that aircraft on stands 4 and 5 are towed to a point given by the apron inspector before they start.
- **Taxilane of the apron:** there is one yellow line, t -107. V2 (seconds 302 to 320) shows it coming from spot 2 into the exit of stands 1 to 3, and B turning south on the side of the terminal down to spot 1. A second line (t -104) with its branches is the old one, painted over in grey: on the satellite it is the brighter of the two, and an earlier build took it for a line in use. It is now drawn as covered paint. Shape of the curves: the frames projected on the ground with a solved camera (about 1 m) and the faint yellow marks of the satellite.
- **Red border behind stands 4 and 5:** two parallel lines, 2.1 m apart. The reddish fill between them on the image is colour bleeding of its compression.
- **Line of the backtrack at 04:** on the asphalt it is traced on S1: it leaves the centre line at s -727.6, passes between the 0 and the 4 and east of the threshold bars. No paint can be made out on the concrete of the turn pad.
- **Threshold bars and side line:** on S1 the outer bar and the side line look joined at both ends. They are kept apart by decision of the project (24 Dec 2026): the bars are 1.72 m wide and 1 m of asphalt stays free.
- **Airline marks:** red boards of Avianca, one black, and two white ones of Clic over the check-in desks, as in the photos of the hall. The marks come from the official files (Wikimedia Commons for Avianca, the site of the airline for Clic).
- **Garden:** N3 (January 2024) and N2 (February 2025) over P1 and N1.

## Assumed (no photo found)
| Element | Assumption |
|---------|------------|
| Ground of the car park | flat, level with the apron; the photos show it 1 to 2 m higher behind the terminal |
| Water tank | place from roof and shadow on the satellite image (+-0.7 m), shape from the photo of 2025; the room at its foot and the height of the ground cistern beside it are supposed |
| Big trees behind the fire station | tops at 12-13 m from photos N1 and N2 |
| Fuel plant south of the terminal | number, place and size of tanks and roofs from the satellite; pipes, doors and heights supposed |
| Back of the old white building and north side of the fire station | plain walls |
| Parts of the hall | the check-in counters, signs and stairs are from photos; what lies between them is simple |
| VOR | the usual shape of a Doppler station; position from the AIP and the satellite, heights supposed |
| Two wind and weather masts | the AIP says they exist near both thresholds; placed at the two enclosures seen on the satellite image, shape supposed |
| Wind cone | the AIP says one in front of the tower; no picture shows it, so the exact place on the lawn is supposed |
| Letters of spots 3 and 4 | S1 and S2 are seen in V2; at 3 and 4 the satellite shows marks of the same size at the same place, without reading them |
| Taxi lines since September 2022 | which lines are yellow comes from a video of that date; the satellite capture of December 2026 has no date of its own and shows the same lines |
| Text of the taxiway signs | read in V2 for "right B, ahead A" and "B, runway vacated"; the others stand where the satellite shows them and their text follows from the layout |
| Backtrack line on the turn pad of 04 | the arc that brings the aircraft back to the centre line, radius 11.4 m; no picture shows it |
| Gate of the south yard | closed, two leaves like those of the entrance |
| Billboard | frame and place from Street View; the picture is a plain board with the name of the airport |
| Houses, warehouse and water plant around the airport | plan and roof from the satellite, walls and heights supposed |
| Ambulance, fuel truck and pick-up | generic ones of the MisterX library; P1 and V1 show that such vehicles are kept there |
| Fire truck | an Oshkosh Striker, as in the videos; the exact place of the number 124 on its side is supposed |
| Species of the trees | broadleaf trees and palms of the library that look alike |
| Covered gate behind the terminal | one lane under a white roof, seen from above on S1; the three rows of posts beside the lane are supposed |
| Paths to the gatehouse, to the glass door of the stair block and to the fire station | S1 shows light strips there; their exact edges are supposed, the lawn patch between them is on S1 |
| Two traffic signs of the arrival road | N5 shows only their backs, so they are left out |
| Blue notice in the hedge of the car park | its text cannot be read on N5: bars instead of letters |
| Back half of the slope beside the stair block | N1 to N3 show its front and its south wall; the height behind the plants is supposed |
