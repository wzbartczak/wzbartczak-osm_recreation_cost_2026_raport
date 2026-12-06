# Report editing

- Treat `report/raport.template.md` as the source for the report's wording, structure, and conclusions. Keep `report/report.template.md` as a close English translation. Use the same figures, references, and qualifications in both languages.
- When changing the Polish text, update the corresponding English text in the same task and regenerate `raport.md` and `report.md`. If the user edited prose directly in `raport.md`, carry that edit into the Polish template before regenerating. Preserve generated model values and table placeholders in the templates.
- Follow the translation revision and verification steps in [CONTRIBUTING.md](CONTRIBUTING.md). Use the shared model inputs for changes to calculated values.
