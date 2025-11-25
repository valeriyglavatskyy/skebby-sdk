"""
Example: Using the Skebby SDK Blacklist API

This example demonstrates how to use the dedicated BlacklistApi module
to manage SMS blacklist operations.
"""

from skebby_sdk import SkebbyClient

# Initialize the client with your credentials
client = SkebbyClient(
    username="your_email@example.com",
    password="your_password"
)

print("=" * 60)
print("Skebby SDK - Blacklist API Example")
print("=" * 60)
print()

# Example 1: Add a single phone number to blacklist
print("1. Adding single phone number to blacklist...")
try:
    response = client.blacklist.add_phone_number("+393471234567")
    print(f"   ✓ Added successfully: {response}")
except Exception as e:
    print(f"   ✗ Error: {e}")
print()

# Example 2: Add multiple phone numbers to blacklist
print("2. Adding multiple phone numbers to blacklist...")
try:
    phone_numbers = [
        "+393471234567",
        "+393479876543",
        "+393451111111"
    ]
    response = client.blacklist.add_multiple_phone_numbers(phone_numbers)
    print(f"   ✓ Added {response.get('added', 0)} numbers to blacklist")
except Exception as e:
    print(f"   ✗ Error: {e}")
print()

# Example 3: Get blacklist with pagination
print("3. Retrieving blacklist (page 1, 10 items)...")
try:
    blacklist = client.blacklist.get_blacklist(
        page_number=1,
        page_size=10
    )
    
    print(f"   Total entries on this page: {len(blacklist.get('blacklist', []))}")
    print(f"   Page: {blacklist.get('page_number', 1)}/{blacklist.get('total_pages', 1)}")
    
    # Display first few entries
    for i, entry in enumerate(blacklist.get('blacklist', [])[:3], 1):
        print(f"   {i}. {entry.get('phoneNumber')} (Added: {entry.get('addedDate')})")
    
    if len(blacklist.get('blacklist', [])) > 3:
        print(f"   ... and {len(blacklist.get('blacklist', [])) - 3} more")
        
except Exception as e:
    print(f"   ✗ Error: {e}")
print()

# Example 4: Get blacklist with date filtering
print("4. Retrieving blacklist with date filter...")
try:
    from datetime import datetime, timedelta
    
    # Get entries from last 30 days
    to_date = datetime.now()
    from_date = to_date - timedelta(days=30)
    
    blacklist = client.blacklist.get_blacklist(
        from_date=from_date.strftime("%Y%m%d%H%M%S"),
        to_date=to_date.strftime("%Y%m%d%H%M%S"),
        page_number=1,
        page_size=50
    )
    
    print(f"   ✓ Found {len(blacklist.get('blacklist', []))} entries from last 30 days")
    
except Exception as e:
    print(f"   ✗ Error: {e}")
print()

# Example 5: Contact-based blacklist operations
print("5. Using contact-based blacklist operations...")
try:
    # Add a contact to blacklist by contact ID
    # (This uses the Contacts API, not the Blacklist API)
    # client.contacts.add_contact_to_blacklist_by_id(contact_id=123)
    print("   ℹ Contact-based operations available via client.contacts")
    print("   - add_contact_to_blacklist_by_id(contact_id)")
    print("   - add_multiple_contacts_to_blacklist(contact_ids)")
except Exception as e:
    print(f"   ✗ Error: {e}")
print()

print("=" * 60)
print("Example completed!")
print("=" * 60)
