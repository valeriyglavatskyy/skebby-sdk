"""
Test script to verify all Skebby SDK API modules are properly initialized.
"""
from skebby_sdk import SkebbyClient

# Initialize client (without credentials for testing structure)
client = SkebbyClient()

# List of expected API modules
expected_apis = [
    'auth',
    'user',
    'sms',
    'contacts',
    'received',
    'templates',
    'subaccounts',
    'tpoa',
    'two_factor',
    'landing_pages',
    'blacklist'
]

print("=" * 60)
print("Skebby SDK - API Module Verification")
print("=" * 60)
print()

# Check each API module
all_present = True
for api_name in expected_apis:
    has_api = hasattr(client, api_name)
    status = "OK" if has_api else "MISSING"
    print(f"  {api_name:20s} ... {status}")
    if not has_api:
        all_present = False

print()
print("=" * 60)

if all_present:
    print(f"SUCCESS: All {len(expected_apis)} API modules are properly initialized!")
else:
    print("ERROR: Some API modules are missing!")
    
print("=" * 60)
