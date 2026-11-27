# URL Discovery and Online Resource Verification

## Purpose

Identify every web address embedded, printed, cited or encoded in the in-scope package, then determine whether each destination is reachable and whether the actual resource is the one described and suitable for its intended educational or evidential purpose. This procedure applies to learner-facing resources and to external sources cited to support manuscript claims.

**Discovery is not verification.** Extracting a URL, seeing a search result, or receiving an HTTP success response does not establish that the intended page is available, that it contains the described resource, that its content is accurate, or that it is suitable for learners.

## 1. Discover and inventory URLs before checking them

For the complete in-scope package, identify URL occurrences from all accessible files, not only from a bibliography or a manually selected list. Look for:

- visible `http://` and `https://` strings in body text, captions, footnotes, endnotes, references, appendices, tables, headers, footers, notes and source credits;
- embedded hyperlink targets whose displayed text is not itself a URL, including DOCX/ODT links, PDF link annotations, PowerPoint slide links, spreadsheet cell hyperlinks and HTML `href`, `src`, `action`, `poster` and embedded-player targets;
- URLs in Markdown, HTML, XML, JSON, CSV and other structured source files;
- links in QR codes and short-link labels, where the QR destination can be decoded safely with available tools;
- external URLs in image/media credits, figure source notes, citations and bibliography entries;
- video, animation, simulation, online quiz, interactive exercise, virtual lab, website, downloadable worksheet, dataset and other online learning resources.

Use `scripts/extract_url_inventory.py` where the host can run it. Example:

```bash
python3 scripts/extract_url_inventory.py /path/to/review-package --output /path/to/review-output/url-resource-audit-register.csv
```

The script performs offline extraction only. It does not contact the internet, test availability, inspect page content, decode QR images or establish rights. Supplement it by inspecting relevant source files and rendered pages. For unsupported formats, scanned pages, image-only links, QR codes, legacy binary Office documents or extraction failures, record the limitation and use an available conversion or manual visual method. Never infer that a file contains no URLs merely because the extractor returned no rows.

Record **each occurrence** with its source file and locator, displayed link text or context, original URL and extraction method. Assign one resource ID to a unique destination and separate occurrence IDs to repeated uses. Repeated destinations may be checked once for reachability, but every occurrence must still be checked for whether the link is appropriate in that particular context. Keep distinct URLs with different query parameters when those parameters may change the resource, activity, language, class, quiz or tracking destination.

Classify each destination, at minimum, as one of: cited source/reference; video; animation; simulation/virtual lab; online quiz/interactive exercise; website/article; downloadable document/data; image/media asset; tool/platform; other; or to be classified. Record the associated LO/section and the purpose the manuscript assigns to it.

## 2. Verify each original destination using available web/browser tools

When a web or browser tool is available, open the **original URL itself**. Do not rely only on a search-result snippet, a cached title, a domain homepage or the fact that the URL is syntactically valid. Record the date checked and the tool result. Search for the intended resource only when direct access fails or when you need to corroborate its title, creator or replacement URL; do not silently substitute a different page.

For each URL, check separately:

1. **Reachability:** does the supplied URL open? Record the final destination after redirects and any redirect chain that changes the resource.
2. **Identity:** does the destination contain the title, creator/channel, publisher or organisation stated in the manuscript?
3. **Resource match:** is this the exact video, animation, simulation, quiz, article, file or activity intended, rather than a homepage, search page, unrelated item or expired resource?
4. **Educational/scientific relevance:** is the actual content relevant to the associated LO, age/class level and stated learning purpose? Where scientific claims are made, evaluate the content against appropriate authoritative evidence.
5. **Currency and integrity:** is the resource still maintained and does it show a publication/update date or version where relevant? Does it contain obvious errors, misleading content, intrusive advertisements or unrelated material that undermines its use?
6. **Learner access:** does it require an account, payment, invitation, teacher approval, a particular device/app, cookies, an age gate or a specific network/region? Do not assume a resource is freely available because its landing page loads.
7. **Accessibility and classroom practicality:** check captions/transcripts, audio/visual alternatives, keyboard or mobile usability where relevant, data demands and a feasible offline alternative. Do not claim a full accessibility audit unless one was performed.
8. **Citation support:** for a cited source, confirm that the cited item is the correct work and that it actually supports the associated claim. A functioning link to an unrelated page does not validate a citation.

An HTTP 200 or a page opening is only reachability evidence. It does not prove the resource is suitable, scientifically accurate, fully functional or accessible. Conversely, a 403, timeout or anti-bot response is not automatically proof that a resource is permanently broken; retry with another available browser method or corroborate its current official destination, then record the limitation.

Never log into a learner's/private account, bypass access controls, submit personal information, submit a real quiz response, make a purchase or accept risky downloads merely to test a URL. A gated activity can be marked as reachable but functionally unverified or access-restricted. Do not open or download suspicious executable files. Follow the host's web-safety rules.

## 3. Apply resource-type-specific checks

