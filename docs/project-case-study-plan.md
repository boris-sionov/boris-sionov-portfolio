# Project Case Study Plan

## Goal

Create one clear, English-language case-study page for each of the seven featured portfolio projects. The pages will use the content structure that works well in Roxane Nayara's portfolio while preserving Boris Sionov's current visual identity, technical credibility, and dark/light themes.

Each page should help a recruiter or engineering manager understand four things quickly:

1. What problem the project addresses.
2. What Boris designed, built, or maintained.
3. How the system or QA workflow is structured.
4. Why the work matters to product quality and release decisions.

## Core Decisions

- All visible content will be in English.
- All seven projects will have a dedicated case-study page.
- Every page will include a prominent, project-specific architecture visual.
- A video is optional and appears only when a real demonstration exists.
- A GitHub button appears only when a public repository is available.
- Projects without public source code will use architecture, workflow, screenshots, and carefully written scope as evidence.
- No confidential screenshots, employer details, metrics, integrations, or implementation claims will be invented.
- Existing project routes will be preserved where already published, including `projects/freetv-qa-tool.html`.

## Shared Page Structure

Every case study will use the same recognizable information order, with enough visual variation to avoid feeling like a copied template.

1. **Project introduction**
   - Project name and category
   - One-sentence explanation
   - Technology or method tags
   - Optional actions: repository, demo, or evidence

2. **Why the project exists**
   - The QA problem or operational friction
   - The product or platform context

3. **My contribution**
   - The work Boris personally built, organized, authored, or maintained
   - Clear limits where the page describes a concept rather than a public implementation

4. **Architecture**
   - A large, readable architecture illustration
   - Exact labels based on verified project facts
   - A short caption explaining how to read the visual

5. **Workflow**
   - Three to five concrete stages
   - Input, processing, validation, and output where applicable

6. **Coverage and capabilities**
   - Supported platforms, test areas, or system capabilities
   - Planned support clearly separated from current support

7. **QA value**
   - Practical value for maintainability, regression testing, risk visibility, or release readiness
   - Qualitative outcomes unless a real metric is available

8. **Evidence**
   - Demo video, real screenshots, or public repository when available
   - Omitted cleanly when no public evidence can be shown

9. **Project navigation**
   - Back to portfolio
   - Next project

## Architecture Visual System

The architecture visuals are the main technical evidence on every page. They should look like clear engineering diagrams rather than decorative artwork or fake product screenshots.

### Visual direction

- Wide 16:9 or 3:2 composition that remains readable on mobile.
- A controlled left-to-right or top-to-bottom flow.
- Four to six primary nodes per diagram.
- Short labels, strong hierarchy, and one highlighted path.
- Current portfolio colors: midnight surfaces, violet structure, cyan signals, and restrained pink accents.
- Matching dark and light versions where contrast requires separate assets.
- Exact text rendered cleanly; no AI-generated lettering.
- Descriptive alternative text and a nearby text explanation for accessibility.

### Project-specific diagrams

#### 1. Mobile Automation Project

Show the automation path:

`pytest tests -> fixtures and configuration -> page objects and reusable actions -> Appium / UiAutomator2 -> Android application`

Show Allure reporting as the execution output. The diagram must describe the implemented Android framework and must not imply completed iOS support.

#### 2. Smart TV QA Management Tool

Show the desktop tool layers:

`Angular interface -> Tauri bridge -> Rust commands -> platform managers -> Smart TV devices`

LG webOS, Android TV, and Samsung Tizen will be labeled as supported today. The diagram should distinguish their real protocol paths: SSH/Luna/SFTP for LG, bundled ADB for Android TV, and SDB plus the Tizen CLI for Samsung. VIDAA remains planned, with the MQTT-over-TLS connection approach already researched.

The Samsung path should also surface the implemented signed-WGT workflow: package rebuilding, environment/version artwork, DUID-aware certificate matching, signing, installation, CDP inspection, remote control, and stress testing.

#### 3. QA Dashboard

Show the information flow:

`Jira issues -> normalized issue fields -> platform / severity / status / regression / blocker views -> QA triage -> release-readiness discussion`

This is an information architecture diagram, not a claim about a custom backend or Jira integration that has not been documented.

#### 4. Multi-Platform Test System

Show the test-management model:

`Product areas and platforms -> Testomat.io suites -> maintained test cases -> regression execution -> findings and coverage maintenance`

The visual should communicate that the visible Smart TV suite is one part of more than 1,000 maintained cases across web, mobile, Smart TV, Android TV, and Apple TV.

#### 5. Cross-Platform Smart TV Framework

