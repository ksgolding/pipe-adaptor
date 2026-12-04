# Vacuum and tool size presets

The Customizer has two matching sections: **Source** and **Destination**. The source is usually a tool port; the destination is usually the vacuum hose. Each section has one connection model dropdown with the same full catalog. Either end can use any entry.

Both ends default to Custom measurement. Each preset stores a mating **inner diameter (ID)** and **outer diameter (OD)** separately from its nominal hose-size reference. An inside fit selects ID; an over fit selects OD. The adaptor wall thickness is unrelated to the mating part's wall and never supplies a missing measurement.

## How the controls work

1. Select the connection model and inside/over fit independently for each end.
2. For Custom (or Stanley measured), enter `sourceInnerDiameter` / `sourceOuterDiameter` or the corresponding destination fields. Zero means unknown. Enter both if measured, or only the required surface. When both are known, OD must be greater than ID.
3. For a named preset, the custom fields are ignored. The selected ID/OD must be documented in the record. Use preset adjustment for a small correction, or switch to Custom for your own measurements.
4. Positive diametral clearance makes the fit looser; it is applied after the selected mating dimension and adjustment.
5. Print connection test pieces before the full adaptor.

`allowNominalFallback` defaults to true so presets with unknown ID/OD still render using their nominal reference. Disable it to stop the render when the required dimension is unknown. This fallback does not turn the nominal size into a documented ID/OD. Console output shows unknown fields, the selected surface and value, and the evidence note.

The supplied default Custom dimensions are examples, not measurements of a named tool or vacuum. A hose's published size, cuff ID, cuff OD, and vacuum inlet size can all differ. None of the brand hose-size references below establishes both mating dimensions. Unknown cells are deliberately left unknown.

### Selecting a connection in the source file

Use the model IDs listed below with `sourceModel` and `destinationModel`. For example:

```scad
sourceModel = "festool_ets";
destinationModel = "ridgid_la2520";
```

The catalogs below are grouped by connection type for reference only. Every entry is available in both dropdowns. The single `custom` entry uses that end's measured ID/OD pair. The source is not necessarily the smaller end; the model orients the larger end downward for printing.

## Vacuum and hose connections

The hose entries refer to hose/accessory families, **not automatically the inlet on the vacuum body**. Catalog dimensions still need a physical fit test. Unknown ID/OD fields use the nominal reference with the default fallback setting; disable fallback to require known dimensions.

