#!/usr/bin/env python3
"""Test if database returns results"""

from analyze_app import enhanced_analyzer

# Test a verb form
print("Testing verb: 'muNinti'")
results = enhanced_analyzer.analyze_verb_form("muNinti")

if results and results[0].get('source') == 'attested in Turso database':
    print("✅ DATABASE IS BEING USED!")
    print(f"   Found: {results[0]}")
else:
    print("❌ Database NOT used (using fallback)")
    print(f"   Source: {results[0].get('source') if results else 'No results'}")

# Check data source
print(f"\nData source: {enhanced_analyzer.data_source}")
if enhanced_analyzer.data_source == "turso":
    print("✅ Turso database is active")
elif enhanced_analyzer.data_source == "local_json":
    print("⚠️  Using local JSON fallback")
else:
    print("❌ No data source")
