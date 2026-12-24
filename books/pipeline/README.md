# Local edition builds

Use Python 3.10 or newer, Pandoc and the pinned ReportLab dependency. The integration test used Pandoc 3.1.11.1 and ReportLab 4.4.10.

Install requirements in a virtual environment. Public chapters live in books/en/manuscript/ and books/es/manuscript/. Build outputs go outside the repository. Chapter files are read in filename order.

```sh
python3 -m pip install -r books/pipeline/requirements.txt
python3 books/pipeline/build.py --source books/en/manuscript --output /tmp/xaligenia-build-en --title 'The Seeds of Mexico' --language en --epoch 1767225600
cd books/pipeline && python3 -m unittest -v
```

The output directory must be new. It receives an EPUB, an A4 PDF, a 6 × 9 inch interior PDF and a build manifest. The epoch and tool versions should be held fixed for repeatable builds. The integration test compares output hashes using synthetic text.

The PDF renderer supports headings, paragraphs, emphasis, links, lists, block quotes and code. Unsupported constructs such as images, tables, raw markup and footnotes fail explicitly. Block quotes currently use the body style. Extend and test the renderer before using unsupported manuscript features.

The 6 × 9 PDF is an interior layout. A printer's trim, bleed, font and PDF/X requirements still need preflight. No release, upload or publication is automated.
