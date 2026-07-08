# Deployment

Machine School is published with GitHub Pages from GitHub Actions. The intended public domain is:

```text
https://school.nosuchmachine.net/
```

The repository contains `docs/CNAME`, but that file is not enough by itself. GitHub Pages must also be configured for the custom domain, and the DNS provider must point the subdomain at GitHub Pages.

## Repository settings

In the GitHub repository:

1. Open **Settings**.
2. Open **Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Under **Custom domain**, set:

```text
school.nosuchmachine.net
```

Do not use a branch-based Pages source for this repository. The workflow in `.github/workflows/pages.yml` builds the MkDocs site with:

```bash
mkdocs build --strict
```

and uploads the generated `site/` directory as the Pages artifact.

## DNS settings

At the DNS provider for `nosuchmachine.net`, create or verify this record:

| Type | Name/Host | Value/Target |
| --- | --- | --- |
| CNAME | `school` | `chasebryan.github.io` |

Do not point the CNAME to:

```text
chasebryan.github.io/machine-school
```

DNS CNAME targets are hostnames, not URL paths. GitHub Pages maps the custom domain to the repository after the Pages custom-domain setting is saved.

## Propagation and HTTPS

DNS can take time to propagate. After the CNAME resolves and GitHub Pages has issued the certificate, enable **Enforce HTTPS** in the repository Pages settings.

## Verification

Run:

```bash
dig school.nosuchmachine.net +nostats +nocomments +nocmd
dig school.nosuchmachine.net CNAME +short
```

The expected CNAME target should eventually include:

```text
chasebryan.github.io
```

If the browser shows "Server Not Found", check the DNS record first, then confirm that the repository Pages source is GitHub Actions and the custom domain is set to `school.nosuchmachine.net`.

## External blocker

The code repository can define the workflow, site URL, and `docs/CNAME`. It cannot change DNS provider records or repository Pages settings from a normal local coding environment unless the operator has authenticated access with the required permissions.

Human action required if the public site does not resolve:

1. Set GitHub Pages source to **GitHub Actions**.
2. Set the Pages custom domain to `school.nosuchmachine.net`.
3. Create the DNS CNAME record `school -> chasebryan.github.io`.
4. Wait for DNS and certificate provisioning.
5. Enable **Enforce HTTPS**.
