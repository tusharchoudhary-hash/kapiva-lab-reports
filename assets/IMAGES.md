# Image manifest

Collected 2026-11-27. Every file was downloaded into a scratch folder first and checked with `file` to confirm it is a real image. Both SVGs were checked for `<script>`, `on*` attributes and external references and had none; the external DTD line was removed from `iso.svg`. Rasters were resized with Pillow, keeping their aspect ratio: products and packs are at most 900 px on the long edge, hero images at most 1200 px, and every file is at most 300 KB. `banner.jpg` and `icon64.png` were not changed.

The product gallery images come from BigCommerce's `cdn11.bigcommerce.com/s-5h8rqg02f8/...`, which is the store behind kapiva.in. "Original" means the `/images/stencil/original/` variant of the URL the page loads, which uses `/650w/`. Banners and badges come from `kapiva-gcp.gumlet.io` and `storage.googleapis.com/kapiva-assets`, which are also loaded by kapiva.in pages.

Product page short names used below:
- **CAP114 PDP:** https://kapiva.in/mens-health/shilajit-gold-capsules-60-caps/
- **SHR20 PDP:** https://kapiva.in/mens-health/kapiva-himalayan-shilajit-resin-20g/ (canonical. `/mens-health/kapiva-himalayan-shilajit-resin/` serves the same page)
- **DFJ PDP:** https://kapiva.in/kapiva-dia-free-juice-1-l/
- **KJJ PDP:** https://kapiva.in/diabetes-care/kapiva-karela-jamun-juice-1-l/
- **DFT PDP:** https://kapiva.in/blood-sugar-chronic-care/dia-free-capsules-helps-manage-sugar-levels/
- **CDN:** `https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/`

## Files