Show the shared automation architecture:

`Shared pytest scenarios -> platform abstraction -> platform-specific drivers and locators -> Appium -> TV applications`

UI assertions, API validation, and Allure reports should appear as supporting validation and reporting paths.

#### 6. QA Agents

Show two separate, human-reviewed flows:

- `Tester notes -> issue-report agent -> structured Jira-ready draft -> QA review`
- `Platform and scope -> test-suite agent -> Testomat.io-ready regression cases -> QA review`

The diagram must not imply that either agent publishes directly to Jira or Testomat.io unless that integration is verified later.

#### 7. Web Automation

Show the browser-test path:

`Playwright tests -> browser automation -> streaming website -> assertions -> regression results`

Keep browser, CI, and reporting details generic until the exact implementation is confirmed.

## Repository and Evidence Rules

| Project | Public repository | Current evidence |
| --- | --- | --- |
| Mobile Automation Project | Yes | GitHub repository and YouTube demo |
| Smart TV QA Management Tool | Yes | GitHub repository and local demo video |
| QA Dashboard | No public link planned | Architecture and documented workflow |
| Multi-Platform Test System | No public link planned | Real Testomat.io screenshots and architecture |
| Cross-Platform Smart TV Framework | No public link planned | Architecture and documented capabilities |
| QA Agents | No public link planned | Architecture and documented workflows |
| Web Automation | No public link planned | Architecture and documented scope |

If repository access changes later, the page can add a repository action without changing its structure.

## Content Requirements by Project

Before a page is considered complete, its copy must answer:

- What was the trigger for creating this project?
- What part did Boris own?
- What goes into the system?
- What are the main components or stages?
- What comes out of the system?
- Which platforms are supported now?
- Which items are planned or intentionally outside scope?
- What evidence can be shown publicly?

Unknown details should be omitted or marked for later confirmation. They should never be filled with plausible-sounding assumptions.

## Implementation Phases

### Phase 1: Shared case-study foundation

- Finish the reusable header, hero, content rows, sticky section navigation, and next-project footer.
- Keep the implementation dependency-free in HTML, CSS, and the existing JavaScript.
- Preserve theme switching, keyboard access, focus styles, reduced-motion behavior, and responsive layouts.
- Keep the current portfolio card order.

### Phase 2: Architecture visuals

- Create one source diagram for each project from the mappings in this plan.
- Produce theme-compatible assets with exact labels.
- Add an Architecture section and navigation link to every case-study page.
- Check each diagram at desktop and mobile sizes before finalizing it.

### Phase 3: Project-specific evidence

- Keep the existing mobile automation video and public repository.
- Keep the Smart TV QA Management Tool video and public repository.
- Move the Testomat.io screenshots into the Multi-Platform Test System case study.
- Use the existing project concept artwork as supporting hero imagery.
- Leave demo and repository actions out when no public artifact exists.

### Phase 4: Homepage integration

- Add a visible `View project` action to every portfolio card.
- Keep the Smart TV tool description aligned with the source repository: LG webOS, Android TV, and Samsung Tizen are implemented; VIDAA is planned.
- Confirm every card opens the correct case study.
- Preserve the intentional seven-project runtime order.

### Phase 5: Content and accessibility review

- Review all visible copy for clear English and consistent terminology.
- Confirm project names match the homepage and repository guide.
- Verify every image has accurate alternative text, width, height, and loading behavior.
- Ensure diagrams are explained in text and do not rely on color alone.
- Confirm all external links are real and all internal links resolve.

### Phase 6: Visual verification

- Serve the site locally on port 4001.
- Check all seven pages on desktop and mobile.
- Check dark and light themes.
- Test the theme toggle, section links, demo controls, repository links, back links, and next-project links.
- Confirm long titles, tags, and architecture labels do not clip or overflow.
- Confirm the latest cache-busted stylesheet is loaded on every affected page.

## Definition of Done

The project-page work is complete when:

- All seven homepage projects link to an English case study.
- Every case study has a clear architecture visual that matches verified facts.
- Only projects with public source code show a repository button.
- Existing videos and screenshots work and are placed on the relevant page.
- Current and planned platform support are clearly separated.
- The pages work at desktop and mobile sizes in dark and light themes.
- Navigation and interactive controls work with a keyboard.
- No confidential content, unsupported claim, or invented metric appears anywhere.

## Future Additions

- Add new demo videos without changing the page layout.
- Add repository buttons when a project becomes public.
- Replace concept artwork with real, safe screenshots when they become available.
- Add verified outcomes or metrics only when supporting evidence exists.
