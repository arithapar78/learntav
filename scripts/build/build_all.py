#!/usr/bin/env python3
"""Regenerates the generated pages. Run from anywhere:
    python3 scripts/build/build_all.py
Pages generated here: home, Vibe Coding 101, its certificate and progress page, Education, Learning Paths,
Pricing, Enroll, Products, Kleos, Case Studies, Book Reviews.
Other pages are plain hand-edited HTML."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pages_course, pages_progress, pages_home, pages_education, pages_paths, pages_products, pages_legal, pages_books
pages_products.kleos()
pages_products.old_address()
pages_products.products_index()
print('all pages built')
