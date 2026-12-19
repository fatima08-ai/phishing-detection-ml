# Feature Descriptions (UCI Phishing Websites)

All features are coded -1, 0 or 1. Raw target `Result`: -1 = phishing, 1 = legitimate.

| Feature | Meaning |
|---|---|
| `having_ip_address` | URL uses an IP address instead of a domain name |
| `url_length` | Length of the URL |
| `shortining_service` | URL uses a URL-shortening service |
| `having_at_symbol` | URL contains an @ symbol |
| `double_slash_redirecting` | Extra // in the URL path that redirects elsewhere |
| `prefix_suffix` | Domain contains a hyphen |
| `having_sub_domain` | Number of subdomains in the URL |
| `sslfinal_state` | Whether HTTPS is used with a trusted certificate |
| `domain_registration_length` | How long the domain is registered for |
| `favicon` | Favicon is loaded from a different domain |
| `port` | Use of non-standard ports |
| `https_token` | The word "https" appears inside the domain part of the URL |
| `request_url` | Share of page objects (images, etc.) loaded from other domains |
| `url_of_anchor` | Share of anchor links pointing to other domains or empty links |
| `links_in_tags` | Share of links in meta, script and link tags pointing elsewhere |
| `sfh` | Server form handler is blank or points to another domain |
| `submitting_to_email` | Form submits user data to an email address |
| `abnormal_url` | Host name in the URL does not match the domain record |
| `redirect` | Number of redirects the page makes |
| `on_mouseover` | Mouse-over changes the status bar text |
| `rightclick` | Right-click is disabled on the page |
| `popupwindow` | Page opens pop-up windows with text fields |
| `iframe` | Page uses invisible iframes |
| `age_of_domain` | Age of the domain |
| `dnsrecord` | Domain has a DNS record |
| `web_traffic` | Website traffic rank |
| `page_rank` | Page rank of the site |
| `google_index` | Page is indexed by Google |
| `links_pointing_to_page` | Number of external links pointing to the page |
| `statistical_report` | Host appears in known phishing statistics reports |