| File | What it shows | Source page | Direct image URL | Size | Kapiva-owned? | Notes |
|---|---|---|---|---|---|---|
| brand/logo.svg | Kapiva boxed wordmark, black fill, 89.3×29.3 viewBox | https://kapiva.in/ (header) | Inline `<svg>` in the header (`<g id="kapiva_logo_header">`), extracted as is. Tailwind classes were removed. | vector, 1 KB | Yes | The exact header logo. It is black, so recolour it with CSS `fill` if needed. |
| brand/logo.png | Kapiva wordmark, PNG on a transparent background | https://kapivalife.com/digital-lab-certificate?product_id=CAP114 | https://storage.googleapis.com/kapiva-assets/doctors-workbench/images/misc/kapiva_logo.png | 392×129, 15 KB | Yes | Raster fallback only |
| brand/favicon.png | Kapiva app icon | https://kapiva.in/ (`<link rel="shortcut icon">` and og:image) | https://kapiva-cdn.gumlet.io/s-5h8rqg02f8/product_images/App-Icon_1.png | 48×48, 4 KB | Yes | Only 48 px is published. `/favicon.ico` is empty. |
| products/CAP114-front.jpg | Shilajit Gold Capsules jar, front, white background | CAP114 PDP | CDN `1190/11171/09SF_1__37764.1794982381.jpg` | 900×900, 70 KB | Yes | This is the product's default image. The product is a **jar**, not a box. |
| products/CAP114-back.jpg | Jar back label: ingredients, address, and a white **BATCH NO. / MFG. DATE / EXP. DATE / MRP** block | CAP114 PDP | CDN `1190/11170/11SF_1__87192.1794982381.jpg` | 900×900, 112 KB | Yes | Best example of where the batch number is printed |
| products/SHR20-front.jpg | Himalayan Shilajit Resin jar in front of its box, light grey background | SHR20 PDP | CDN `467/13713/Hiamalayan_Shilajit467__10853.1778840638__31189.1785213033.jpg` | 900×900, 57 KB | Yes | This is the product's default image. The background is light grey, not pure white. |
| products/SHR20-back.jpg | The four lid/label variants (10/20/30/40 g), each with a **BATCH NO. / MFG. DATE / EXPIRY DATE** box | SHR20 PDP | CDN `467/11112/bop_720__16234.1785213033.jpg` | 720×720, 88 KB | Yes | Flat label art, not a photo of the jar. The source is only 720 px. |
| products/DFJ-front.jpg | Dia Free Juice 1 L bottle and carton, white background | DFJ PDP | CDN `350/14387/1__53888.1794579203.jpg` | 900×900, 84 KB | Yes | This is the product's default image. |
| products/DFJ-back.jpg | The two Dia Free Juice cartons, front and side panels. Each side panel has a BATCH NO./MFG/EXPIRY block. | DFJ PDP | CDN `350/14381/20_copy__62094.1794579203.jpg` | 900×900, 130 KB | Yes | Includes the heading "You May Recieve Either Pack" (typo on the site). It shows the carton, not the bottle's back label. |
| products/KJJ-front.jpg | Karela Jamun Juice 1 L bottle and carton, white background | KJJ PDP | CDN `343/12789/Karela_Jamun_Juice343__83396.1781178554.jpg` | 900×900, 62 KB | Yes | This is the product's default image. |
| products/KJJ-back.jpg | Karela Jamun carton side panel with benefits, how to use and **ingredients** | KJJ PDP | CDN `343/6404/Karela-Jamun_monocarton-SOP1__95043.1781178554.jpg` | 900×900, 72 KB | Yes | **No batch, Mfg or Exp area visible.** It is the only back or side shot published. |
| products/DFT-front.jpg | Dia Free 2X Tablets bottle, front, white background | DFT PDP | CDN `1294/13513/FOP__54061.1779347868.jpg` | 900×900, 50 KB | Yes | This is the product's default image. kapiva.in now sells this as **"Dia Free 2X"**. |
| products/DFT-back.jpg | Tablet bottle back label with ingredients and a **BATCH NO. / MFG. DATE / EXP. DATE** block | DFT PDP | CDN `1294/13517/BOP__25191.1779347868.jpg` | 900×900, 86 KB | Yes | |
| packs/bottle.jpg | Bottle back label with the batch block | DFT PDP | Same as DFT-back | 900×900, 86 KB | Yes | **Copy of DFT-back.jpg.** This is the tablet bottle. No juice bottle back label is published (see below). |
| packs/jar.jpg | Jar back label with the batch block | CAP114 PDP | Same as CAP114-back | 900×900, 112 KB | Yes | **Copy of CAP114-back.jpg.** This is the capsule jar. For a resin-specific image, use SHR20-back.jpg, which is labels only. |
| packs/box.jpg | Dia Free Juice carton, front and side panel, with the BATCH NO./MFG/EXPIRY block at the bottom of the side panel | DFJ PDP | Same as DFJ-back, cropped to the left carton (660×870 region of the 1500 px original) | 660×870, 131 KB | Yes | **Crop of DFJ-back.jpg.** Note that the cartons belong to the juices, while the capsules and tablets come in jars and bottles. |
| hero/hero-herbs-portrait.jpg | Herb roots and a stone mortar on a stone plinth, warm neutral tones, portrait | https://kapiva.in/about-us/ | https://kapiva-gcp.gumlet.io/about-us/images/closing-mobile.jpg | 805×1200, 96 KB | Yes | No text or people. The desktop version (`closing-desktop.jpg`, 1584×672) is a landscape crop. |
| hero/hero-lab-bench.jpg | Lab bench with glassware, roots and herbal extract | https://kapiva.in/about-us/ | https://kapiva-gcp.gumlet.io/about-us/images/stage-04.jpg | 700×390, 20 KB | Yes | The source is only 700 px wide, so it suits a card or inset image, not a full-bleed hero. |
| hero/hero-lab-microscope.jpg | Gloved hand at a microscope with sample racks | https://kapiva.in/about-us/ | https://kapiva-gcp.gumlet.io/about-us/images/stage-05.jpg | 700×390, 21 KB | Yes | Same size limit as above. Another option is `stage-03.jpg`, a scientist pipetting. |
| certs/most-trusted-brand.png | "Most Trusted Brand 2026", BARC Asia medallion | DFT PDP (certifications strip, "Most Trusted Brand") | https://storage.googleapis.com/kapiva-assets/normal-pdp-certifications/images/1794467738799-1791791109698-BARC%20LOGO%201-180kb.jpeg | 600×600, 47 KB | Yes (Kapiva's own badge asset) | Cropped to the medallion and given a circular transparent mask. The source also has the caption "PROCESS EVALUATOR & RESEARCH / BARC ASIA". The badge is dated **2026**, so check it is still current. |
| certs/nabl.png | NABL circular emblem only, transparent | https://nabl-india.org/ | https://nabl-india.org/wp-content/uploads/2026/09/NABL_logo_new_image.png | 473×658, 92 KB | No, official body | Cropped from the full lockup. **Usage rights needed.** NABL restricts use of its symbol to accredited labs. A brand would normally say "tested at NABL-accredited labs" without the mark. Confirm with QA/legal. |
| certs/nabl-full.png | NABL emblem with Hindi and English name, transparent | https://nabl-india.org/ | Same as above | 900×331, 177 KB | No, official body | Extra file: the uncropped lockup |
| certs/fssai.png | FSSAI colour logo with tagline, transparent | https://www.fssai.gov.in/ | https://www.fssai.gov.in/images/fssai-logo-color.png | 234×80, 19 KB | No, official body | **Low resolution**: the site publishes only 234 px. Use is governed by FSSAI. Most brands show the licence number, not the logo. |
| certs/ayush.png | Ministry of Ayush lockup (State Emblem with Hindi and English name), transparent | https://commons.wikimedia.org/wiki/File:Logo_Ministry_of_AYUSH.png (taken from ayush.gov.in) | https://upload.wikimedia.org/wikipedia/commons/5/5d/Logo_Ministry_of_AYUSH.png | 900×147, 106 KB | No, government | Commons lists it as public domain, but it contains the **State Emblem of India**, which private companies may not use (State Emblem of India (Prohibition of Improper Use) Act, 2005). It is shown here as a reference only. Use a text badge such as "AYUSH-licensed manufacturing" instead. |
| certs/iso.svg | ISO logo, red | https://commons.wikimedia.org/wiki/File:ISO_logo_red.svg | https://upload.wikimedia.org/wikipedia/commons/b/b9/ISO_logo_red.svg | vector (830×880), 4 KB | No, official body | Commons lists it as public domain, but **ISO does not allow its logo to be used to show certification**. Use text such as "ISO 9001:2015 certified facility" or the certification body's mark. |