| Connection / model ID | Nominal size | Mating ID | Mating OD | What the source establishes |
| --- | ---: | ---: | ---: | --- |
| Custom (`custom`) | Your measurement | Measured | Measured | Uses that end's measured inner and outer diameters. |
| 4 in Schedule 40 PVC (`pvc_sch40_4`) | 101.6 mm size designation | 102.2604 mm (nominal ID) | 114.3 mm | [Charlotte Pipe BR-PK, p. 28](https://www.charlottepipe.com/uploads/documents/technical/BR-PK.pdf#page=28), pipe barrel: 4.026-inch nominal ID and 4.500-inch OD. Dimensions are catalog values, not a measurement of a particular pipe. |
| Standard 4 in pipe (`pipe_4`) | 101.6 mm | Unknown | Unknown | Generic 4-inch diameter reference, available in both Source and Destination. Measure the mating ID/OD before printing; this is not a specified plumbing pipe standard or schedule. |
| Dust collection hose 4 in (`dust_4`) | 101.6 mm | Unknown | Unknown | A 4-inch dust-collection connection. This is labelled dust collection rather than a universal shop-vac size; see the [Grizzly G0555LX manual, Dust Collection](https://cdn1.grizzly.com/manuals/g0555lx_m.pdf). |
| Shop-Vac accessories 1-1/4 in (`shopvac_125`) | 31.75 mm | Unknown | Unknown | The [Shop-Vac accessory family](https://www.shopvac.com/collections/1-1-4-diameter-accessories/poly?page=1) is described as fitting 1-1/4-inch hoses. |
| Generic hose 1-7/8 in (`generic_1875`) | 47.625 mm | Unknown | Unknown | A size-only shortcut, with no brand fit claim. This nominal size is used by the [RIDGID LA2570](https://www.ridgid.com/us/en/la2570-10-foot-pro-vac-hose). |
| Generic hose 2-1/2 in (`generic_250`) | 63.5 mm | Unknown | Unknown | A size-only shortcut, with no brand fit claim. This nominal size is used by the [RIDGID LA2520](https://www.ridgid.com/us/en/la2520-7-foot-vac-hose). |
| Festool D27 (`festool_d27`) | 27 mm | Unknown | Unknown | D27 hose family; measure the actual cuff. See [Festool's hose guide](https://www.festool.com.au/dust-extractors/advice/hose-guide.html). |
| Festool D36 (`festool_d36`) | 36 mm | Unknown | Unknown | D36 hose family; measure the actual cuff. See [Festool's hose guide](https://www.festool.com.au/dust-extractors/advice/hose-guide.html). |
| RYOBI A32VH05 / RY40WD01 (`ryobi_a32vh05`) | 47.625 mm | Unknown | Unknown | [A32VH05](https://www.ryobitools.com/products/33287213511) is a 1-7/8-inch hose compatible with RY40WD01. |
| Stanley SL18116P (`stanley_sl18116p`) | 31.75 mm | Unknown | Unknown | The [Stanley manufacturer catalog, p. 8](https://assets.unilogcorp.com/187/ITEM/DOC/Alton_103144442_Catalog.pdf#page=5) lists a 1-1/4-inch hose, part 13-3300. |
| Stanley SL18191P (`stanley_sl18191p`) | 47.625 mm | Unknown | Unknown | The [same catalog, p. 8](https://assets.unilogcorp.com/187/ITEM/DOC/Alton_103144442_Catalog.pdf#page=5) lists a 1-7/8-inch hose, part 19-1100. |
| RIDGID LA2520 (`ridgid_la2520`) | 63.5 mm | Unknown | Unknown | [LA2520](https://www.ridgid.com/us/en/la2520-7-foot-vac-hose) is a 2-1/2-inch hose kit with multiple adapters. |
| RIDGID LA2570 (`ridgid_la2570`) | 47.625 mm | Unknown | Unknown | [LA2570](https://www.ridgid.com/us/en/la2570-10-foot-pro-vac-hose) is a 1-7/8-inch hose with adapters for 1-7/8- and 2-1/2-inch accessories. Choose the actual cuff you intend to use. |
| DEWALT DXV09P (`dewalt_dxv09p`) | 47.625 mm | Unknown | Unknown | [DXV09P](https://www.dewalt.com/en-us/product/dxv09p/9-gallon-5-hp-poly-wet-dry-vacuum) includes a 1-7/8-inch hose. |
| Milwaukee 0880-20 M18 2 gal hose (`milwaukee_0880`) | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee 49-90-2014 hose compatibility](https://www.milwaukeetool.com/products/details/1-1-4-x-2-to-6-expandable-hose/49-90-2014). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0960-20 M12 FUEL 1.6 gal hose (`milwaukee_0960`) | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee 49-90-2018 adapter compatibility with 1-1/4-inch hoses](https://www.milwaukeetool.com/products/details/vacuum-power-tool-adapter/49-90-2018). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0970-20 M18 FUEL PACKOUT 2.5 gal hose (`milwaukee_0970`) | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee 49-90-2014 hose compatibility](https://www.milwaukeetool.com/products/details/1-1-4-x-2-to-6-expandable-hose/49-90-2014). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0910-20 M18 FUEL 6 gal hose (`milwaukee_0910`) | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee 54-05-0175 service parts list, original hose and attachment size](https://documents.milwaukeetool.com/54-05-0175.pdf#page=2). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0920-20 M18 FUEL 9 gal hose (`milwaukee_0920`) | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee 54-05-0175 service parts list, original hose and attachment size](https://documents.milwaukeetool.com/54-05-0175.pdf#page=2). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0930-20 M18 FUEL 12 gal hose (`milwaukee_0930`) | 63.5 mm (2-1/2 in) | Unknown | Unknown | [Milwaukee 54-05-0175 service parts list, original hose and attachment size](https://documents.milwaukeetool.com/54-05-0175.pdf#page=2). Hose/accessory reference only; measure the selected cuff. |
| Kreg Ionic Drive Wet/Dry Vac KPTWDV026B universal connector (`kreg_kptwdv026b_125`) | 31.75 mm (1-1/4 in reference) | Unknown | Unknown | [Kreg vacuum specifications](https://www.kregtool.com/shop/power-tools/dust-management/kreg-20v-ionic-drive-wetdry-vac-with-hepa-tool-only/KPTWDV026B.html): compatible tool-port/hose size, not a dimensioned connector drawing. |
| Kreg Ionic Drive Wet/Dry Vac KPTWDV026B universal connector (`kreg_kptwdv026b_36`) | 36 mm (36 mm reference) | Unknown | Unknown | [Kreg vacuum specifications](https://www.kregtool.com/shop/power-tools/dust-management/kreg-20v-ionic-drive-wetdry-vac-with-hepa-tool-only/KPTWDV026B.html): compatible tool-port/hose size, not a dimensioned connector drawing. |

## Tool connections

Published connection sizes may describe compatible hoses rather than a dimensioned port drawing. The alternatives for a tool with two listed sizes are separate starting references, not an assertion that both are outside diameters.

| Connection / model ID | Nominal size | Mating ID | Mating OD | What the source establishes |
| --- | ---: | ---: | ---: | --- |
| Custom (`custom`) | Your measurement | Measured | Measured | Uses that end's measured inner and outer diameters. |
| Festool ETS (`festool_ets`) | 27 mm | Unknown | Unknown | [ETS supplemental manual](https://www.festoolusa.com/-/media/tts/fcp/festool-usa/downloads/manuals/ets_sanders-supplemental.pdf): ETS 125/3, ETS 150/3 and ETS 150/5 list 27 mm dust extraction ports. Do not generalize to every ETS model. |
| Festool TS 55 FEQ-F D27 (`festool_ts55_d27`) | 27 mm | Unknown | Unknown | [TS 55 FEQ-F-Plus](https://www.festoolusa.com/products/saws/track-saws/576708---ts-55-feq-f-plus-us) lists 27/36 mm extraction connections. Measure the selected mating surface. |
| Festool TS 55 FEQ-F D36 (`festool_ts55_d36`) | 36 mm | Unknown | Unknown | The other listed connection size on the [same TS 55 model](https://www.festoolusa.com/products/saws/track-saws/576708---ts-55-feq-f-plus-us). |
| Festool KAPEX KS 120 D36 (`festool_kapex_d36`) | 36 mm | Unknown | Unknown | [Festool's 2021 catalog](https://www.festool.com/-/media/tts/fcp/festool-com/downloads/catalogues/festool-main-catalog-2021.pdf) lists 27/36 mm for KS 120; this entry selects the 36 mm reference. |
| RYOBI PBLCS300 adapter 1-1/4 in (`ryobi_pblcs300_125`) | 31.75 mm | Unknown | Unknown | The [PBLCS300K1 circular saw's supplied vacuum adapter](https://www.ryobitools.com/products/33287200078) accepts 1-1/4- and 1-7/8-inch hoses. This describes the supplied adapter, not the bare saw outlet. |
| RYOBI PBLCS300 adapter 1-7/8 in (`ryobi_pblcs300_1875`) | 47.625 mm | Unknown | Unknown | The second hose size supported by the [same adapter](https://www.ryobitools.com/products/33287200078). |
| RIDGID R4512 dust chute (`ridgid_r4512`) | 101.6 mm | Unknown | Unknown | The [R4512 operator's manual, Assembly](https://www.manualslib.com/manual/878509/Ridgid-R4512.html?page=19#manual) specifies a four-inch collection system for the chute. Manufacturer manual hosted by ManualsLib; not an exact OD drawing. |
| DEWALT DWE7491RS (`dewalt_dwe7491rs`) | 63.5 mm | Unknown | Unknown | The [DEWALT catalog](https://cdn3.evostore.io/documents/fusion_us/fus_us_dewalt_catalog.pdf) lists a 2-1/2-inch dust port. This does not establish the blade-guard connection size. |
| DEWALT standard miter duct (`dewalt_miter_150`) | 38.1 mm | Unknown | Unknown | [DEWALT support](https://support.dewalt.com/hc/en-us/articles/360012671538-DEWALT-Miter-Saws-Diameter-of-the-dust-duct) describes a standard duct accepting a 1.5-inch hose over its outside. Confirm your model uses that duct; this is not a universal AirLock dimension. |
| Stanley tool - measured (`stanley_measured`) | Your measurement | Measured | Measured | No numeric size supplied. Uses that end's measured diameter just like Custom. A reliable mating diameter was not established for a specific Stanley power tool. |
| Milwaukee 2831-20 track saw (`milwaukee_2831_1875`) | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee 2831-20](https://www.milwaukeetool.com/2831-20) lists compatible 1-7/8-inch vacuum hoses; this is not an exact port OD. |
| Milwaukee 2648-20 sander supplied adapter (`milwaukee_2648_125`) | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee sell sheet, p. 2, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/90/90c9919d-982e-43af-a252-447e52b9c685.pdf#page=2): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2648-20 sander supplied adapter (`milwaukee_2648_1875`) | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee sell sheet, p. 2, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/90/90c9919d-982e-43af-a252-447e52b9c685.pdf#page=2): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2648-20 sander supplied adapter (`milwaukee_2648_250`) | 63.5 mm (2-1/2 in) | Unknown | Unknown | [Milwaukee sell sheet, p. 2, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/90/90c9919d-982e-43af-a252-447e52b9c685.pdf#page=2): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2837-20 sander supplied adapter (`milwaukee_2837_125`) | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee product page, dust-bag / universal-adapter size illustration](https://www.milwaukeetool.com/products/details/m18-fuel-5-random-orbital-sander/2837-20): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2837-20 sander supplied adapter (`milwaukee_2837_1875`) | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee product page, dust-bag / universal-adapter size illustration](https://www.milwaukeetool.com/products/details/m18-fuel-5-random-orbital-sander/2837-20): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2837-20 sander supplied adapter (`milwaukee_2837_250`) | 63.5 mm (2-1/2 in) | Unknown | Unknown | [Milwaukee product page, dust-bag / universal-adapter size illustration](https://www.milwaukeetool.com/products/details/m18-fuel-5-random-orbital-sander/2837-20): compatible hose size at the supplied adapter, not the bare sander port. |
| Kreg Edge KPTEDGE100B loose tenon joiner (`kreg_kptedge100b_125`) | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Kreg Edge FAQ](https://www.kregtool.com/shop/power-tools/joining-systems/kreg-edge-20v-ionic-drive-loose-tenon-joiner-tool-only/KPTEDGE100B.html): 1-1/4-inch dust port; exact mating ID/OD is not specified. |

Milwaukee entries checked 2026-12-03 against manufacturer product information. These 13 entries cover six vacuum models, the 2831-20 track saw, and three supplied-adapter hose sizes each for the 2648-20 and 2837-20 sanders. All are nominal references; actual mating ID/OD remains unknown. For a direct connection to a bare sander outlet, choose Custom and measure it. The vacuum entries describe the original hose family, not the vacuum-body inlet or a replacement hose.

Kreg entries checked 2026-12-03. The Edge joiner has a published 1-1/4-inch dust port; the vacuum universal connector supports 1-1/4-inch and 36 mm connections. These are separate nominal references, not the inner and outer diameters of a single part. No 36 mm Edge port is claimed. Vacuum presets describe the universal connector at the tool end of the hose, not the vacuum-body inlet, and do not reproduce the connector's stepped shape. Select the surface you will actually mate to, measure it, and fit-test.

Sources for the other original brand entries were consulted 2026-11-29. Manufacturer catalogs and manuals hosted on other sites are identified above. Published nominal sizes were converted using exactly 25.4 mm per inch. No entry has been physically fit-tested for this project.

## Scope and omissions

The model makes round sleeves. Festool CLEANTEC, DEWALT AirLock, Milwaukee quarter-turn/threaded hose connections, and vacuum locking tabs require additional geometry to reproduce their locking features. A round preset does not provide that mechanism.

The DEWALT DXV12P was deliberately omitted because [its product page](https://www.dewalt.com/en-us/product/dxv12p/55-hp-12-gal-wetdry-vacuum) lists different hose diameters in its Features and Includes sections. A brand-wide preset would conceal this kind of ambiguity. Use Custom for an unlisted model or a different cuff.

No numeric preset has been added for the Milwaukee 2723-20 router or 2736-20 table saw: a reliable connection size was not established in the sources reviewed. Use Custom for these and other unlisted tools. The stepped 49-90-2018 adapter is also not modeled: its published 1.22–1.41-inch OD range does not specify all three individual steps or their engagement lengths.

Preset adjustments change the reference diameter, not the connector shape. Tapers, oval ports, threads, and unusual locking cuffs may still require a different model.

## Recording measured ID/OD pairs

Submit preset changes and supporting evidence together in a pull request; no separate issue is needed. Follow the [contribution guide](../CONTRIBUTING.md), or give your AI tool [AGENTS.md](../AGENTS.md). New or revised evidence notes distinguish **Manufacturer nominal**, **Measured** and **Print-fit tested**, and cite manufacturer documentation, repository evidence or the supporting PR. A measured or tested label applies only to the documented connection and surfaces; unknown dimensions remain unknown.

In `connection_presets()` each record is:

```scad
// [model ID, mating ID, mating OD, nominal size, evidence]
["pvc_sch40_4", 102.2604, 114.3, 101.6,
 "Charlotte Pipe BR-PK p28: nominal ID and specified OD"]
```

Use `undef` for an unknown catalog dimension. For a measured brand connection, replace its unknown ID/OD fields with caliper measurements and update the evidence string with the exact model/cuff, mating end, measurement depth, date, and fit-test status. Record both at the same axial section; a tapered or stepped connector may need distinct connection entries. Do not copy nominal hose size into both fields, and do not infer mating wall thickness from `wallThickness`.

Selecting a named record automatically chooses ID for inside or OD for over. Only the needed field must be known. Preset adjustments cannot make a known ID equal to or greater than the known OD. The 4-inch Schedule 40 PVC data was checked against Charlotte Pipe's manufacturer catalog on 2026-12-01; its listed ID is explicitly nominal, so measure the actual pipe for tight fits.
