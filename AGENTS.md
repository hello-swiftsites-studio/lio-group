# Lio Group — Repository Instructions

This repository is the canonical source of truth for the Lio Group corporate website. Make changes here first. Do not migrate the project to another builder or duplicate the site elsewhere.

## Before changing anything
1. Read this file and the relevant Lio Skills documents in the private `hello-swiftsites-studio/Lio-Skills` repository.
2. Inspect the existing page, shared CSS, JavaScript, assets and route structure.
3. State the exact scope and files that need to change.
4. Preserve existing brand identity, page content, information architecture and working interactions unless the task explicitly changes them.

## Brand system
- Brand: Lio Group
- Tagline: Intelligence crafted with care.
- Descriptor: AI Software · Est. Ghana
- Meaning: Limitless Intelligence & Opportunities
- Origin: Ghana · Founded 2024
- Focus: Artificial intelligence and software
- Founder: Kingsford Osei
- Visual foundation: Geist typography; black, off-white and restrained orange; architectural Open Joint mark.
- Design intent: premium, editorial, precise, technically credible and restrained.

Do not introduce a generic green AI aesthetic, random gradients, emoji decoration, stock-looking filler or unrelated brand language.

## Architecture
- This is a static HTML/CSS/JavaScript website.
- Keep existing routes and asset paths working.
- Shared site styles live in `assets/site.4f7c2e1a03.css`; additive Lio Skills overrides live in `assets/lio-skills.css`.
- Shared browser behaviour lives in `assets/app.7d2c91be4f.js`.
- Page routes use directory `index.html` files.
- Preserve metadata, canonical URLs, structured data, accessibility landmarks and the existing film assets.
- Avoid replacing minified production assets unless necessary. Prefer a separate, documented override or a source-level change with reproducible output.

## Design and implementation
- Apply the relevant specialist skills: art direction, navigation, spacing, immersive storytelling, responsive accessibility, and QA. Load commerce/product/authentication/3D skills only when those experiences are actually in scope.
- Do not force every Lio product into the corporate site. The main site introduces the company and its real products; product-specific experiences belong on their own pages or products.
- Every visible control must work. Do not invent products, partnerships, testimonials, metrics, clients, awards or research programmes.
- Preserve mobile-first usability, keyboard focus, semantic HTML, contrast and reduced-motion behaviour.
- Keep changes focused. Do not silently change business logic or external integrations.

## GitHub workflow
- Work on a feature branch for substantial changes; use small, descriptive commits.
- Review the diff before merging to `main`.
- Run the repository quality workflow and fix failures before merging.
- Never commit secrets, private customer data or local environment files.
- Do not claim visual/browser testing unless it was actually performed.
- Report changed files, checks run, remaining risks and deployment status.

## Definition of done
The requested change is present, all internal links/assets resolve, core controls work, responsive/accessibility checks are considered, the GitHub Actions quality check passes, and limitations are stated honestly.