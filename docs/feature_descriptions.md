# Feature Descriptions (UCI Phishing Websites)

All features are coded -1, 0 or 1. Raw target `Result`: -1 = phishing, 1 = legitimate.

| Feature | Meaning |
|---|---|
| having_IP_Address | URL uses an IP address instead of a domain name |
| URL_Length | Length of the URL |
| Shortining_Service | URL uses a URL-shortening service |
| having_At_Symbol | URL contains an @ symbol |
| double_slash_redirecting | Extra // in the URL path that redirects elsewhere |
| Prefix_Suffix | Domain contains a hyphen |
| having_Sub_Domain | Number of subdomains in the URL |
| SSLfinal_State | Whether HTTPS is used with a trusted certificate |
| Domain_registeration_length | How long the domain is registered for |
| Favicon | Favicon is loaded from a different domain |
| port | Use of non-standard ports |
| HTTPS_token | The word "https" appears inside the domain part of the URL |
| Request_URL | Share of page objects (images, etc.) loaded from other domains |
| URL_of_Anchor | Share of anchor links pointing to other domains or empty links |
| Links_in_tags | Share of links in meta, script and link tags pointing elsewhere |
| SFH | Server form handler is blank or points to another domain |
| Submitting_to_email | Form submits user data to an email address |
| Abnormal_URL | Host name in the URL does not match the domain record |
| Redirect | Number of redirects the page makes |
| on_mouseover | Mouse-over changes the status bar text |
| RightClick | Right-click is disabled on the page |
| popUpWidnow | Page opens pop-up windows with text fields |
| Iframe | Page uses invisible iframes |
| age_of_domain | Age of the domain |
| DNSRecord | Domain has a DNS record |
| web_traffic | Website traffic rank |
| Page_Rank | Page rank of the site |
| Google_Index | Page is indexed by Google |
| Links_pointing_to_page | Number of external links pointing to the page |
| Statistical_report | Host appears in known phishing statistics reports |