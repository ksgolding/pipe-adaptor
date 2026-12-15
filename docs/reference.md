# Dimension reference

Start with [confirmed fits](../README.md#confirmed-measurements). For other connections, look up the exact [vacuum or hose](#vacuum-and-hose-connections) or [tool and adapter](#tool-connections) below. A published size may describe a hose family, an accessory or an inlet. The Customizer uses the diameter you enter.

**Mating ID** and **Mating OD** describe the existing part. An unknown value means the source did not establish that dimension. Leave it unknown until you can measure it. The adaptor's wall thickness only determines the other diameter of the printed sleeve.

## Fit Gauge starting sizes

For **Inner**, measure the opening the adaptor slides into. For **Outer**, measure across the outside of the port the adaptor surrounds. Use that measurement as **Pipe Diameter**. If you only have a published size, the table shows what the [quick-print sizing gauge](../README.md#quick-print-sizing-gauge) will cover with five rings at 0.25 mm intervals.

| Reference (mm) | Gauge range (mm) | Connections to look up below |
| ---: | ---: | --- |
| 27 | 26.5–27.5 | Festool D27, ETS and TS 55 FEQ-F |
| 31.75 (1¼ in) | 31.25–32.25 | Shop-Vac accessories, Stanley SL18116P, RYOBI PBLCS300, Milwaukee 0880-20, 0960-20, 0970-20 and sander adapters, Kreg KPTEDGE100B and KPTWDV026B |
| 36 | 35.5–36.5 | Festool D36, TS 55 FEQ-F and KAPEX KS 120, Kreg KPTWDV026B |
| 38.1 (1½ in) | 37.6–38.6 | DEWALT standard miter duct |
| 47.625 (1⅞ in) | 47.125–48.125 | Generic hose, RYOBI A32VH05, RY40WD01 and PBLCS300, Stanley SL18191P, RIDGID LA2570, DEWALT DXV09P, Milwaukee 0910-20, 0920-20, 2831-20 and sander adapters |
| 57.75 | 57.25–58.25 | [Bosch RA1181 dust port](../README.md#confirmed-measurements), confirmed Inner fit. The separate [RIDGID LA2520 report](measurements/ridgid-la2520.md) gives the same adaptor OD with fit unconfirmed. |
| 63.5 (2½ in) | 63–64 | Generic hose, DEWALT DWE7491RS, Milwaukee 0930-20 and sander adapters |
| 101.6 (4 in) | 101.1–102.1 | Generic pipe, dust collection hose and RIDGID R4512 chute |
| 102.26 | 101.76–102.76 | 4-inch Schedule 40 PVC, **Inner**. Rounded from the nominal 102.2604 mm ID. |
| 114.3 | 113.8–114.8 | 4-inch Schedule 40 PVC, **Outer**. Use the pipe barrel OD. |

The Milwaukee sander adapters listed here are supplied with the 2648-20 and 2837-20. For stepped adapters, measure the step you intend to use. If every ring is too tight, decrease the centre for **Inner** or increase it for **Outer**. Reverse that adjustment if every ring is loose.

## Vacuum and hose connections

The hose entries refer to hose/accessory families, **not automatically the inlet on the vacuum body**. Catalog dimensions still need a physical fit test. Measure the actual cuff before choosing a diameter.

| Connection | Nominal / reference size | Mating ID | Mating OD | What the source establishes |
| --- | ---: | ---: | ---: | --- |
| 4 in Schedule 40 PVC | 101.6 mm size designation | 102.2604 mm (nominal ID) | 114.3 mm | [Charlotte Pipe BR-PK, p. 28](https://www.charlottepipe.com/uploads/documents/technical/BR-PK.pdf#page=28), pipe barrel: 4.026-inch nominal ID and 4.500-inch OD. Dimensions are catalog values, not a measurement of a particular pipe. |
| Standard 4 in pipe | 101.6 mm | Unknown | Unknown | Generic 4-inch diameter reference. Measure the mating ID/OD before printing. No plumbing pipe standard or schedule is implied. |
| Dust collection hose 4 in | 101.6 mm | Unknown | Unknown | A 4-inch dust-collection connection. This is labelled dust collection rather than a universal shop-vac size; see the [Grizzly G0555LX manual, Dust Collection](https://cdn1.grizzly.com/manuals/g0555lx_m.pdf). |
| Shop-Vac accessories 1-1/4 in | 31.75 mm | Unknown | Unknown | The [Shop-Vac accessory family](https://www.shopvac.com/collections/1-1-4-diameter-accessories/poly?page=1) is described as fitting 1-1/4-inch hoses. |
| Generic hose 1-7/8 in | 47.625 mm | Unknown | Unknown | A size-only shortcut, with no brand fit claim. This nominal size is used by the [RIDGID LA2570](https://www.ridgid.com/us/en/la2570-10-foot-pro-vac-hose). |
| Generic hose 2-1/2 in | 63.5 mm | Unknown | Unknown | Generic nominal size only. |
| Festool D27 | 27 mm | Unknown | Unknown | D27 hose family; measure the actual cuff. See [Festool's hose guide](https://www.festool.com.au/dust-extractors/advice/hose-guide.html). |
| Festool D36 | 36 mm | Unknown | Unknown | D36 hose family; measure the actual cuff. See [Festool's hose guide](https://www.festool.com.au/dust-extractors/advice/hose-guide.html). |
| RYOBI A32VH05 / RY40WD01 | 47.625 mm | Unknown | Unknown | [A32VH05](https://www.ryobitools.com/products/33287213511) is a 1-7/8-inch hose compatible with RY40WD01. |
| Stanley SL18116P | 31.75 mm | Unknown | Unknown | The [Stanley manufacturer catalog, p. 8](https://assets.unilogcorp.com/187/ITEM/DOC/Alton_103144442_Catalog.pdf#page=5) lists a 1-1/4-inch hose, part 13-3300. |
| Stanley SL18191P | 47.625 mm | Unknown | Unknown | The [same catalog, p. 8](https://assets.unilogcorp.com/187/ITEM/DOC/Alton_103144442_Catalog.pdf#page=5) lists a 1-7/8-inch hose, part 19-1100. |
| RIDGID LA2520 printed adaptor | 57.75 mm printed-OD target | Unknown | Unknown | [User dimension report, 2026-12-09](measurements/ridgid-la2520.md). Reported adaptor OD only. Hose dimensions remain unknown. |
| RIDGID LA2570 | 47.625 mm | Unknown | Unknown | [LA2570](https://www.ridgid.com/us/en/la2570-10-foot-pro-vac-hose) is a 1-7/8-inch hose with adapters for 1-7/8- and 2-1/2-inch accessories. Choose the actual cuff you intend to use. |
| DEWALT DXV09P | 47.625 mm | Unknown | Unknown | [DXV09P](https://www.dewalt.com/en-us/product/dxv09p/9-gallon-5-hp-poly-wet-dry-vacuum) includes a 1-7/8-inch hose. |
| Milwaukee 0880-20 M18 2 gal hose | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee 49-90-2014 hose compatibility](https://www.milwaukeetool.com/products/details/1-1-4-x-2-to-6-expandable-hose/49-90-2014). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0960-20 M12 FUEL 1.6 gal hose | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee 49-90-2018 adapter compatibility with 1-1/4-inch hoses](https://www.milwaukeetool.com/products/details/vacuum-power-tool-adapter/49-90-2018). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0970-20 M18 FUEL PACKOUT 2.5 gal hose | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee 49-90-2014 hose compatibility](https://www.milwaukeetool.com/products/details/1-1-4-x-2-to-6-expandable-hose/49-90-2014). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0910-20 M18 FUEL 6 gal hose | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee 54-05-0175 service parts list, original hose and attachment size](https://documents.milwaukeetool.com/54-05-0175.pdf#page=2). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0920-20 M18 FUEL 9 gal hose | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee 54-05-0175 service parts list, original hose and attachment size](https://documents.milwaukeetool.com/54-05-0175.pdf#page=2). Hose/accessory reference only; measure the selected cuff. |
| Milwaukee 0930-20 M18 FUEL 12 gal hose | 63.5 mm (2-1/2 in) | Unknown | Unknown | [Milwaukee 54-05-0175 service parts list, original hose and attachment size](https://documents.milwaukeetool.com/54-05-0175.pdf#page=2). Hose/accessory reference only; measure the selected cuff. |
| Kreg Ionic Drive Wet/Dry Vac KPTWDV026B universal connector | 31.75 mm (1-1/4 in reference) | Unknown | Unknown | [Kreg vacuum specifications](https://www.kregtool.com/shop/power-tools/dust-management/kreg-20v-ionic-drive-wetdry-vac-with-hepa-tool-only/KPTWDV026B.html): compatible tool-port/hose size, not a dimensioned connector drawing. |
| Kreg Ionic Drive Wet/Dry Vac KPTWDV026B universal connector | 36 mm (36 mm reference) | Unknown | Unknown | [Kreg vacuum specifications](https://www.kregtool.com/shop/power-tools/dust-management/kreg-20v-ionic-drive-wetdry-vac-with-hepa-tool-only/KPTWDV026B.html): compatible tool-port/hose size, not a dimensioned connector drawing. |

## Tool connections

When a tool lists several sizes, identify the actual port, supplied adapter or step you will use. A compatibility listing alone cannot tell you whether to choose Inner or Outer.

| Connection | Nominal / reference size | Mating ID | Mating OD | What the source establishes |
| --- | ---: | ---: | ---: | --- |
| Festool ETS | 27 mm | Unknown | Unknown | [ETS supplemental manual](https://www.festoolusa.com/-/media/tts/fcp/festool-usa/downloads/manuals/ets_sanders-supplemental.pdf): ETS 125/3, ETS 150/3 and ETS 150/5 list 27 mm dust extraction ports. Do not generalize to every ETS model. |
| Festool TS 55 FEQ-F D27 | 27 mm | Unknown | Unknown | [TS 55 FEQ-F-Plus](https://www.festoolusa.com/products/saws/track-saws/576708---ts-55-feq-f-plus-us) lists 27/36 mm extraction connections. Measure the selected mating surface. |
| Festool TS 55 FEQ-F D36 | 36 mm | Unknown | Unknown | The other listed connection size on the [same TS 55 model](https://www.festoolusa.com/products/saws/track-saws/576708---ts-55-feq-f-plus-us). |
| Festool KAPEX KS 120 D36 | 36 mm | Unknown | Unknown | [Festool's 2021 catalog](https://www.festool.com/-/media/tts/fcp/festool-com/downloads/catalogues/festool-main-catalog-2021.pdf) lists 27/36 mm for KS 120; this entry selects the 36 mm reference. |
| RYOBI PBLCS300 adapter 1-1/4 in | 31.75 mm | Unknown | Unknown | The [PBLCS300K1 circular saw's supplied vacuum adapter](https://www.ryobitools.com/products/33287200078) accepts 1-1/4- and 1-7/8-inch hoses. This describes the supplied adapter, not the bare saw outlet. |
| RYOBI PBLCS300 adapter 1-7/8 in | 47.625 mm | Unknown | Unknown | The second hose size supported by the [same adapter](https://www.ryobitools.com/products/33287200078). |
| RIDGID R4512 dust chute | 101.6 mm | Unknown | Unknown | The [R4512 operator's manual, Assembly](https://www.manualslib.com/manual/878509/Ridgid-R4512.html?page=19#manual) specifies a four-inch collection system for the chute. Manufacturer manual hosted by ManualsLib; not an exact OD drawing. |
| DEWALT DWE7491RS | 63.5 mm | Unknown | Unknown | The [DEWALT catalog](https://cdn3.evostore.io/documents/fusion_us/fus_us_dewalt_catalog.pdf) lists a 2-1/2-inch dust port. This does not establish the blade-guard connection size. |
| DEWALT standard miter duct | 38.1 mm | Unknown | Unknown | [DEWALT support](https://support.dewalt.com/hc/en-us/articles/360012671538-DEWALT-Miter-Saws-Diameter-of-the-dust-duct) describes a standard duct accepting a 1.5-inch hose over its outside. Confirm your model uses that duct; this is not a universal AirLock dimension. |
| Milwaukee 2831-20 track saw | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee 2831-20](https://www.milwaukeetool.com/2831-20) lists compatible 1-7/8-inch vacuum hoses; this is not an exact port OD. |
| Milwaukee 2648-20 sander supplied adapter | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee sell sheet, p. 2, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/90/90c9919d-982e-43af-a252-447e52b9c685.pdf#page=2): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2648-20 sander supplied adapter | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee sell sheet, p. 2, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/90/90c9919d-982e-43af-a252-447e52b9c685.pdf#page=2): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2648-20 sander supplied adapter | 63.5 mm (2-1/2 in) | Unknown | Unknown | [Milwaukee sell sheet, p. 2, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/90/90c9919d-982e-43af-a252-447e52b9c685.pdf#page=2): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2837-20 sander supplied adapter | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Milwaukee product page, dust-bag / universal-adapter size illustration](https://www.milwaukeetool.com/products/details/m18-fuel-5-random-orbital-sander/2837-20): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2837-20 sander supplied adapter | 47.625 mm (1-7/8 in) | Unknown | Unknown | [Milwaukee product page, dust-bag / universal-adapter size illustration](https://www.milwaukeetool.com/products/details/m18-fuel-5-random-orbital-sander/2837-20): compatible hose size at the supplied adapter, not the bare sander port. |
| Milwaukee 2837-20 sander supplied adapter | 63.5 mm (2-1/2 in) | Unknown | Unknown | [Milwaukee product page, dust-bag / universal-adapter size illustration](https://www.milwaukeetool.com/products/details/m18-fuel-5-random-orbital-sander/2837-20): compatible hose size at the supplied adapter, not the bare sander port. |
| Kreg Edge KPTEDGE100B loose tenon joiner | 31.75 mm (1-1/4 in) | Unknown | Unknown | [Kreg Edge FAQ](https://www.kregtool.com/shop/power-tools/joining-systems/kreg-edge-20v-ionic-drive-loose-tenon-joiner-tool-only/KPTEDGE100B.html): 1-1/4-inch dust port; exact mating ID/OD is not specified. |

Milwaukee entries checked 2026-12-03 against manufacturer product information. These 13 entries cover six vacuum models, the 2831-20 track saw, and three supplied-adapter hose sizes each for the 2648-20 and 2837-20 sanders. All are nominal references; actual mating ID/OD remains unknown. For a direct connection to a bare sander outlet, measure the bare outlet. The vacuum entries describe the original hose family, not the vacuum-body inlet or a replacement hose.

Kreg entries checked 2026-12-03. The Edge joiner has a published 1-1/4-inch dust port; the vacuum universal connector supports 1-1/4-inch and 36 mm connections. These are separate nominal references, not the inner and outer diameters of a single part. No 36 mm Edge port is claimed. Vacuum entries describe the universal connector at the tool end of the hose, not the vacuum-body inlet, and do not reproduce the connector's stepped shape. Select the surface you will actually mate to, measure it, and fit-test.

Sources for the other original brand entries were consulted 2026-11-29. Manufacturer catalogs and manuals hosted on other sites are identified above. Published nominal sizes were converted using exactly 25.4 mm per inch. See [Confirmed measurements](../README.md#confirmed-measurements) for reported fits on specific connections.

Round sleeves cannot reproduce locking tabs, threads or stepped connectors. See the [contribution guide](../CONTRIBUTING.md) to share measurement evidence.
