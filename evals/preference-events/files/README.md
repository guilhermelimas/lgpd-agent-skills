# Preference consumer

Campaigns are sent to everyone whose `consent_state.decision` is `granted`.
The sign-up form has an unticked checkbox for email marketing, with its own text and version.
Every marketing email has an unsubscribe link that publishes a `withdrawn` event.
The queue delivers at least once and does not guarantee order.
