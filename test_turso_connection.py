#!/usr/bin/env python3
"""
Quick test script to verify Turso database connection
"""

from turso_db import TursoDatabase

def test_connection():
    print("=" * 60)
    print("TURSO DATABASE CONNECTION TEST")
    print("=" * 60)

    # Create database instance
    db = TursoDatabase()

    # Test connection
    print("\n1. Testing connection...")
    connected = db.connect()

    if not connected:
        print("❌ Connection FAILED - Check network or credentials")
        return False

    print("✅ Connection SUCCESSFUL!")

    # Test verb roots query
    print("\n2. Testing verb roots query...")
    verb_roots = db.load_verb_roots()
    if verb_roots:
        print(f"✅ Loaded {len(verb_roots)} verb roots")
        print(f"   Sample roots: {list(verb_roots)[:5]}")
    else:
        print("⚠️  No verb roots loaded")

    # Test verb forms query
    print("\n3. Testing verb forms query...")
    verb_forms = db.load_verb_forms()
    if verb_forms:
        print(f"✅ Loaded {len(verb_forms)} verb root forms")
        # Show a sample
        sample_root = list(verb_forms.keys())[0] if verb_forms else None
        if sample_root:
            sample_forms = verb_forms[sample_root]
            print(f"   Sample root '{sample_root}' has {len(sample_forms)} forms")
    else:
        print("⚠️  No verb forms loaded")

    # Test noun forms query
    print("\n4. Testing noun forms query...")
    noun_forms = db.load_noun_forms()
    if noun_forms:
        print(f"✅ Loaded {len(noun_forms)} noun stems")
        # Show a sample
        sample_stem = list(noun_forms.keys())[0] if noun_forms else None
        if sample_stem:
            sample_forms = noun_forms[sample_stem]
            print(f"   Sample stem '{sample_stem}' has {len(sample_forms)} forms")
    else:
        print("⚠️  No noun forms loaded")

    # Test specific form lookup
    print("\n5. Testing specific form lookup...")
    test_verb = "muNinti"  # Example verb form
    is_found, root, info = db.check_verb_form(test_verb)
    if is_found:
        print(f"✅ Found '{test_verb}':")
        print(f"   Root: {root}")
        print(f"   Info: {info}")
    else:
        print(f"⚠️  Form '{test_verb}' not found in database")

    print("\n" + "=" * 60)
    print("DATABASE IS WORKING! ✅" if connected else "DATABASE NOT WORKING ❌")
    print("=" * 60)

    return connected

if __name__ == "__main__":
    test_connection()
