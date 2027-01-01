# Dark theme

Goal: let people choose between light and dark theme.

1. A button in the menu switches the theme.
2. The choice (`light` or `dark`) is saved in `localStorage` under the key `theme`.
3. The value is read by the page's own script when it loads. It is never sent to the server, to analytics or to third parties.
4. Clearing the browser data removes the choice and the page goes back to the system setting.