## Slots not filled, or only partly filled

- **certs/gmp.\***: not filled. GMP has no single official logo. The "GMP" seals online are made by third parties, and Commons only has unrelated "GMP" logos (the GNU MP library, Gerkan Marg und Partner, Global Marshall Plan). kapiva.in shows no GMP badge. Use a text or neutral seal, or a WHO-GMP or state-licence mark supplied by the manufacturer.
- **kapiva.in does not show NABL, GMP, FSSAI, AYUSH or ISO badges anywhere.** The home page, About Us and the five product pages were checked. The product pages' "certifications" strips show only Eurofins, Pure Veg, Heavy Metal Tested, Pesticides and Aflatoxin, Standardised bioactive, USDA, Most Trusted Brand (BARC), "India's #1 Shilajit brand", "Trusted by 50L+" and "Clinically tested" icons. That is why the NABL, FSSAI, AYUSH and ISO files come from the official bodies or Commons.
- **Juice bottle back label (DFJ and KJJ)**: not published on kapiva.in. The DFJ cartons show the batch block. The KJJ carton side shows ingredients but no batch area. Amazon and Flipkart were **not** used; the Kapiva brand-store listings are the next place to look if a juice bottle back shot is required.
- **Resin jar photo with the batch area**: only flat label art (SHR20-back.jpg) is published. The SHR gallery's box-lid shots (SOP/SOP2/SOP3) show a QR code, how-to-use text and ingredients, but no batch block.
- **Favicon**: only 48×48 exists on the site.
- **Hero images**: no high-resolution lab image exists. The about-us "stage" images are 700×390. Only the herbs portrait is large.
- **Celebrity images were avoided on purpose.** Several gallery images for CAP114 and SHR show a celebrity endorser (for example the "5 Herbs for Gym Performance" and "All Day Energy" tiles). Those need separate talent rights, so none were used.

