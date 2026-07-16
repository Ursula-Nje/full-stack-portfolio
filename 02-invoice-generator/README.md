# Invoice Generator

A Python CLI tool that generates professional PDF invoices from structured
data, using ReportLab. Supports itemized line items, tax calculation, and
custom business branding.

## Features
- Itemized billing with automatic subtotal/tax/total calculation
- Configurable business info (name, address, logo text)
- Outputs a clean, print-ready PDF

## Stack
Python, ReportLab

## Run it
```bash
pip install reportlab
python invoice_generator.py
```
This produces `invoice_output.pdf` in the same folder.

## Why I built this
I needed to generate invoices for a small health centre and built this to
avoid manually formatting documents each time. It's since been generalized
into a reusable tool.