- **Video:** verify the exact video, creator/channel, title, duration and any timestamp/segment cited. Inspect the actual video or reliable transcript/captions where tools permit. Check that the stated biological process is depicted accurately. Do not say it was watched when only metadata, a thumbnail or transcript was inspected.
- **Animation:** inspect the actual sequence and motion, not just its preview image. Check direction, order, labels, scale and whether simplifications could mislead.
- **Simulation/virtual lab:** inspect the model, variables, controls, outputs and stated assumptions. Test interaction only when the host allows it safely. A page loading is not a simulation test.
- **Online quiz/interactive exercise:** inspect the actual questions, answer feedback, level, access conditions and whether the activity functions where safe and permitted. Do not submit personal learner data or a real attempt. If login is required and no authorised test account is provided, record content/functionality as not verified.
- **Website/article/reference:** confirm the specific page, author or issuing institution, title, date/version and the claim or teaching purpose it is used to support. A homepage is not a substitute for the cited page.
- **Download/data file:** confirm the expected file exists, file type/title is as described, and source/rights are identifiable. Avoid executable or otherwise unsafe downloads. Where downloaded content cannot safely be inspected, say so.
- **QR code/short link:** decode or expand only using safe available methods, record the resulting destination and then verify that destination. If it cannot be decoded or expanded, mark it not checked; do not invent its target.

## 4. Use separate status fields

Do not compress every result into a single vague label such as "working". Record reachability and content match independently.

Suggested `Reachability_Status` values:
- `Verified live` — original URL opened and current destination reached.
- `Redirected; destination verified` — redirects, but final destination is the intended resource.
- `Redirected; destination changed` — final destination differs materially from the intended resource.
- `Partially accessible` — only a preview, metadata, transcript or partial page was accessible.
- `Login/registration required` — access is gated; state what was visible without authentication.
- `Payment/subscription required` — resource is behind a paywall or subscription.
- `Region/network restricted` — access depends on region, institution or network.
- `Blocked by anti-bot/captcha/robots` — tool could not access the page; this alone does not prove it is removed.
- `Not found/removed/expired` — destination returns a reliable removal/not-found indication.
- `Domain/DNS/TLS failure` — domain or secure connection could not be resolved.
- `Timed out` — no response within the available check.
- `Malformed/invalid URL` — extracted destination is incomplete or invalid.
- `Not testable with available tools` — no suitable web/browser capability was available.
- `Potentially unsafe; not opened` — do not attempt to access/download without further review.

Suggested `Content_Match_Status` values:
- `Exact resource and purpose confirmed`.
- `Resource exists; content not inspected`.
- `Title/identity confirmed; content not inspected`.
- `Wrong or unrelated destination`.
- `Resource content differs from manuscript description`.
- `Content appears relevant; scientific accuracy not independently established`.
- `Claim/reference support confirmed`.
- `Claim/reference support not confirmed`.
- `Not verified due to access restriction`.
- `Not checked`.

Use `Accessibility_Status` and `Access_Restrictions` to record captions/transcripts, keyboard/mobile issues, account/payment requirements, age restrictions, institutional access or data demands. The date checked must be recorded. A checked URL can change later; no review guarantees perpetual availability.

## 5. URL audit register and reporting

Use `templates/url-resource-audit-register.csv` for every URL occurrence. Preserve the original URL and record any final redirected URL separately. If a QR code is visible but its target cannot be decoded, add a manual register row with the QR image/page locator, leave `Original_URL` blank, set `Reachability_Status` to `QR code not decoded`, and explain the limitation. If a cited online source has no supplied URL, record it as a missing locator in the findings/evidence record and attempt to identify the exact source only when the reference details are sufficient. Include source file, page/section/LO, displayed text/context, extraction method, resource type, intended use/cited claim, reachability status, content-match status, inspection method, access restrictions, accessibility observations, date checked, evidence/result and recommended action.

In the review report, summarise:
- URL occurrences discovered;
- unique destinations identified;
- occurrences checked for contextual appropriateness;
- destinations opened successfully;
- destinations whose actual content was inspected;
- redirects, access restrictions, broken/unavailable links and URLs not testable;
- QR codes decoded and those not decoded;
- source citations whose linked items did or did not support the manuscript claim.

Link every URL-related finding to its register row and exact manuscript location. Include the URL register in the review output bundle when URLs are in scope. Do not create an empty register when there are genuinely no URLs; record the discovery method and that none were found, with extraction limitations if any.

## 6. Tool and evidence honesty

If no web/browser tool is available, perform URL discovery only and mark reachability/content as `Not testable with available tools`. Do not claim a URL is live based on memory or a search snippet. If only some URLs can be checked, report totals and identify the unchecked subset. Use the browser/web tool actually available in the host environment; do not assume this Skill itself provides network access.

A URL that opens is not proof of copyright permission. Assess third-party rights separately under `07-figures-tables-media-and-rights-review.md`. A working link is not a substitute for checking the resource itself.