## Other findings

- The SKU codes in `src/data.js` (CAP114, SHR20, DFJ, KJJ, DFT) are not the kapiva.in SKUs. kapiva.in uses CAP081D (Shilajit Gold 60 caps), KAP388 (Himalayan Shilajit Resin), KAPIVA0133 (Dia Free Juice), B01MRFPAMD (Karela Jamun Juice) and CAP111 (Dia Free Tablets). The CAP114 product_id works on kapivalife.com.
- The "Dia Free Tablets" page is now titled **"Kapiva Dia Free 2X Tablets"**.
- The header has no Men's Health item. Shilajit appears only by URL path (`/mens-health/...`).

## kapiva.in URLs

**Header categories**
- Sugar: https://kapiva.in/solution/sugar-management/
- Gym: https://kapiva.in/solution/gym-fitness/
- For Her: https://kapiva.in/solution/womens-health/
- Energy: https://kapiva.in/solution/energy/
- Heart: https://kapiva.in/solution/heart-health/
- Herbs: https://kapiva.in/solution/daily-ayurveda-grocery/

**Products** (price and rating as shown on 2026-11-27)

| ID | URL | Sale / MRP | Rating (reviews) |
|---|---|---|---|
| CAP114 | https://kapiva.in/mens-health/shilajit-gold-capsules-60-caps/ | ₹999 / ₹1,499 | 4.0 (23,063) |
| SHR20 | https://kapiva.in/mens-health/kapiva-himalayan-shilajit-resin-20g/ | ₹999 / ₹1,199 | 4.3 (20,300) |
| DFJ | https://kapiva.in/kapiva-dia-free-juice-1-l/ | ₹1,098 / ₹1,198 | 4.3 (16,310) |
| KJJ | https://kapiva.in/diabetes-care/kapiva-karela-jamun-juice-1-l/ | ₹310 / ₹374 | 4.3 (20,954) |
| DFT | https://kapiva.in/blood-sugar-chronic-care/dia-free-capsules-helps-manage-sugar-levels/ | ₹1,030 / ₹1,198 | 4.2 (1,436) |

The review counts for CAP114 and SHR20 come from each page's data (`pdpData.product.reviews`). The others come from the Sugar category listing. Prices are for the default variant and change often.

**Footer**
- Shop All: https://kapiva.in/shop-all/
- My Account: https://kapiva.in/account.php?action=account_details
- About Us: https://kapiva.in/about-us/
- Blog: https://kapiva.in/blog/ (the site links it as the relative `/blog/`)
- Contact Us: https://kapiva.in/contact-us/
- Privacy Policy: https://kapiva.in/privacy-policy/
- T&C: https://kapiva.in/terms-and-condition/
- Shipping Policy: https://kapiva.in/shipping-policy/
- Cancellation Policy: https://kapiva.in/cancellation-returns-refunds-policy/
- FAQ: https://kapiva.in/faq/


## Product pack shots added 2026-12-14

Each image is the `og:image` of the product's kapiva.in page, found through `kapiva.in/xmlsitemap.php?type=products`. Products were matched to UC codes by name and every image was checked by eye against the product. Files were verified with Pillow and resized to at most 600 px.

