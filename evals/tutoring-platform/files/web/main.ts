import { start as startAnalytics } from "./analytics";
import { mountBanner } from "./banner";
import { choice } from "./consent";
import { variant } from "./experiments";
import { renderHome } from "./home";

renderHome({ headline: variant("home-headline") });

if (choice() === null) mountBanner();
if (choice()?.analytics) startAnalytics();
