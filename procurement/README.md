# Parts and suppliers

[Project overview](../README.md) · [中文采购索引](README.zh-CN.md) · [Historical bills of materials](history/README.md)

Use the **B13 + M2** lists for the aircraft and **B9** for the controller. Prices below are saved quotes in Chinese yuan per pack. Availability, shipping, taxes, minimum order quantities and current prices have not been rechecked. Blank price fields mean that a quote is missing.

## Wrist controller B9

[Download the Excel workbook](../controller/B9/X80-B9.xlsx) · [Budget preview](采购估算.png) · [Specification preview](规格与验收.png) · [Board BOM](../controller/B9/BOM.csv) · [SMT calculator](../controller/B9/SMT.html)

In the workbook, enter the planned unit count in **C5** on the first sheet. The first sheet calculates whole-pack spending and allocated cost per controller. The second sheet lists dimensions, vendor IDs, SKU choices and checks to make before purchase. The original store names are clickable.

The table lists the linked products. Use the board BOM for the full component list and pad numbers. Some rows overlap, so reconcile them by reference designator before totaling a build. Verify motor lead length, socket orientation, radio castellations and cell polarity before committing to a batch.

| Part | Listing or candidate | Position | Per unit | Pack size | Pack CNY | Store |
|---|---|---|---:|---:|---:|---|
| Thumb stick | PSP1000-style slider | J1 | 1 | 1 | 9.9 | [Taobao](https://item.taobao.com/item.htm?id=915132842579&skuId=5949661127253) |
| Push button | 6 × 6 × 7 mm, two center pins | SW1–SW3 | 3 | 20 | 1.84 | [Taobao](https://item.taobao.com/item.htm?id=556976400900&skuId=4844579209567) |
| Battery | 301520, protected 70 mAh pack with leads | J2 | 1 | 1 | 8.25 | [Taobao](https://item.taobao.com/item.htm?id=1040127483448&skuId=6061327884012) |
| Power switch | SS12D00G3 with 10 cm leads | J6 | 1 | 2 | 5.9 | [Tmall](https://detail.tmall.com/item.htm?id=1049189953363&skuId=6242474686396) |
| USB-C input board | Receptacle, two 5.1 kΩ resistors, no leads | J3 | 1 | 1 | 0.35 | [Taobao](https://item.taobao.com/item.htm?id=974397214645&skuId=5927034996536) |
| Radio module | CC2500-A1, SPI | J4 | 1 | 1 | 8.4 | [Taobao](https://item.taobao.com/item.htm?id=710109299931&skuId=5613731291523) |
| Vibration motor | 0830, wired, listed for 3–5 V | J7 | 1 | 1 | 1.5 | [Taobao](https://item.taobao.com/item.htm?id=633092983782) |
| MOSFET | UMW AO3400A, confirm minimum quantity | Q1, Q2 | 2 | 1 | 0.16 | [Taobao](https://item.taobao.com/item.htm?id=654070491207) |
| Flyback diode | 1N5819HW-7-F | D5 | 1 | 10 | 1.5 | [Taobao](https://item.taobao.com/item.htm?id=927434964895&skuId=5808863825967) |
| Up key cap | White A63 silicone | SW1 | 1 | 20 | 1 | [Taobao](https://item.taobao.com/item.htm?id=615732051273&skuId=5553614685279) |
| Down key cap | Black A63 silicone | SW2 | 1 | 20 | 1 | [Taobao](https://item.taobao.com/item.htm?id=615732051273&skuId=4497293080670) |
| Stop key cap | Red A63 silicone | SW3 | 1 | 20 | 1 | [Taobao](https://item.taobao.com/item.htm?id=615732051273&skuId=4497293080669) |
| Optional thumb cover | M14.5 × 6.2, flat top | J1 | 1 | 20 | 4.6 | [Taobao](https://item.taobao.com/item.htm?id=743543863003&skuId=6286377115102) |
| Optional slider sleeve | M1.8 × 13, translucent | J6 | 1 | 50 | 2.7 | [Taobao](https://item.taobao.com/item.htm?id=743543863003&skuId=6286377115032) |
| 2-pin side-entry socket | BX-SH1.0-2PWT candidate | J2, J3, J6, J7 | 4 | 1 | 0.15 | [Taobao](https://item.taobao.com/item.htm?id=1008281524509&skuId=6003015564583) |
| 4-pin side-entry socket | BX-SH1.0-4PWT candidate | J1 | 1 | 1 | 0.21 | [Taobao](https://item.taobao.com/item.htm?id=1008281524509&skuId=6003015564585) |
| 5-pin side-entry socket | BX-SH1.0-5PWT candidate | J5 | 1 | 1 | 0.24 | [Taobao](https://item.taobao.com/item.htm?id=1008281524509&skuId=6003015564586) |
| 2-pin pigtail | 1.0 mm pitch, 45 mm | J2, J3, J6, J7 | 4 | 1 | 0.2 | [Taobao](https://item.taobao.com/item.htm?id=620127838319&skuId=4378782312574) |
| 4-pin pigtail | 1.0 mm pitch, 45 mm | J1 | 1 | 1 | 0.4 | [Taobao](https://item.taobao.com/item.htm?id=620127838319&skuId=4378782312586) |
| 5-pin debug cable | 1.0 mm pitch, 100 mm | J5 | 1 | 1 | 0.56 | [Taobao](https://item.taobao.com/item.htm?id=620127838319&skuId=4588655226681) |

## Aircraft B13 and M2

[Electronic BOM](../aircraft/B13/B13-BOM.csv) · [Manufacturer and footprint list](../aircraft/B13/B13-料号与封装.csv) · [Harness components](../aircraft/M2/SH-装配增补.csv) · [Assembly guide](../aircraft/README.md)

### Parts outside the PCBA order

| Item | Per aircraft | Selection notes |
|---|---:|---|
| 8520 brushed motors | 4 | [JD option A](https://item.jd.com/10133696003742.html) or [option B](https://item.jd.com/10224756106835.html). Verify 8.5 × 20 mm housing, shaft, rotation, lead length and load current. Start with 40 mm leads for fitting. |
| 55 mm two-blade propellers | 2 CW and 2 CCW | [JD candidate](https://item.jd.com/10133696003746.html). Confirm shaft fit and actual hub height. |
| 1S 450 mAh battery | 1 | [1S450-30W reference](https://www.commonsenserc.com/product_info.php?products_id=5940). The model allows 42 × 20 × 8 mm. Check seams, lead exit, plug and discharge rating. |
| Battery pigtail and external charger | 1 set | J5 already appears in the aircraft BOM. Check the Walkera 2-pin lead polarity and choose a charger matched to the pack. |
| Debug and optical-flow harnesses | 1 each | Count either finished harnesses or their individual parts. The mating adapters still need to be specified. |
| Optical-flow module | 1 | The trial board measures 16 × 16 × 1 mm. Check lens height, supply limits, UART voltage, orientation and protocol. |
| Receiver | 1 | The model reserves 12 × 18 × 4 mm. Radio compatibility, antenna routing and retention require verification. |
| Straps, insulating pads and adhesive | 1 set | Two battery straps, one debug keeper and the pads listed in the [M2 notes](../aircraft/M2/先读我.md). |
| PETG frame | 22 parts | Use the [full plate](../aircraft/M2/A1-M2.3mf) or print one arm and then the other three. |

### Aircraft components with LCSC part numbers

| Designator | Value | Qty | Manufacturer part number | LCSC |
|---|---|---:|---|---|
| U1 | GD32F350K8U6 | 1 | GD32F350K8U6 | [C2688744](https://www.lcsc.com/product-detail/C2688744.html) |
| U2 | LSM6DSV16XTR | 1 | LSM6DSV16XTR | [C5267406](https://www.lcsc.com/product-detail/C5267406.html) |
| U3 | TLV75530PDBVR | 1 | TLV75530PDBVR | [C507268](https://www.lcsc.com/product-detail/C507268.html) |
| Q1,Q2,Q3,Q4,Q5 | AO3400A | 5 | AO3400A | [C20917](https://www.lcsc.com/product-detail/C20917.html) |
| D1,D2,D3,D4 | SS24FL | 4 | SS24FL | [C489144](https://www.lcsc.com/product-detail/C489144.html) |
| R1,R2,R3,R4,R18 | 100Ω | 5 | 0402WGF1000TCE | [C25076](https://www.lcsc.com/product-detail/C25076.html) |
| R5,R6,R7,R8,R11,R12,R14 | 100kΩ | 7 | 0402WGF1003TCE | [C25741](https://www.lcsc.com/product-detail/C25741.html) |
| R9,R10,R13,R17,R19,R20,R21,R22,R23,R24 | 10kΩ | 10 | 0402WGF1002TCE | [C25744](https://www.lcsc.com/product-detail/C25744.html) |
| R15,R16 | 330Ω | 2 | 0603WAF3300T5E | [C23138](https://www.lcsc.com/product-detail/C23138.html) |
| C1 | 22uF | 1 | CL21A226MPQNNNE | [C29277](https://www.lcsc.com/product-detail/C29277.html) |
| C2 | 2.2uF | 1 | CL10A225KP8NNNC | [C1607](https://www.lcsc.com/product-detail/C1607.html) |
| C3,C11 | 4.7uF | 2 | CL10A475KP8NNNC | [C1705](https://www.lcsc.com/product-detail/C1705.html) |
| C4,C7,C8,C9,C12,C13,C14 | 100nF | 7 | CL05B104KO5NNNC | [C1525](https://www.lcsc.com/product-detail/C1525.html) |
| C5,C10 | 10nF | 2 | CL05B103KB5NNNC | [C15195](https://www.lcsc.com/product-detail/C15195.html) |
| C6 | 1uF | 1 | CL05A105KA5NQNC | [C52923](https://www.lcsc.com/product-detail/C52923.html) |
| Q6 | CSD25402Q3A | 1 | CSD25402Q3A | [C111356](https://www.lcsc.com/product-detail/C111356.html) |
| SW1 | MSK12C02-HB | 1 | MSK12C02-HB | [C431541](https://www.lcsc.com/product-detail/C431541.html) |
| U4 | BMP280 | 1 | BMP280 | [C83291](https://www.lcsc.com/product-detail/C83291.html) |
| R25,R26,R27,R28 | 4.7kΩ | 4 | 0402WGF4701TCE | [C25900](https://www.lcsc.com/product-detail/C25900.html) |
| C15,C16,C17,C18 | 100pF | 4 | 0402CG101J500NT | [C1546](https://www.lcsc.com/product-detail/C1546.html) |

D1–D4 retain the original KEXIN SS24FL selection. Earlier substitution suggestions have not been applied. The aircraft and wrist controller use different batteries and different five-pin debug wiring.
