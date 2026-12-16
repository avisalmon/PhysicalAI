# Visual QA — mandatory release review

Before marking a slide revision complete:
1. Render the actual Reveal.js deck in Chromium (not an approximation), in both light and dark themes, at presentation and mobile viewport sizes.
2. Capture every slide, including vertical slides and the final fragment state. Review typography, hierarchy, contrast, overflow, overlaps, diagrams, source labels, navigation and missing assets. Test interactive fragments and video playback separately; screenshots alone do not establish them.
3. Record the commit, screenshots, report, identified issues and manual review status. Fix material defects and rerun. A green automated geometry check is not visual sign-off. If rendering is blocked, explicitly mark visual QA incomplete.
4. Run the Visual QA GitHub Actions workflow automatically on deck changes or manually. Download its screenshot/report artifact. Local equivalent: install Playwright and Chromium, then run `python scripts/visual_qa.py` from the repository root with access to the external assets.
5. Review small-text flags in the context of projection and mobile readability. Runtime errors and clipping are failures. Do not claim a complete visual review before inspecting the output.

## Initial review (2026-12-16)

The ecosystem slide was rendered in a local Chromium approximation using the deck's inline CSS, on a 1400×800 canvas in both themes. The six groups were distinguishable, with no apparent clipping; dense body copy was identified as a projection-readability concern. The complete Reveal runtime was not available in that environment. This is a partial review, not a full-deck pass. The workflow below provides the actual-render path. 

## Actual browser run (2026-12-16)

GitHub Actions run 49779041663 generated 200 desktop screenshots (50 slides, two viewports and two themes) with actual Reveal.js. The archive was downloaded and inspected. Dark theme had severe contrast problems; three dense slides (everyday tasks, vendor matrix and transformer bandwidth) had viewport clipping. Mobile capture stopped on a numeric slide-index formatting error. Added explicit theme colors and dense-slide layout adjustments, and corrected index formatting. A rerun is needed; not yet signed off. The videos were deliberately not played by automated QA.

## Follow-up browser run (2026-12-16)

[Run 49781774847](https://github.com/avisalmon/PhysicalAI/actions/runs/49781774847) yielded 200 desktop screenshots. Reviewed both theme contact sheets and the remaining clipped slide at full size. Dark-mode contrast improved; the everyday tasks and vendor matrix no longer show viewport clipping. Geometry flags fell from 52 to 4 (one source line on the transformer slide across the four desktop combinations). The portrait mobile run failed because Reveal reported a nonfinite slide index, consistent with automatic scroll view activation at narrow widths. Changes: compact the transformer diagram/formula, keep explicit slide navigation on mobile, enumerate slide coordinates from the actual slide structure and rerun. Small-font review warnings remain, especially dense technical tables; they are not a verified projection-readability pass. Video playback is outside the automated test. Final visual sign-off pending.

## Successful automated browser run (2026-12-16)

[Run 49782299743](https://github.com/avisalmon/PhysicalAI/actions/runs/49782299743) passed: 300 screenshots, 50 slide states × 2 themes × 3 viewports; zero runtime errors and no automated clipping/missing-image flags. Desktop contact sheets and the ecosystem slide were visually reviewed in both themes. Portrait mobile renders the landscape slide at reduced scale; landscape orientation is preferable for reading dense tables. Small-text advisories remain (1,124 element instances across renders, including table cells and footnotes); these are not unique slide defects. Manual inspection identified one clipped SVG label inside the transformer diagram, despite the passing geometry test; shortened and separated its label and moved the arrow. Recheck the changed slide in the next run. Video playback was intentionally excluded. Automated pass does not imply comprehensive accessibility or content verification.
