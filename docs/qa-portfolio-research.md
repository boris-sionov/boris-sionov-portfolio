# QA portfolio research and project-page plan

Reviewed: 2026-09-27.

## Recommendation

**Best reference for Boris's project pages: [Roxane Nayara](https://roxanenayara.github.io/).**

This is a recommendation for the current task: explaining seven projects to hiring managers evaluating senior QA, QA leadership, and automation experience. It is not a claim that one portfolio is objectively best in every category.

Roxane combines a professional homepage with dedicated case-study pages. The most useful pages reviewed were:

- [QA process implementation](https://roxanenayara.github.io/cases/implantacao-processos-qa/index.html?v=25): starting context, personal contribution, implementation, team autonomy, and qualitative results.
- [Playwright API automation](https://roxanenayara.github.io/cases/poc-playwright-api/index.html?v=25): why the tool was selected, the progression from proof of concept to use, and a clear distinction between functioning automation and pipeline integration still in progress.
- [AI agents for QA](https://roxanenayara.github.io/cases/agentes-ia-qualidade/index.html?v=25): two agents with different scopes, input/output explanations, human review, and clearly labeled fictional examples. These examples are illustrative, not evidence of production results.

Borrow the information structure and clarity. Keep Boris's existing identity, visual system, factual content, and actual project scope. Do not copy another person's prose, outcomes, metrics, artwork, or examples.

## Review scope and method

The supplied [GitHub topic](https://github.com/topics/qa-portfolio) listed 120 repositories. All six listing pages were retrieved and deduplicated; page seven contained no further entries. Overview screening used the README introduction, section structure, and artifact/link indications for every repository. 119 README.md files were retrieved; oridinarelli's extensionless README was inspected on its repository page.

Selected finalists received deeper reading of their documentation or live pages. Three Roxane case studies, Karan's roster project and two incident case studies, Korb's PDF case studies, and representative HES/OrangeHRM artifact documents were inspected in addition to finalist overview documentation.

Criteria:

1. Suitability for explaining Boris's work to hiring decision-makers.
2. Clear context, contribution, approach, decisions, and outcomes.
3. Accessible evidence and explicit scope/status boundaries.
4. Technical substance without requiring a reader to inspect the whole codebase.
5. Ability to tell the story without a video.

This was a portfolio presentation/content review, not an audit of all source files or an independent verification of authors' employment, metrics, or test results. No third-party project code was installed or executed. The inventory below distinguishes overview screening from deeper review.

## Strongest references

| Reference | Most useful aspect | Assessment for Boris |
| --- | --- | --- |
| [Roxane Nayara](https://roxanenayara.github.io/) | Dedicated QA leadership, automation, and AI case studies | Main reference. Clear contribution and status; some pages are longer than Boris needs, so condense the structure. |
| [Korb / Andrey Lappo](https://korb.github.io/qa-portfolio/qa/) | Concrete findings linked to public issue discussions; problem, investigation, impact, and resolution | Best supporting reference for evidence and investigation stories. Adapt a single relevant example per project instead of a long catalogue. |
| [Karan Joshi](https://krnjsh87.github.io/) | Project pages connected to concise incident case studies | Useful simple structure: context, problem, approach, outcome. The inspected cases are short and would benefit from more supporting evidence. |
| [Gabriela Ambos](https://github.com/GabrielaAmbos/portfolio-qa/blob/main/README-EN.md) | Automation summaries with scope, stack, challenges, and execution-report links | Useful for making Boris's automation projects scannable and connecting them to artifacts. |
| [Oussama Maouche: HES case study](https://github.com/Oussama-MAOUCHE/Smart-metering-HES-QA-case-study) | Precise contribution, selected findings, sanitized case examples, and honest limits | Strong model when internal work cannot expose raw screenshots or source. Clearly states that later fixes/retests are not documented. |
| [Blistahub: OrangeHRM](https://github.com/Blistahub/qa-portfolio-orangehrm) | Traceability, discarded defect hypotheses, technical observations, and release reasoning | Strong manual-QA reasoning example. More detail than a portfolio landing page needs; link deeper artifacts. |
| [Toolshop QA](https://github.com/ycy92-tw/toolshop-qa-portfolio) | Scope, findings, screenshots, limitations, and a concrete example of correcting AI-drafted expectations | Useful for factual reporting and explaining the boundary between AI assistance and verified results. |
| [AngpeuK: DemoQA quality engineering](https://github.com/AngpeuK/demoqa-bookstore-quality) | Coverage layers, architecture, known defects, CI policy, and engineering tradeoffs | Useful for explaining why Boris's framework is structured as it is. Avoid importing features that his framework does not have. |
| [Daryal89: API/database/CI](https://github.com/daryal89/api-database-testing-portfolio) | Differentiates separate environments, complete defect coverage, and a smaller passing CI suite | Useful for avoiding misleading claims about coverage or all-green reports. Too detailed to copy wholesale into a project page. |
| [Lili Imerlishvili](https://github.com/LiliImerlishvili/QA-Portfolio) | Consistent project documentation grouped by discipline and platform | Useful supporting artifact organization; a folder catalogue alone does not explain Boris's contribution. |
| [Samiksha Patel: AI test generator](https://github.com/SamikshaPatel/ai-test-generator) | Architecture diagrams, report screenshots, configuration, and run instructions | Rich technical reference, but the README is dense and contains inconsistent smoke counts (32 versus 34). Do not treat its benefit claims or numbers as independently verified. |
| [Farhan Deshmukh](https://farhandeshmukh-qa-portfolio-website.vercel.app/) | Straightforward personal QA homepage | The inspected live project descriptions are broad and have less case-specific evidence than the selected reference. |

## Revised shared page structure

1. **Project introduction:** title, plain-English summary, platforms, stack, and confirmed current status. Existing artwork can accompany the introduction as a concept illustration.
2. **The problem:** what was difficult, repetitive, risky, or missing in the original workflow.
3. **My contribution:** distinguish what Boris built, designed, maintained, led, or collaborated on.
4. **How it works:** a concise workflow or architecture diagram based on verified implementation.
5. **Coverage and decisions:** supported scenarios/platforms and one or two meaningful design choices. Distinguish implemented work from plans.
6. **One concrete example:** an actual workflow, test case, finding, or tool output. Explain why it matters. Only include publicly shareable, verified material.
7. **Outcome and current limits:** documented outcomes; qualitative value when measurements are unavailable. Avoid invented savings or defect reductions.
8. **Evidence and navigation:** available screenshots, report samples, repository links, optional demo, back to portfolio, and optionally the next project.

Use shared structure with project-specific content. A manual test system needs coverage and traceability; a desktop tool needs its operating workflow; an automation framework needs layers and execution; an agent needs inputs, outputs, and review.

No empty video player or public 'coming soon' panel. Preserve existing demos. A later video can be added in an optional Demo section with a poster, controls, accessible title, captions where appropriate, and a Watch demo link. Text must explain the project independently.

## Application to the seven projects

| Project | Main story | Evidence to use or collect | Facts to verify before expanding copy |
| --- | --- | --- | --- |
| Mobile Automation Project | How reusable Python/Appium layers turn Android user flows into maintainable tests | Existing repository and video; real test/report sample when available | Keep Android scope explicit; the iOS concept artwork does not prove iOS support |
| Smart TV QA Management Tool | A cross-platform desktop workspace for device, package, app-lifecycle, inspection, debugging, remote-control, and stress-test workflows | Public repository, existing demo, and source-verified architecture | Source review confirms LG webOS, Android TV, and Samsung Tizen are implemented. VIDAA is planned after MQTT-over-TLS research. Preserve freetv-qa-tool.html. |
| QA Dashboard | Turning platform-specific Jira issues into release-risk visibility | Shareable dashboard screenshot or documented configuration/workflow | Exact implementation, data-refresh behavior, Boris's contribution, and supported filters |
| Multi-Platform Test System | Organizing and maintaining repeatable manual coverage across web, mobile, and TV | Existing Testomat.io screenshots; selected shareable test-case example | Use consistent, verified case count; identify screenshots as a subset, not full coverage |
| Cross-Platform Smart TV Framework | Shared test intent with platform-specific interaction layers | Verified architecture diagram; sample test and Allure result if available | Which platforms/scenarios run today; API validation details; actual execution and reporting workflow |
| QA Agents | Two distinct assistants for Jira-ready issues and platform-aware Testomat.io cases | Sanitized real input/output pairs after review | How inputs are supplied, how Boris reviews results, and whether outputs are copied/exported or integrated directly |
| Web Automation | Playwright checks for confirmed streaming-site user journeys | Real test excerpt, report, or shareable execution screenshot | Actual covered journeys, framework structure, browsers, execution method, and any CI integration |

The Portfolio Website case-study route can remain outside the seven featured projects. This research does not add an eighth carousel item.

## Implementation sequence

1. Resolve factual gaps in the table using Boris's project repositories and supplied information.
2. Build one representative page using the existing static HTML/CSS system.
3. Adapt it to the other six projects, adding only the sections each project can substantiate.
4. Add View project links to all seven cards, preserving carousel order and existing routes.
5. Verify desktop/mobile, dark/light, keyboard navigation, links, optional media, and cache-busted assets.

## Complete topic inventory

Every entry below received overview screening. 'Deeper review' means additional finalist content was read; it does not mean a code audit or independent validation of claims.

| # | Repository | Review depth |
| --- | --- | --- |
| 1 | [eGoOki/QA-Portfolio](https://github.com/eGoOki/QA-Portfolio) | Overview screening |
| 2 | [Korb/qa-portfolio](https://github.com/Korb/qa-portfolio) | Deeper review |
| 3 | [farhandeshmukh17/FarhanDeshmukh-Qa-Portfolio](https://github.com/farhandeshmukh17/FarhanDeshmukh-Qa-Portfolio) | Deeper review |
| 4 | [LiliImerlishvili/QA-Portfolio](https://github.com/LiliImerlishvili/QA-Portfolio) | Deeper review |
| 5 | [brunolopes-ti/qa-api-tests](https://github.com/brunolopes-ti/qa-api-tests) | Overview screening |
| 6 | [Kavyakb58/testavyacart-ecommerce-application](https://github.com/Kavyakb58/testavyacart-ecommerce-application) | Overview screening |
| 7 | [ErayLyumanov/QA-Portfolio-iTaskApp](https://github.com/ErayLyumanov/QA-Portfolio-iTaskApp) | Overview screening |
| 8 | [Ramonjrtan/binance-web3-wallet-test-cases](https://github.com/Ramonjrtan/binance-web3-wallet-test-cases) | Overview screening |
| 9 | [SamikshaPatel/ai-test-generator](https://github.com/SamikshaPatel/ai-test-generator) | Deeper review |
| 10 | [jinsajoy13/Game-Testing-Portfolio](https://github.com/jinsajoy13/Game-Testing-Portfolio) | Overview screening |
| 11 | [tollysho/saucedemo-system-validation](https://github.com/tollysho/saucedemo-system-validation) | Overview screening |
| 12 | [TeaTime23/QA-Portfolio](https://github.com/TeaTime23/QA-Portfolio) | Overview screening |
| 13 | [ProfAbeMalkovitch/playwright-framework](https://github.com/ProfAbeMalkovitch/playwright-framework) | Overview screening |
| 14 | [MHDeArriba/MatiasDeArriba](https://github.com/MHDeArriba/MatiasDeArriba) | Overview screening |
| 15 | [BearNov/dummyjson-ecommerce-api-qa](https://github.com/BearNov/dummyjson-ecommerce-api-qa) | Overview screening |
| 16 | [deafzero/TheBlazeExperiment](https://github.com/deafzero/TheBlazeExperiment) | Overview screening |
| 17 | [farhandeshmukh17/FarhanDeshmukh17](https://github.com/farhandeshmukh17/FarhanDeshmukh17) | Overview screening |
| 18 | [afshanra1987-hash/ShopEase-QA-Portfolio](https://github.com/afshanra1987-hash/ShopEase-QA-Portfolio) | Overview screening |
| 19 | [Swayam04600/OpenCart-ManualTesting-User-End](https://github.com/Swayam04600/OpenCart-ManualTesting-User-End) | Overview screening |
| 20 | [BearNov/restful-booker-qa-portfolio](https://github.com/BearNov/restful-booker-qa-portfolio) | Overview screening |
| 21 | [Szujo-Janos/Aptoria](https://github.com/Szujo-Janos/Aptoria) | Overview screening |
| 22 | [jinsajoy13/SoftwareTesting-Projects](https://github.com/jinsajoy13/SoftwareTesting-Projects) | Overview screening |
| 23 | [sensenigjoshuab/qa-playwright-saucedemo-demo](https://github.com/sensenigjoshuab/qa-playwright-saucedemo-demo) | Overview screening |
| 24 | [OlenaKolchyk/devlovers-qa-testing](https://github.com/OlenaKolchyk/devlovers-qa-testing) | Overview screening |
| 25 | [krnjsh87/krnjsh87.github.io](https://github.com/krnjsh87/krnjsh87.github.io) | Deeper review |
| 26 | [ashak-odree/fiddler-https-traffic-interception](https://github.com/ashak-odree/fiddler-https-traffic-interception) | Overview screening |
| 27 | [rootofevi1/ui-testing-saucedemo](https://github.com/rootofevi1/ui-testing-saucedemo) | Overview screening |
| 28 | [ayllaabreu/Demoblaze-portifolio-qa](https://github.com/ayllaabreu/Demoblaze-portifolio-qa) | Overview screening |
| 29 | [ahmadmirsanei/qa-manual-testing-project](https://github.com/ahmadmirsanei/qa-manual-testing-project) | Overview screening |
| 30 | [kanith10/smoke-gun-qa-test-cases](https://github.com/kanith10/smoke-gun-qa-test-cases) | Overview screening |
| 31 | [oridinarelli/qa-portfolio](https://github.com/oridinarelli/qa-portfolio) | Overview screening |
| 32 | [TommyXu1990/postman-regression-tests](https://github.com/TommyXu1990/postman-regression-tests) | Overview screening |
| 33 | [akshatkund24/BharatBites-QA-Manual-Testing](https://github.com/akshatkund24/BharatBites-QA-Manual-Testing) | Overview screening |
| 34 | [liliaqvq/wild-bugs-log](https://github.com/liliaqvq/wild-bugs-log) | Overview screening |
| 35 | [Szujo-Janos/playwright-ui-testing-demo](https://github.com/Szujo-Janos/playwright-ui-testing-demo) | Overview screening |
| 36 | [ghanendra-sdet/travel-marketplace-platform](https://github.com/ghanendra-sdet/travel-marketplace-platform) | Overview screening |
| 37 | [Szujo-Janos/qa-test-strategy-samples](https://github.com/Szujo-Janos/qa-test-strategy-samples) | Overview screening |
| 38 | [Oussama-MAOUCHE/Smart-metering-HES-QA-case-study](https://github.com/Oussama-MAOUCHE/Smart-metering-HES-QA-case-study) | Deeper review |
| 39 | [alex-menshikov-qa/scooter-api-tests](https://github.com/alex-menshikov-qa/scooter-api-tests) | Overview screening |
| 40 | [kate-smernykh/qa-portfolio](https://github.com/kate-smernykh/qa-portfolio) | Overview screening |
| 41 | [dhavig/voice-assistant-qa-portfolio](https://github.com/dhavig/voice-assistant-qa-portfolio) | Overview screening |
| 42 | [LuisAdonais/istqb-manual-qa-ecommerce](https://github.com/LuisAdonais/istqb-manual-qa-ecommerce) | Overview screening |
| 43 | [rootofevi1/Aston_AQA_50](https://github.com/rootofevi1/Aston_AQA_50) | Overview screening |
| 44 | [rootofevi1/java-unit-testing-basics](https://github.com/rootofevi1/java-unit-testing-basics) | Overview screening |
| 45 | [zafpan/automation-testing-sandbox](https://github.com/zafpan/automation-testing-sandbox) | Overview screening |
| 46 | [Szujo-Janos/api-testing-pytest-demo](https://github.com/Szujo-Janos/api-testing-pytest-demo) | Overview screening |
| 47 | [Navaruj/robot-framework-automation-exercise](https://github.com/Navaruj/robot-framework-automation-exercise) | Overview screening |
| 48 | [ghanendra-sdet/lms-platform](https://github.com/ghanendra-sdet/lms-platform) | Overview screening |
| 49 | [danilosalmaso/taskflow-manual-testing-portfolio](https://github.com/danilosalmaso/taskflow-manual-testing-portfolio) | Overview screening |
| 50 | [ashak-odree/recipes-add-system](https://github.com/ashak-odree/recipes-add-system) | Overview screening |
| 51 | [Fmarcelino33/qa-bug-reports](https://github.com/Fmarcelino33/qa-bug-reports) | Overview screening |
| 52 | [RoxaneNayara/RoxaneNayara.github.io](https://github.com/RoxaneNayara/RoxaneNayara.github.io) | Deeper review |
| 53 | [gsim-ran/QA-test-cases](https://github.com/gsim-ran/QA-test-cases) | Overview screening |
| 54 | [GabrielaAmbos/portfolio-qa](https://github.com/GabrielaAmbos/portfolio-qa) | Deeper review |
| 55 | [ghanendra-sdet/healthcare-insurance-platform](https://github.com/ghanendra-sdet/healthcare-insurance-platform) | Overview screening |
| 56 | [Kavyakb58/testavyacart-manual-testing-project](https://github.com/Kavyakb58/testavyacart-manual-testing-project) | Overview screening |
| 57 | [ghanendra-sdet/hrms-platform](https://github.com/ghanendra-sdet/hrms-platform) | Overview screening |
| 58 | [vijaygokul13/manual-software-testing-projects](https://github.com/vijaygokul13/manual-software-testing-projects) | Overview screening |
| 59 | [Montana054/todoist-api-testing](https://github.com/Montana054/todoist-api-testing) | Overview screening |
| 60 | [AndreeaGrg-SoftwareTesting/SoftwareTesting-Portofolio](https://github.com/AndreeaGrg-SoftwareTesting/SoftwareTesting-Portofolio) | Overview screening |
| 61 | [SaiHemanthMaddi/zenithcore-digital-bank-manual-testing](https://github.com/SaiHemanthMaddi/zenithcore-digital-bank-manual-testing) | Overview screening |
| 62 | [M-Vinicius35/QA-mobile-test](https://github.com/M-Vinicius35/QA-mobile-test) | Overview screening |
| 63 | [krizhanski/manual-qa-security-portfolio](https://github.com/krizhanski/manual-qa-security-portfolio) | Overview screening |
| 64 | [sribalija20-neela/ecommerce-manual-testing-portfolio](https://github.com/sribalija20-neela/ecommerce-manual-testing-portfolio) | Overview screening |
| 65 | [zainababbas514/ZainabAbbas](https://github.com/zainababbas514/ZainabAbbas) | Overview screening |
| 66 | [tanvirss1015/opencart-manual-testing-project](https://github.com/tanvirss1015/opencart-manual-testing-project) | Overview screening |
| 67 | [rootofevi1/api-testing-reqres](https://github.com/rootofevi1/api-testing-reqres) | Overview screening |
| 68 | [ghanendra-sdet/project-central](https://github.com/ghanendra-sdet/project-central) | Overview screening |
| 69 | [AngpeuK/demoqa-bookstore-quality](https://github.com/AngpeuK/demoqa-bookstore-quality) | Deeper review |
| 70 | [Szujo-Janos/accessibility-testing-playwright-demo](https://github.com/Szujo-Janos/accessibility-testing-playwright-demo) | Overview screening |
| 71 | [gabodo/qa-test-cases](https://github.com/gabodo/qa-test-cases) | Overview screening |
| 72 | [Navaruj/stpb-robot-framework-automation](https://github.com/Navaruj/stpb-robot-framework-automation) | Overview screening |
| 73 | [Najla-ragrag/demoqa-bookstore-api-testing](https://github.com/Najla-ragrag/demoqa-bookstore-api-testing) | Overview screening |
| 74 | [siraajul/testfolio](https://github.com/siraajul/testfolio) | Overview screening |
| 75 | [sweetabstraction/manual-testing-demo-webshop](https://github.com/sweetabstraction/manual-testing-demo-webshop) | Overview screening |
| 76 | [ycy92-tw/toolshop-qa-portfolio](https://github.com/ycy92-tw/toolshop-qa-portfolio) | Deeper review |
| 77 | [alex-menshikov-qa/scooter-ui-tests](https://github.com/alex-menshikov-qa/scooter-ui-tests) | Overview screening |
| 78 | [Szujo-Janos/sql-data-validation-qa-demo](https://github.com/Szujo-Janos/sql-data-validation-qa-demo) | Overview screening |
| 79 | [ajiinomotoo/qa-manual-testing-demoQA-form](https://github.com/ajiinomotoo/qa-manual-testing-demoQA-form) | Overview screening |
| 80 | [Szujo-Janos/rest-radar-github-package](https://github.com/Szujo-Janos/rest-radar-github-package) | Overview screening |
| 81 | [MHDeArriba/proyecto-pre-entrega](https://github.com/MHDeArriba/proyecto-pre-entrega) | Overview screening |
| 82 | [ashak-odree/charles-proxy-mobile-traffic-interception](https://github.com/ashak-odree/charles-proxy-mobile-traffic-interception) | Overview screening |
| 83 | [AlisaGulyukina/Manual-QA-Testing-Projects](https://github.com/AlisaGulyukina/Manual-QA-Testing-Projects) | Overview screening |
| 84 | [Toluwalase-Taiwo/qa_ecommerce](https://github.com/Toluwalase-Taiwo/qa_ecommerce) | Overview screening |
| 85 | [Antonioosss/manual-testing-ecommerce-app](https://github.com/Antonioosss/manual-testing-ecommerce-app) | Overview screening |
| 86 | [Blistahub/qa-portfolio-orangehrm](https://github.com/Blistahub/qa-portfolio-orangehrm) | Deeper review |
| 87 | [naveenganji99/Game-Testing-Projects](https://github.com/naveenganji99/Game-Testing-Projects) | Overview screening |
| 88 | [MegaputriPanjaitan/manual-testing-orangeHRMdemo](https://github.com/MegaputriPanjaitan/manual-testing-orangeHRMdemo) | Overview screening |
| 89 | [Szujo-Janos/bug-reporting-casebook](https://github.com/Szujo-Janos/bug-reporting-casebook) | Overview screening |
| 90 | [byTekhno/testgrow-internet-bank-qa](https://github.com/byTekhno/testgrow-internet-bank-qa) | Overview screening |
| 91 | [ghanendra-sdet/fintech-collection-engine](https://github.com/ghanendra-sdet/fintech-collection-engine) | Overview screening |
| 92 | [MHDeArriba/juego-de-memoria](https://github.com/MHDeArriba/juego-de-memoria) | Overview screening |
| 93 | [kitkotcat/web-ui-ux-testing](https://github.com/kitkotcat/web-ui-ux-testing) | Overview screening |
| 94 | [mikeclark206/tidal-postman-tests](https://github.com/mikeclark206/tidal-postman-tests) | Overview screening |
| 95 | [Barbyland/qa-portfolio](https://github.com/Barbyland/qa-portfolio) | Overview screening |
| 96 | [DilmiJayakodi/facebook-login-signup-manual-testing](https://github.com/DilmiJayakodi/facebook-login-signup-manual-testing) | Overview screening |
| 97 | [Navaruj/saucedemo-robot-framework-automation](https://github.com/Navaruj/saucedemo-robot-framework-automation) | Overview screening |
| 98 | [ghanendra-sdet/fintech-connected-banking-platform](https://github.com/ghanendra-sdet/fintech-connected-banking-platform) | Overview screening |
| 99 | [karolinyoliveira1-lab/portfolio-qa-orangehrm-login](https://github.com/karolinyoliveira1-lab/portfolio-qa-orangehrm-login) | Overview screening |
| 100 | [ghanendra-sdet/reseller-management-platform](https://github.com/ghanendra-sdet/reseller-management-platform) | Overview screening |
| 101 | [ghanendra-sdet/yobo](https://github.com/ghanendra-sdet/yobo) | Overview screening |
| 102 | [Kattiell/parity-gate](https://github.com/Kattiell/parity-gate) | Overview screening |
| 103 | [aleandrade06/qa-portfolio](https://github.com/aleandrade06/qa-portfolio) | Overview screening |
| 104 | [ashak-odree/get-personal-voicemail-android-qa](https://github.com/ashak-odree/get-personal-voicemail-android-qa) | Overview screening |
| 105 | [ajiinomotoo/qa-manual-testing-saucedemo](https://github.com/ajiinomotoo/qa-manual-testing-saucedemo) | Overview screening |
| 106 | [Szujo-Janos/hungarian-llm-evaluation-toolkit](https://github.com/Szujo-Janos/hungarian-llm-evaluation-toolkit) | Overview screening |
| 107 | [amoskalfonn-cmyk/amos-kalfon-addiction-website](https://github.com/amoskalfonn-cmyk/amos-kalfon-addiction-website) | Overview screening |
| 108 | [vitor-masiero/portfolio](https://github.com/vitor-masiero/portfolio) | Overview screening |
| 109 | [wherkt-qa/slim-mom-manual-testing-project](https://github.com/wherkt-qa/slim-mom-manual-testing-project) | Overview screening |
| 110 | [daryal89/api-database-testing-portfolio](https://github.com/daryal89/api-database-testing-portfolio) | Deeper review |
| 111 | [Szujo-Janos/qa-functional-testing-portfolio](https://github.com/Szujo-Janos/qa-functional-testing-portfolio) | Overview screening |
| 112 | [Tala-Veklenko/Portfolio](https://github.com/Tala-Veklenko/Portfolio) | Overview screening |
| 113 | [ghanendra-sdet/bbps-bill-payment-platform](https://github.com/ghanendra-sdet/bbps-bill-payment-platform) | Overview screening |
| 114 | [bellatrijuliana/bella-bank-playwright](https://github.com/bellatrijuliana/bella-bank-playwright) | Overview screening |
| 115 | [emersonTSsantos/QA-test-project-swaglabs](https://github.com/emersonTSsantos/QA-test-project-swaglabs) | Overview screening |
| 116 | [edk5593903/edk5593903](https://github.com/edk5593903/edk5593903) | Overview screening |
| 117 | [anadanelia369/QA-Portfolio](https://github.com/anadanelia369/QA-Portfolio) | Overview screening |
| 118 | [byTekhno/saucedemo-qa](https://github.com/byTekhno/saucedemo-qa) | Overview screening |
| 119 | [ghanendra-sdet/fintech-payout-engine](https://github.com/ghanendra-sdet/fintech-payout-engine) | Overview screening |
| 120 | [ghanendra-sdet/ai-dispute-resolution-engine](https://github.com/ghanendra-sdet/ai-dispute-resolution-engine) | Overview screening |