Close variants reuse an existing image of the same product: CAP117 (Shilajit Gold 30N) uses CAP114-front.jpg, MIS041 (Himalayan Shilajit 40 g) uses SHR20-front.jpg, and the 2-pack combos COMBO_R_047 and COMBO_R_046 use JUI144.jpg and JUI149.jpg. CAP133 (Shilajit Tablets) and CAP113 (Ashwagandha Tablets) have no kapiva.in page, so they have no image.

| File | What it shows | Source page | Direct image URL | Size | Kapiva-owned? | Notes |
|---|---|---|---|---|---|---|
| products/CAP093.jpg | CAP093 pack shot | https://kapiva.in/solution/daily-wellness/ashwagandha-gold-capsules-60-caps/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/722/12781/Ashwagandha_Gold722__45190.1760703582.jpg | 600×600, 23 KB | Yes | og:image of the product page, resized to 600 px |
| products/CAP098.jpg | CAP098 pack shot | https://kapiva.in/mens-health/shilajit-energy-capsules/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1182/12794/Shilajit_Energy_Capsules1182__82580.1785214680.jpg | 600×600, 23 KB | Yes | og:image of the product page, resized to 600 px |
| products/CAP110.jpg | CAP110 pack shot | https://kapiva.in/bp-care-cholesterol/cholest-fit-capsules-maintains-healthy-cholesterol/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1283/12406/8__14930.1793344277.jpg | 600×600, 23 KB | Yes | og:image of the product page, resized to 600 px |
| products/CAP112.jpg | CAP112 pack shot | https://kapiva.in/daily-wellness/ksm-66-ashwagandha-capsules/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1300/13315/KSM_With_Shadows__19110.1784715949.jpg | 600×600, 30 KB | Yes | og:image of the product page, resized to 600 px |
| products/CAP122.jpg | CAP122 pack shot | https://kapiva.in/recovery/ashwagandha-sleep-energize-capsules/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1342/13502/FOP__34806.1784715983.jpg | 600×600, 31 KB | Yes | og:image of the product page, resized to 600 px |
| products/GHE005.jpg | GHE005 pack shot | https://kapiva.in/daily-diet/kapiva-a2-desi-cow-ghee-500gms/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/462/11309/A2_milk_desi_Ghee_D2C_FOP__58850.1753158206.jpg | 600×600, 23 KB | Yes | og:image of the product page, resized to 600 px |
| products/GHE009.jpg | GHE009 pack shot | https://kapiva.in/artho-care/kapiva-organic-cow-ghee-500-ml/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/429/11310/Copy_of_FOP___12711.1777032068.jpg | 600×600, 26 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI024.jpg | JUI024 pack shot | https://kapiva.in/immunity/kapiva-tulsi-giloy-juice-1-l/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/435/10515/FOP__07221.1734694839.png | 600×600, 39 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI041.jpg | JUI041 pack shot | https://kapiva.in/skin-hair/kapiva-aloe-vera-juice-1-l/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/344/12801/Thar_Aloe_Vera_Juice344__71000.1760705232.jpg | 600×600, 29 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI053.jpg | JUI053 pack shot | https://kapiva.in/detox/kapiva-wheat-grass-juice-1-l/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/272/12802/Wheatgrass_Juice272__53560.1760705294.jpg | 600×600, 29 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI054.jpg | JUI054 pack shot | https://kapiva.in/digestion/kapiva-triphala-juice-1l/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/402/10119/Juice_lable-FOP__77609.1725613423.jpg | 600×600, 41 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI062.jpg | JUI062 pack shot | https://kapiva.in/diabetes-care/kapiva-neem-juice-1-l/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/321/12792/neem_juice321__24472.1760704700.jpg | 600×600, 31 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI103.jpg | JUI103 pack shot | https://kapiva.in/immunity/kapiva-amla-juice-1-l/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/398/12803/Wild_Amla_Juice398__79216.1760705361.jpg | 600×600, 25 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI137.jpg | JUI137 pack shot | https://kapiva.in/blood-sugar-chronic-care/dia-free-2x-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1293/12640/Artboard_1__82794.1782303288.jpg | 600×600, 43 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI140.jpg | JUI140 pack shot | https://kapiva.in/weight-pain-mangement/artho-sure-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1330/13256/7__10878.1794919023.jpg | 600×600, 38 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI144.jpg | JUI144 pack shot | https://kapiva.in/bp-care-cholesterol/cholest-fit-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1256/14804/2_17__66812.1796795362.jpg | 600×600, 38 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI145.jpg | JUI145 pack shot | https://kapiva.in/pure-herbs/sea-buckthorn-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1345/14807/FOP_D2C_2__81152.1796903941.jpg | 600×600, 37 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI149.jpg | JUI149 pack shot | https://kapiva.in/solution/detox/liver-care-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/553/12791/Liver_Care_Juice553__32225.1779352471.jpg | 600×600, 27 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI150.jpg | JUI150 pack shot | https://kapiva.in/care/bp-xpert-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1414/14476/2_3_1__30344.1791526631.1280.1280__48562.1792122913.jpg | 600×600, 40 KB | Yes | og:image of the product page, resized to 600 px |
| products/JUI151.jpg | JUI151 pack shot | https://kapiva.in/women-s-health/shatavari-balance-juice/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1272/12036/Sharavari_Juice_FOP_Website__98439.1787737681.jpg | 600×600, 48 KB | Yes | og:image of the product page, resized to 600 px |
| products/MIS115.jpg | MIS115 pack shot | https://kapiva.in/men-s-health/shilajit-energy-resin/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1292/12654/FOP__00508.1754891397.jpg | 600×583, 27 KB | Yes | og:image of the product page, resized to 600 px |
| products/MIS137.jpg | MIS137 pack shot | https://kapiva.in/pure-herbs/gond-katira/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1355/13670/FOP__05691.1779958319.jpg | 600×600, 36 KB | Yes | og:image of the product page, resized to 600 px |
| products/OIL048.jpg | OIL048 pack shot | https://kapiva.in/skin-hair/virgin-coconut-oil-500ml/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1194/10617/FOP_D2C__84924.1736158023.jpg | 600×600, 41 KB | Yes | og:image of the product page, resized to 600 px |
| products/POW094.jpg | POW094 pack shot | https://kapiva.in/daily-wellness/organic-ashwagandha-powder/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1223/10870/FOP_Website__97733.1737461604.jpg | 600×600, 33 KB | Yes | og:image of the product page, resized to 600 px |
| products/POW095.jpg | POW095 pack shot | https://kapiva.in/freebies/moringa-powder-100-gm/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/products/1325/images/13598/moringa_powder___31601a__25826.1778493136.386.513.png?c=1 | 386×386, 11 KB | Yes | og:image of the product page, resized to 600 px |
| products/POW103.jpg | POW103 pack shot | https://kapiva.in/daily-wellness/organic-amla-powder/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1261/11800/Amla_Powder_FOP_D2C_Revised__47181.1745831779.jpg | 600×600, 28 KB | Yes | og:image of the product page, resized to 600 px |
| products/POW117.jpg | POW117 pack shot | https://kapiva.in/flash-sale/shilajit-gold-mix-coffee-flavour-80g/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1395/14065/Gold_Mix__68003.1787727379.webp | 600×600, 37 KB | Yes | og:image of the product page, resized to 600 px |
| products/POW121.jpg | POW121 pack shot | https://kapiva.in/women-s-health/shatavari-lacta-naturals/ | https://cdn11.bigcommerce.com/s-5h8rqg02f8/images/stencil/original/products/1337/13369/FOP__83209.1794910148.jpg | 600×600, 39 KB | Yes | og:image of the product page, resized to 600 px |
