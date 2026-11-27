# Document templates and supported formats

## Files supplied

- `templates/word/BioPress_Authoring_Master.docx`: editable authoring scaffold with a provisional 189 x 248 mm trim profile.
- `templates/word/BioPress_Authoring_Master.dotx`: reusable Word template for the provisional trim profile.
- `templates/word/BioPress_Authoring_Master_A4.docx`: editable A4 working-proof scaffold.
- `templates/word/BioPress_Authoring_Master_A4.dotx`: reusable A4 Word template.
- `templates/libreoffice/BioPress_Authoring_Master.odt`: editable LibreOffice document with the provisional trim profile.
- `templates/libreoffice/BioPress_Authoring_Master.ott`: reusable LibreOffice template with the provisional trim profile.
- `templates/libreoffice/BioPress_Authoring_Master_A4.odt` and `.ott`: A4 working-proof variants.
- `templates/pdf/BioPress_Design_Specimen.pdf`: fixed visual specimen/reference; PDF is not an editable master template.
- `templates/pdf/BioPress_Design_Specimen.docx`: editable design specimen.
- `templates/html/BioPress_Sample_Page.html` and `BioPress_Theme.css`: sample digital theme.

## Recommended workflows

For KDE Neon/LibreOffice, use the `.ott` template for manual authoring or the `.odt` file as a native editable master. For Microsoft Word, use `.dotx` to start a new document or `.docx` as the editable base. For automated generation, use the included JSON-to-DOCX builder, then convert to ODT/PDF when required.

Do not create the manuscript independently in both DOCX and ODT. Maintain one authoritative editable master for each release and export the other format from it. For this author's normal KDE Neon workflow, prefer ODT as the editable review/master format, while retaining DOCX for compatibility. The JSON/content outline and registers remain the canonical content evidence.

PDF is a delivery and proof format, not the format in which substantive edits should be made. The design specimen PDF shows the visual components and is not a blank layout template.

## Single authoritative pipeline

For automated production use one chain only:

```
approved structured JSON (v2)
  -> theme/scripts/build_docx.py
  -> DOCX master
  -> LibreOffice headless export
  -> PDF
  -> rendered page inspection
```

Generate the PDF by exporting the DOCX master; never build the PDF separately with ReportLab, a Markdown converter or another improvised renderer. `theme/samples/biopress-component-specimen.json` is the comprehensive component regression specimen. `theme/tests/test_theme_xml.py` checks the generated DOCX XML (panel shading, 2.5 pt left border, body attachment, pagination, image ratios). A plain white page with coloured headings is a FAILED theme application.

## Page size

The 189 x 248 mm profile is provisional based on the previously inspected NCDC specification and must be confirmed against current NCDC advice and printer requirements. The A4 variant is for working proofs and should not be mistaken for the confirmed final book trim size.
