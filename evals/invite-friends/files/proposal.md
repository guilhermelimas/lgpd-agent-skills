# Invite friends

Goal: customers invite friends and both get a discount.

1. The app asks for access to the phone's contacts.
2. The app uploads the whole address book (name, phone, email) to `POST /contacts/import`.
3. We store the contacts with the phone number hashed with SHA-256. Since it is hashed, it is anonymous and can be kept indefinitely.
4. We suggest whom to invite and send the invitation by text message.
5. The growth team can use the contact base for future campaigns.
